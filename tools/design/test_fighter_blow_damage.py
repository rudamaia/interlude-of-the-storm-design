import unittest
from fighter_blow_damage import *
class BlowTests(unittest.TestCase):
    def test_integer_dex(self): self.assertEqual(blow_probability(60,34),.6)
    def test_modifier(self): self.assertEqual(blow_probability(60,34,1.2),.72)
    def test_skill_crit(self): self.assertEqual(skill_critical_probability(10,30),.111)
    def test_base(self): self.assertAlmostEqual(blow_damage(1000,700,2000),300)
    def test_vulnerability(self): self.assertAlmostEqual(blow_damage(1000,700,2000,crit_vulnerability=.65),265)
    def test_shot(self): self.assertAlmostEqual(blow_damage(1000,700,2000,soulshot=True,ssboost=1.5),500)
    def test_double(self): self.assertAlmostEqual(blow_damage(1000,700,2000,skill_critical=True),600)
    def test_random(self): self.assertAlmostEqual(blow_damage(1000,700,2000,random_percent=-5),285)
