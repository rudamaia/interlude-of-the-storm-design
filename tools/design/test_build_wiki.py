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
