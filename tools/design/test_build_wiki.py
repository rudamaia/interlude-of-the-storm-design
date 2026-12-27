import unittest
from build_wiki import build_data
from fighter_templates import lineage_base

class WikiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = build_data()
        cls.c = cls.d['classes']

    def test_coverage_and_source_only(self):
        self.assertEqual(self.d['counts'], {'classes':89,'reviewed':38,'sourceSkills':602})
        for c in self.c.values():
            if not c['reviewed']:
                self.assertNotIn('talents',c)
                self.assertNotIn('slots',c)
                self.assertNotIn('fallbacks',c)

    def test_cubic_component_requires_an_approved_ancestor_provider(self):
        overlay = {'cubicsFrom': 20, 'kitFrom': 20}
        node = {'id': 99, 'ancestry': ['18', '19', '20', '99'], 'parent': 20}
        provider = {'20': {'cubics': [10, 67, 449], 'natural': []}}
        base, _ = lineage_base(overlay, node, provider, {'templates': {}, 'naturalGroups': {}})
        self.assertEqual(base, provider['20'])

        with self.assertRaisesRegex(ValueError, 'no approved cubics'):
            lineage_base(overlay, node, {'20': {'natural': []}},
                         {'templates': {}, 'naturalGroups': {}})
        with self.assertRaisesRegex(ValueError, 'mutually exclusive'):
            lineage_base({**overlay, 'cubics': [10]}, node, provider,
                         {'templates': {}, 'naturalGroups': {}})

    def test_current_talents(self):
        for cid, ids in {'7':[256,312,169],'35':[256,312,169],'1':[256,312,211],
                         '2':[451,290,287],'8':[171,356,137],'9':[313,137,131],
                         '36':[209,171,233],'37':[208,171,233]}.items():
            self.assertEqual(self.c[cid]['talents'],list(map(str,ids)))
        self.assertEqual(self.c['0']['talents'],[])
        self.assertEqual(self.c['31']['talents'],[])

    def test_elf_uses_eligible_shared_kits(self):
        elves = [c for c in self.c.values() if c['race'] == 'ELF' and c['reviewed']]
        self.assertEqual({c['id'] for c in elves}, {18,19,20,21,22,23,24,99,100,101,102})
        self.assertEqual(self.c['22']['talents'], self.c['35']['talents'])
        self.assertEqual(self.c['18']['bar'][1]['tap'][0]['id'], 58)
        self.assertEqual(self.c['19']['bar'][0]['tap'][0]['id'], 3)
        self.assertEqual(self.c['20']['cubics'], [10,67,449])
        self.assertEqual(self.c['99']['cubics'], [10,67,449])
        for c in elves:
            eligible = {row[0] for ancestor in c['ancestry'] for row in self.c[ancestor]['sourceRows']}
            granted = set(c['cubics'])
            granted.update(sid for slot in c['slots'] for sid in slot.get('sequenceIds', [slot.get('id')]))
            granted.update(int(sid) for sid in c['talents']+c['natural'] if sid.isdigit())
            self.assertLessEqual(granted, eligible)
            self.assertFalse({70,110,111,197,294} & granted)
            self.assertEqual(bool(c['bar'][4]['tap']), c['level']==30)
            ancestry_talents = [sid for ancestor in c['ancestry'] for sid in self.c[ancestor]['talents']]
            self.assertEqual(len(ancestry_talents), len(set(ancestry_talents)))
        self.assertNotIn(364, self.c['21']['bar'][5]['tap'][0]['sequenceIds'])
        self.assertIn(364, self.c['100']['bar'][5]['tap'][0]['sequenceIds'])

    def test_elf_audit_bindings_and_shared_performance_rules(self):
        for cid, key, mode, sid in [
            ('22', 'Q', 'hold', 96),
            ('23', 'D', 'hold', 12), ('99', 'R', 'hold', 351),
            ('101', 'D', 'hold', 358), ('101', '4', 'tap', 355),
        ]:
            slot = next(g for g in self.c[cid]['bar'] if g['key'] == key)[mode][0]
            self.assertEqual(slot['id'], sid)
            if sid == 112:
                self.assertEqual(slot['talent'], sid)
        policy = self.d['performanceCast']
        self.assertEqual(policy['segmentOrder'], 'acquisition')
        self.assertTrue(policy['surchargeCountsActiveSupportSongsAndDances'])
        self.assertTrue(policy['cancelPreservesCompletedSegments'])
        self.assertEqual(policy['innerRhythmCostMultiplier'], 0.8)

    def test_slots_and_fallbacks(self):
        for c in self.c.values():
            if not c['reviewed']: continue
            for s in c['slots']:
                self.assertNotIn(str(s.get('id')),c['fallbacks'])
            for i in c['fallbacks']:
                self.assertNotEqual(self.d['policy']['fallbacks'][i]['designScope'],'source_policy_only')
        self.assertEqual(self.c['2']['triggeredTalents']['287']['triggerSourceId'],78)
        self.assertFalse(any(s.get('id')==287 for s in self.c['2']['slots']))
        self.assertTrue(any(s.get('key')=='Hold D' and s.get('id')==313 for s in self.c['9']['slots']))

    def test_references(self):
        for c in self.c.values():
            if c['reviewed']:
                for i in c['talents']+c['natural']+c['fallbacks']:
                    self.assertIn(i,self.d['skills'])
                self.assertEqual(len(c['talents']),len(set(c['talents'])))
            for cid in c['ancestry']:
                self.assertIn(cid,self.c)

    def test_physical_keys_not_duplicate_tiles(self):
        for c in self.c.values():
            if not c['reviewed']: continue
            self.assertEqual([g['key'] for g in c['bar']], list('QWEDR1234'))
            variants = [s for g in c['bar'] for mode in ('tap','hold') for s in g[mode]]
            self.assertCountEqual(variants,c['slots'])
        for cid in ('0','31'):
            q=self.c[cid]['bar'][0]
            self.assertEqual([s['id'] for s in q['tap']],[3,16,56])
            self.assertFalse(q['hold'])
            self.assertFalse(any('Polearm' in s['weapons'] for s in q['tap']))
        self.assertEqual([(s.get('minCharges',0),s.get('maxCharges')) for s in self.c['2']['bar'][0]['tap']],[(0,1),(2,2),(3,None)])

    def test_direct_owner_war_cry_and_reflect_damage_precede_delegated_fallback(self):
        for cid in ('1','2'):
            c=self.c[cid]
            self.assertEqual([s['id'] for s in c['bar'][2]['tap']], [78])
            self.assertNotIn('78',c['fallbacks'])
            self.assertNotIn('78',c['natural'])
        warrior=self.c['1']
        gladiator=self.c['2']
        self.assertEqual(gladiator['triggeredTalents']['287']['triggerSourceId'],78)
        self.assertFalse(any(s.get('id')==287 for s in gladiator['slots']))
        self.assertFalse(any(s.get('id')==78 for s in self.c['88']['slots']))
        for cid in ('6','91'):
            c=self.c[cid]
            self.assertNotIn('86',c['fallbacks'])
            self.assertNotIn('86',c['natural'])
            self.assertEqual([s['id'] for s in c['bar'][5]['tap']], [86])
            self.assertEqual(c['bar'][5]['tap'][0]['talent'],86)
            self.assertTrue(c['bar'][5]['tap'][0]['requiresSelectedAncestorTalent'])

    def test_approved_bindings_and_predicates(self):
        for cid in ('7','35'):
            q,w,*_=self.c[cid]['bar']
            self.assertEqual(q['tap'][0]['weapons'], ['Dagger'])
            self.assertEqual(w['tap'][0]['weapons'], ['Bow'])
            self.assertEqual(w['hold'][0]['weapons'], ['Bow'])
            self.assertEqual(bool(q['hold']),cid=='7')
        for cid in ('3','89'):
            self.assertEqual(self.c[cid]['bar'][5]['tap'][0]['id'],317)
            self.assertEqual(self.c[cid]['bar'][6]['tap'][0]['talent'],130)
        for cid in ('9','92'):
            d=self.c[cid]['bar'][3]
            if cid == '92': self.assertEqual(d['tap'][0]['id'],417)
            self.assertEqual(d['hold'][0]['talent'],313)
        t=self.c['106']['bar']
        self.assertEqual([(g['tap'][0]['id'],g['hold'][0]['id']) for g in t[:5]],
                         [(28,18),(122,129),(401,352),(105,289),(368,279)])

    def test_human_archer_progression_and_global_symbol_exclusion(self):
        self.assertEqual(self.c['7']['bar'][1]['tap'][0]['id'], 56)
        for cid in ('9','24','37','92','102','109'):
            c = self.c[cid]
            q,w,e = c['bar'][:3]
            third = cid in ('92','102','109')
            self.assertEqual([slot['id'] for slot in q['tap']], [19])
            self.assertEqual([slot['id'] for slot in w['tap']], [101])
            self.assertEqual([slot['id'] for slot in w['hold']], [343] if third else [])
            self.assertEqual([slot['id'] for slot in e['hold']], [354] if third else [])
            ids = {slot.get('id') for slot in c['slots']}
            self.assertFalse({56,24} & ids)
            if cid in ('37','109'):
                self.assertNotIn(105, ids)
                self.assertEqual([slot['id'] for slot in q['hold']], [314])
            if cid in ('102','109'):
                self.assertEqual([slot['id'] for slot in c['bar'][4]['tap']], [369])
        self.assertIn(459, {row[0] for row in self.c['92']['sourceRows']})
        symbols = set(range(454, 461))
        for c in self.c.values():
            if not c['reviewed']:
                continue
            self.assertFalse(symbols & {slot.get('id') for slot in c['slots']})
            self.assertFalse(set(map(str, symbols)) & set(c['natural']+c['talents']))
            for slot in c['slots']:
                self.assertTrue(all(isinstance(weapon, str) for weapon in slot.get('weapons', [])))

    def test_decision_300_archer_resource_passives(self):
        from build_wiki import read
        source = read('Shared/source-acquisitions.json')['classes']
        archer = read('Shared/archer-design.json')['shared']['sagittariusResourceReview']
        self.assertEqual(archer['decision'], 300)
        for cid, base in [('9','9'), ('24','24'), ('37','37'),
                          ('92','9'), ('102','24'), ('109','37')]:
            c = self.c[cid]
            self.assertTrue({'303','415'} <= set(c['natural']))
            self.assertFalse({303,415,416} & {s.get('id') for s in c['slots']})
            self.assertEqual(c['resourcePassiveRanks']['303'],
                             [(row[1],row[2],int(base)) for row in source[base] if row[0]==303])
            self.assertEqual(c['resourcePassiveRanks']['415'],
                             [(row[1],row[2],int(base)) for row in source[base] if row[0]==415])
            self.assertFalse({str(303),str(415)} & set(c['fallbacks']))
        self.assertTrue(any(s.get('id')==413 for s in self.c['24']['slots']))
        self.assertTrue(any(s.get('id')==417 for s in self.c['9']['slots']))
        # Decision 301: Blessing is learned only by Hawkeye/Silver Ranger;
        # never grant it to Phantom Ranger or Ghost Sentinel.
        for cid, base in [('9','9'),('24','24'),('92','9'),('102','24')]:
            c=self.c[cid]
            self.assertIn('416',c['natural'])
            self.assertNotIn('416',c['fallbacks'])
            self.assertEqual(c['resourcePassiveRanks']['416'],
                             [(row[1],row[2],int(base)) for row in source[base] if row[0]==416])
            self.assertFalse(any(s.get('id')==416 for s in c['slots']))
        for cid in ('37','109'):
            self.assertNotIn('416',self.c[cid]['natural'])
            self.assertNotIn('416',self.c[cid]['resourcePassiveRanks'])

    def test_decision_302_hawk_eye_selected_passive(self):
        from build_wiki import read
        decision = read('Shared/archer-design.json')['shared']['hawkEyeDecision302']
        self.assertEqual(decision['sourceEffect']['accuracyFlat'], [6, 8, 10])
        self.assertEqual(decision['sourceEffect']['physicalDefenseMultiplier'], 0.9)
        for cid in ('9', '92'):
            c = self.c[cid]
            # Selection remains a talent offer; never a globally granted natural.
            self.assertIn('131', c['talents']) if cid == '9' else None
            self.assertFalse(any(slot.get('id') == 131 for slot in c['slots']))
            self.assertNotIn('131', c['natural'])
        self.assertEqual(self.c['9']['selectedPassiveTalents'], [131])
        self.assertFalse(self.c['9']['bar'][7]['tap'])
        self.assertNotIn('131', self.c['24']['natural'])

    def test_owned_asset_mapping(self):
        from build_wiki import load_icon_assets, ROOT
        import json
        assets=load_icon_assets()
        gear_map=json.loads((ROOT/'wiki/assets/gear-map.json').read_text())
        skill_map=json.loads((ROOT/'wiki/assets/skill-map.json').read_text())
        self.assertEqual(set(gear_map), set(assets['gear']))
        self.assertEqual(set(skill_map), set(assets['skills']))
        self.assertEqual({g['id'] for g in self.d['gear']}, set(assets['gear']))
        for c in self.c.values():
            if not c['reviewed']: continue
            for s in c['slots']:
                if 'id' in s: self.assertIn(str(s['id']),assets['skills'])
            for sid in c['natural']+c['talents']+c['fallbacks']:
                if sid.isdigit() and sid not in ('415','416'): self.assertIn(sid,assets['skills'])
            # Original icons 415 and 416 are still missing from the canonical
            # asset mapping. The wiki uses text, never an invented icon.
            self.assertNotIn('226',c['natural'])
            self.assertNotIn('148',c['natural'])

    def test_numeric_reference_is_not_approval(self):
        stats=self.d['sourceStats']
        self.assertEqual(stats['1']['1']['power'],431)
        self.assertEqual(stats['1']['1']['mp'],47)
        self.assertEqual(stats['1']['1']['reuseMs'],13000)
        self.assertEqual(stats['4']['2']['mp'],21)
        self.assertEqual(self.d['passiveConversions']['approvedMagnitudes']['256']['accuracy'],2)
        self.assertIn('effects',stats['141']['1'])

    def test_deflect_arrow_is_selected_active_buff_in_approved_human_and_elf_knight_lineages(self):
        self.assertIn('lasts 60 seconds', self.d['skills']['112']['description']['HumanFighter'])
        eligible = ('4', '5', '6', '90', '91')
        for cid in eligible:
            with self.subTest(class_id=cid):
                slots = [slot for slot in self.c[cid]['slots'] if slot.get('id') == 112]
                self.assertEqual(len(slots), 1)
                self.assertEqual((slots[0]['key'], slots[0]['talent'], slots[0]['decision']), ('3', 112, 193))
                self.assertTrue(slots[0]['requiresSelectedAncestorTalent'])
                self.assertEqual(slots[0]['talentSelectionLineageClassId'], 4)
        for cid in ('19','20','21','99','100'):
            slot, = [slot for slot in self.c[cid]['slots'] if slot.get('id') == 112]
            self.assertEqual(slot['key'], 'Hold W' if cid in ('21','100') else '3')
            self.assertEqual(slot['talentSelectionLineageClassId'], 19)
            self.assertEqual(slot['decision'], 311)
            self.assertTrue(slot['requiresSelectedAncestorTalent'])
            self.assertEqual(slot['sourceRankCap'], 4 if cid in ('20','99') else 2)
        for cid in ('32', '33', '34', '106', '107'):
            with self.subTest(class_id=cid):
                self.assertFalse(any(slot.get('id') == 112 for slot in self.c[cid]['slots']))

    def test_joint_elf_tank_review(self):
        for cid in ('19','20','21','22','23','24','99','100','101','102'):
            self.assertIn('230', self.c[cid]['natural'])
            self.assertEqual('123' in self.c[cid]['natural'], int(cid) not in (19,22))
        for cid in ('90','91','99','106'):
            c=self.c[cid]
            self.assertIn('335', c['natural'])
            self.assertNotIn('335', c['talents'])
            self.assertEqual(sum(s.get('id') == 368 for s in c['slots']), 1)
        self.assertEqual(self.d['passiveConversions']['scopedNaturalConversions']['335']['stunVulnerabilityMultiplier'], .85)
        for cid in ('20','99','106'):
            self.assertEqual(next(s['id'] for s in self.c[cid]['slots'] if s['key']=='4'),402)
        eva = self.c['99']
        self.assertEqual({s['key']:s['id'] for s in eva['slots'] if s['key'] in ('D','Hold D','R','Hold R')}, {'D':58,'Hold D':341,'R':368,'Hold R':351})
        self.assertEqual(eva['talents'], ['429','talent:cubic-mastery','talent:touch-of-life-mastery'])
        self.assertEqual(self.d['skills']['talent:touch-of-life-mastery']['design']['hpCostMultiplier'], .75)
        for cid in ('113','114'):
            self.assertNotIn('335',self.c[cid].get('natural',[]))

    def test_knight_power_strike_continuity(self):
        for cid in ('4','5'):
            c=self.c[cid]
            self.assertEqual([g['tap'][0]['id'] for g in c['bar'][:3]], [3,28,92])
            self.assertEqual(c['bar'][0]['tap'][0]['weapons'], ['Sword','Blunt'])
            self.assertFalse(c['bar'][0]['hold'])
        self.assertFalse(self.c['4']['bar'][3]['tap'])
        self.assertEqual([self.c['5']['bar'][3][k][0]['id'] for k in ('tap','hold')], [262,69])
        for cid in ('6','90','91'):
            self.assertFalse(any(s.get('id')==3 for s in self.c[cid]['slots']))
        q=self.c['1']['bar'][0]
        self.assertEqual([s['id'] for s in q['tap']], [255,245])
        self.assertFalse(q['hold'])

    def test_tattoo_data_and_assets(self):
        from build_wiki import load_icon_assets
        catalog=self.d['tattoos']
        self.assertEqual(len(catalog['items']),40)
        self.assertEqual(len(load_icon_assets()['dyes']),10)
        for item in catalog['items']:
            self.assertIn(item['icon'],load_icon_assets()['dyes'])
            self.assertNotEqual(item['gain'],item['loss'])
        self.assertEqual([(i['level'],i['slots'],i['maxPotency']) for i in catalog['milestones']], [(5,1,1),(10,2,2),(20,3,3),(30,3,4)])

    def test_armor_eligibility(self):
        reviewed=[c for c in self.c.values() if c['reviewed']]
        self.assertEqual({c['id'] for c in reviewed if set(c['armor'])=={'Light','Heavy'}},{2,88})
        self.assertEqual({c['id'] for c in reviewed if c['armor']==['Heavy']},{4,5,6,19,20,32,33,90,91,99,106})
        for c in reviewed:
            if c['armor']==['Light']:
                self.assertTrue({'231','232'}.isdisjoint(c['natural']))
        key='talent:adaptive-armor-mastery:warrior'
        self.assertEqual(self.c['89']['talentArmorVariants'][key],['Light'])
        self.assertEqual(self.c['88']['talentArmorVariants'][key],['Light','Heavy'])
        self.assertIn(key,self.c['89']['talents'])
        self.assertIn(key,self.c['88']['talents'])
