import unittest
from pathlib import Path
from design_resolver import resolve_design

ROOT=Path(__file__).resolve().parents[2]
class ElfFinalReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.classes=resolve_design(ROOT)['classes']
    def slots(self,cid):
        return {s['key']:s for s in self.classes[str(cid)]['slots']}
    def test_singer_group_hold_and_evolution(self):
        for cid in (21,100):
            s=self.slots(cid)
            self.assertEqual(s['Hold 2']['sequenceIds'],[264,266,305])
            self.assertEqual(s['2']['sequenceIds'],[265,304])
            self.assertTrue(any(i['key']=='2' and i['cooldownPolicy']=='independent' and i['holdSequenceIds']==[264,266,305] for i in self.classes[str(cid)]['slotInteractions']))
        self.assertEqual(self.slots(21)['E']['id'],98)
        self.assertEqual(self.slots(100)['E']['id'],407)
        self.assertNotIn('Hold E',self.slots(100))
        self.assertEqual(self.classes['100']['talents'],['428','talent:elven-blade-discipline','talent:silent-verse'])
    def test_dagger_bleed_focus_and_source_eligibility(self):
        for cid in (7,22,35,8,23,36,93,101,108):
            self.assertEqual(self.slots(cid)['Hold Q']['id'],96)
            self.assertEqual(self.slots(cid)['Hold Q']['weapons'],['Dagger'])
        for cid in (9,24,37,92,102,109):
            self.assertNotIn(96,[s.get('id') for s in self.slots(cid).values()])
        for cid in (23,36):
            self.assertEqual(self.slots(cid)['4']['id'],410)
        for cid,hold in [(101,356),(108,357)]:
            self.assertEqual(self.slots(cid)['4']['id'],355)
            self.assertEqual(self.slots(cid)['Hold 4']['id'],hold)
            self.assertEqual(self.slots(cid)['Hold 4']['exclusiveBuffGroup'],'focus')
            self.assertNotIn(410,[s.get('id') for s in self.slots(cid).values()])
        self.assertEqual(self.slots(93)['4']['id'],357)
        self.assertEqual(self.slots(93)['3']['id'],356)
        for cid in (23,101):
            self.assertEqual(self.slots(cid)['Hold W']['id'],102)
    def test_passive_and_archer_closure(self):
        for cid in (22,23,24,101,102,35,36,37,108,109):
            self.assertIn('225',self.classes[str(cid)]['natural'])
        for cid in (92,93,101,102,108,109):
            self.assertIn('330',self.classes[str(cid)]['natural'])
            self.assertNotIn(334,[s.get('id') for s in self.slots(cid).values()])
        for cid in (24,102):
            self.assertEqual(self.slots(cid)['Hold D']['id'],413)
            self.assertTrue({'303','415','416','99','225'}<=set(self.classes[str(cid)]['natural']))
        self.assertEqual(self.slots(102)['R']['id'],369)
        self.assertEqual(self.slots(101)['R']['id'],446)
