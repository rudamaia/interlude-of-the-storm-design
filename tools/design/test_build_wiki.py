import unittest
from build_wiki import build_data

class WikiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = build_data()
        cls.c = cls.d['classes']

    def test_coverage_and_source_only(self):
        self.assertEqual(self.d['counts'], {'classes':89,'reviewed':27,'sourceSkills':602})
        for c in self.c.values():
            if not c['reviewed']:
                self.assertNotIn('talents',c)
                self.assertNotIn('slots',c)
                self.assertNotIn('fallbacks',c)

    def test_current_talents(self):
        for cid, ids in {'7':[256,312,169],'35':[256,312,169],'1':[256,312,211],
                         '2':[451,290,287],'8':[171,356,137],'9':[313,137,131],
                         '36':[209,171,233],'37':[208,171,233]}.items():
            self.assertEqual(self.c[cid]['talents'],list(map(str,ids)))
        self.assertEqual(self.c['0']['talents'],[])
        self.assertEqual(self.c['31']['talents'],[])

    def test_slots_and_fallbacks(self):
        for c in self.c.values():
            if not c['reviewed']: continue
            for s in c['slots']:
                self.assertNotIn(str(s.get('id')),c['fallbacks'])
            for i in c['fallbacks']:
                self.assertNotEqual(self.d['policy']['fallbacks'][i]['designScope'],'source_policy_only')
        self.assertTrue(any(s.get('id')==287 and s.get('talent')==287 for s in self.c['2']['slots']))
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
            self.assertFalse(d['tap'])
            self.assertEqual(d['hold'][0]['talent'],313)
        t=self.c['106']['bar']
        self.assertEqual([(g['tap'][0]['id'],g['hold'][0]['id']) for g in t[:5]],
                         [(28,18),(122,129),(401,352),(105,289),(402,279)])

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
                if sid.isdigit(): self.assertIn(sid,assets['skills'])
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
