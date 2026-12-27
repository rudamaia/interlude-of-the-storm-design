import unittest
from copy import deepcopy
import json
import tempfile
from pathlib import Path
from unittest.mock import patch
from self_buff_policy import validate,fallback_state,load

ROOT=Path(__file__).resolve().parents[2]

class SelfBuffPolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.p=validate()
    def test_all_source_ids_scanned(self):
        self.assertEqual(self.p['sourceEvidence']['sourceSkillIdsScanned'],602)
        self.assertEqual(self.p['counts']['selfAndTargetableCandidates'],89)
    def test_only_exact_approved_pairs_suppress(self):
        eligible=[(77,'physical_attack',12),(91,'physical_defense',12)]
        both={77:{'family':'physical_attack','strength':12},
              91:{'family':'physical_defense','strength':12}}
        self.assertEqual(fallback_state(eligible,set()),both)
        self.assertEqual(fallback_state(eligible,{'physical_attack','physical_defense'}),both)
        self.assertEqual(fallback_state(eligible,set(),{1068}),{91:both[91]})
        self.assertEqual(fallback_state(eligible,set(),{1040}),{77:both[77]})
        self.assertEqual(fallback_state(eligible,set(),{1068,1040}),{})
        self.assertEqual(fallback_state(eligible,set(),{1007,1009}),both)

    def test_reference_resolver_reads_canonical_pair_data(self):
        # Synthetic in-memory mutation only: no change to approved #303 data.
        policy=deepcopy(self.p)
        pairs=policy['rules']['suppressionPairPolicy']['approvedExactPairs']
        pairs[:]=[p for p in pairs if p['passive']!=77]
        eligible=[(77,'physical_attack',12),(91,'physical_defense',12)]
        with patch('self_buff_policy.load',return_value=policy):
            self.assertEqual(fallback_state(eligible,active_provider_ids={1068,1040}),
                             {77:{'family':'physical_attack','strength':12}})
        self.assertEqual(len(self.p['rules']['suppressionPairPolicy']['approvedExactPairs']),4)
        self.assertEqual(fallback_state(eligible,active_provider_ids={1068,1040}),{})

    def test_pair_policy_requires_exact_provider_identity(self):
        policy=deepcopy(self.p)
        policy['rules']['suppressionPairPolicy']['requiresExactProviderId']=False
        with self.assertRaisesRegex(ValueError,'exact provider identity'):
            validate(policy=policy)
        with self.assertRaisesRegex(ValueError,'exact provider identity'):
            fallback_state([],policy=policy)

    def test_pair_policy_rejects_unknown_source_ids(self):
        for field in ('approvedExactPairs','stackedPairs'):
            for role in ('passive','provider'):
                with self.subTest(field=field,role=role):
                    policy=deepcopy(self.p)
                    policy['rules']['suppressionPairPolicy'][field][0][role]=1000000
                    with self.assertRaisesRegex(ValueError,'source ID'):
                        validate(policy=policy)

    def test_pair_policy_rejects_duplicate_pairs(self):
        for field in ('approvedExactPairs','stackedPairs'):
            with self.subTest(field=field):
                policy=deepcopy(self.p)
                pairs=policy['rules']['suppressionPairPolicy'][field]
                pairs.append(deepcopy(pairs[0]))
                with self.assertRaisesRegex(ValueError,'duplicate suppression pair'):
                    validate(policy=policy)

    def test_pair_policy_rejects_suppression_and_stacking_of_same_pair(self):
        policy=deepcopy(self.p)
        pairs=policy['rules']['suppressionPairPolicy']
        pairs['stackedPairs'].append(deepcopy(pairs['approvedExactPairs'][0]))
        with self.assertRaisesRegex(ValueError,'both suppressed and stacked'):
            validate(policy=policy)
        with self.assertRaisesRegex(ValueError,'both suppressed and stacked'):
            fallback_state([(77,'physical_attack',12)],active_provider_ids={1068},policy=policy)

    def test_rapid_shot_original_strength_and_haste_stacking(self):
        rapid=self.p['fallbacks']['99']
        self.assertEqual(rapid['magnitude']['ranks'],[8,12])
        self.assertEqual(rapid['magnitude']['legacy'],[8,12])
        self.assertEqual(rapid['operation'],'natural_passive')
        self.assertEqual(rapid['suppression'],'none')
        self.assertTrue(rapid['preserveSourceRankAndPredicates'])
        self.assertEqual(fallback_state([(99,'physical_attack_speed',12)],
                                        {'physical_attack_speed'},{1086}),
                         {99:{'family':'physical_attack_speed','strength':12}})

    def _rapid_source_fixture(self, xml_change=None):
        temp=tempfile.TemporaryDirectory()
        root=Path(temp.name)
        for relative in ('Shared/self-buff-policy.json','Shared/source-acquisitions.json'):
            target=root/relative;target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes((ROOT/relative).read_bytes())
        shard='Reference/interlude-c6/skills/0000-0099.json'
        manifest_path='Reference/interlude-c6/index.json'
        for relative in (shard,manifest_path):
            target=root/relative;target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes((ROOT/relative).read_bytes())
        manifest=json.loads((root/manifest_path).read_text())
        manifest['files']=[row for row in manifest['files'] if row['path']==shard]
        (root/manifest_path).write_text(json.dumps(manifest))
        shard_path=root/shard;payload=json.loads(shard_path.read_text())
        rapid=next(row for row in payload['skills'] if row['id']==99)
        if xml_change:
            rapid['xml']=xml_change(rapid['xml'])
        shard_path.write_text(json.dumps(payload))
        return temp,root

    def test_rapid_shot_inheritance_checks_original_xml_table_shape(self):
        changes=(
            ('missing',lambda xml:xml.replace('<table name="#rate">1.08 1.12</table>','')),
            ('commented',lambda xml:xml.replace('<table name="#rate">1.08 1.12</table>','<!-- <table name="#rate">1.08 1.12</table> -->')),
            ('duplicate',lambda xml:xml.replace('</skill>','<table name="#rate">1.08 1.12</table></skill>')),
            ('levels',lambda xml:xml.replace('levels="2"','levels="3"')),
            ('table length',lambda xml:xml.replace('<table name="#rate">1.08 1.12</table>','<table name="#rate">1.08</table>')),
        )
        for label,change in changes:
            with self.subTest(label=label):
                temp,root=self._rapid_source_fixture(change)
                try:
                    with self.assertRaises(ValueError):
                        load(root)
                finally:
                    temp.cleanup()

    def test_shared_stat_does_not_imply_nonstack(self):
        eligible=[(77,'physical_attack',8),(78,'physical_attack',20)]
        self.assertEqual(fallback_state(eligible,set()),
                         {77:{'family':'physical_attack','strength':8},
                          78:{'family':'physical_attack','strength':20}})
        self.assertEqual(fallback_state(eligible,set(),{1068}),
                         {78:{'family':'physical_attack','strength':20}})

    def test_elf_original_buff_ranks_and_exact_suppression(self):
        for sid,provider,ranks in [(230,1204,[20,33]),(123,1036,[15,23,30])]:
            entry=self.p['fallbacks'][str(sid)]
            self.assertEqual(entry['magnitude']['ranks'],ranks)
            self.assertEqual(entry['magnitude']['legacy'],ranks)
            eligible=[(sid,entry['family'],ranks[-1])]
            self.assertTrue(fallback_state(eligible, active_provider_ids={1068}))
            self.assertFalse(fallback_state(eligible, active_provider_ids={provider}))

    def test_provider_mapping_might_and_haste(self):
        self.assertIn(1068,[r['sourceId'] for r in self.p['families']['physical_attack']['providers']])
        self.assertIn(1086,[r['sourceId'] for r in self.p['families']['physical_attack_speed']['providers']])
    def test_unique_and_existing_tactics_preserved(self):
        rows={r['sourceId']:r for r in self.p['sourceInventory']}
        for sid in (4,82,121,130,131,313,317,340,356,414):
            self.assertEqual(rows[sid]['disposition'],'retain_unique')
    def test_source_only_no_grant_and_selected_talent_gates(self):
        for f in self.p['fallbacks'].values():
            if f['designScope']=='source_policy_only':self.assertNotIn('reviewedClassIds',f)
        for sid in ('256','312','197'):
            self.assertEqual(self.p['fallbacks'][sid]['gate'],'selected_talent')
    def test_approved_archer_magnitudes_inherit_exact_source_rates_without_granting(self):
        for sid,expected,table in ((415,[10,20,30],'#MpConsumeRate'),(416,[10,20,30],'#pReuseRate')):
            entry=self.p['fallbacks'][str(sid)]
            self.assertEqual(entry['magnitude']['ranks'],expected)
            self.assertEqual(entry['magnitude']['legacy'],expected)
            self.assertEqual(entry['designScope'],'source_policy_only')
            self.assertTrue(entry['notPlayablyGrantedFromThisPolicy'])
            self.assertEqual(entry['decision'+str(sid-115)+'Override']['sourceRankLevels'],[58,66,74])

    def test_fallback_provenance_and_source_only_are_not_grants(self):
        p=self.p
        audit=p['rules']['provenanceAudit']
        unapproved=set(audit['sourceOnlyUnapprovedReductionProposals'])
        self.assertEqual(unapproved,{72,196,422,423,424,1001,1047,1283})
        for sid in unapproved:
            entry=p['fallbacks'][str(sid)]
            self.assertEqual(entry['designScope'],'source_policy_only')
            self.assertNotIn('reviewedClassIds',entry)
            self.assertIn('Unapproved',entry['provenance'])
        for sid,decision in [(415,300),(416,301)]:
            entry=p['fallbacks'][str(sid)]
            self.assertEqual(entry['operation'],'natural_passive')
            self.assertEqual(entry['magnitude']['ranks'],[10,20,30])
            self.assertEqual(entry['designScope'],'source_policy_only')
            self.assertTrue(entry['notPlayablyGrantedFromThisPolicy'])
            self.assertEqual(entry['historical292ProposalPercent'],[2,4,6] if sid==415 else [4,6,8])
        for sid in (197,256,312):
            entry=p['fallbacks'][str(sid)]
            self.assertEqual(entry['gate'],'selected_talent')
            self.assertFalse(entry['providerSuppressionApproved'])

    def test_direct_owner_decisions_override_delegated_fallbacks(self):
        inventory={row['sourceId']:row for row in self.p['sourceInventory']}
        for sid in (78,86):
            self.assertNotIn(str(sid),self.p['fallbacks'])
            self.assertEqual(inventory[sid]['disposition'],'retain_unique')
        self.assertEqual(self.p['counts']['newReviewedFallbacks'],5)
        self.assertEqual(self.p['counts']['uniqueRetained'],65)
        for sid in ('77','91'):
            self.assertEqual(self.p['fallbacks'][sid]['magnitude']['ranks'],[8,12])
            self.assertTrue(self.p['fallbacks'][sid]['sourceMagnitudeRestored'])
        policy=self.p['rules']['explicitOwnerOperationRestoration']
        self.assertEqual(policy['warCry']['sourceRankPAtkMultiplier'],[1.2,1.25])
        self.assertEqual(policy['warCry']['sourceDurationSeconds'],60)
        self.assertEqual(policy['warCry']['sourceReuseSeconds'],180)
        self.assertEqual(policy['reflectDamage']['originalRankPercent'],[10,15,20])
        self.assertEqual((policy['reflectDamage']['durationSeconds'],
                          policy['reflectDamage']['reuseSeconds']),(60,90))

    def test_lionheart_trigger_and_snipe(self):
        a=self.p['classOverrides'];l=a['gladiatorLionheart']
        self.assertTrue(l['onlyWhenSelected']);self.assertEqual((l['binding'],l['durationSeconds'],l['reuseSeconds']),('E',60,900))
        self.assertTrue(a['hawkeyeSnipe']['holdDRemainsSelectedSnipe'])
