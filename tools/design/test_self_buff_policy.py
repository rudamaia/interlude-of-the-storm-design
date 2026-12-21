import unittest
from self_buff_policy import validate,fallback_state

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

    def test_rapid_shot_original_strength_and_haste_stacking(self):
        rapid=self.p['fallbacks']['99']
        self.assertEqual(rapid['magnitude']['ranks'],[8,12])
        self.assertEqual(rapid['operation'],'natural_passive')
        self.assertEqual(rapid['suppression'],'none')
        self.assertTrue(rapid['preserveSourceRankAndPredicates'])
        self.assertEqual(fallback_state([(99,'physical_attack_speed',12)],
                                        {'physical_attack_speed'},{1086}),
                         {99:{'family':'physical_attack_speed','strength':12}})

    def test_shared_stat_does_not_imply_nonstack(self):
        eligible=[(77,'physical_attack',8),(78,'physical_attack',20)]
        self.assertEqual(fallback_state(eligible,set()),
                         {77:{'family':'physical_attack','strength':8},
                          78:{'family':'physical_attack','strength':20}})
        self.assertEqual(fallback_state(eligible,set(),{1068}),
                         {78:{'family':'physical_attack','strength':20}})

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
    def test_fallback_provenance_and_source_only_are_not_grants(self):
        p=self.p
        audit=p['rules']['provenanceAudit']
        unapproved=set(audit['sourceOnlyUnapprovedReductionProposals'])
        self.assertEqual(unapproved,{72,123,196,230,422,423,424,1001,1047,1283})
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
        self.assertEqual(self.p['counts']['newReviewedFallbacks'],3)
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
