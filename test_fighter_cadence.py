import unittest
from fighter_cadence import cadence,dex_bonus

class CadenceTests(unittest.TestCase):
    def test_dex(self): self.assertEqual(dex_bonus(30),1.1)
    def test_sword(self): self.assertEqual(cadence(379,1.1)['cycle_ms'],1129)
    def test_bow(self):
        r=cadence(293,1.1,bow=True)
        self.assertEqual((r['attack_speed'],r['attack_ms'],r['reuse_ms'],r['cycle_ms']),(322,1459,1607,3066))
    def test_dual(self):
        r=cadence(325,1.1,dual=True)
        self.assertEqual(r['hit_times_ms'],(329,658))
    def test_cap(self): self.assertEqual(cadence(433,1.1,speed_multiplier=10)['attack_speed'],1500)
    def test_reuse(self): self.assertEqual(cadence(293,1.1,bow=True,reuse_modifier=.5)['reuse_ms'],803)
    def test_invalid(self):
        with self.assertRaises(ValueError): cadence(293,1.1,bow=True,dual=True)
