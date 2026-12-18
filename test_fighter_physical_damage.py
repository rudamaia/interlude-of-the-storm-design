import unittest
from fighter_physical_damage import physical_damage as d
class DamageTests(unittest.TestCase):
    def test_base(self): self.assertAlmostEqual(d(1000,700,random_roll=0),100)
    def test_shot(self): self.assertAlmostEqual(d(1000,700,soulshot=True,random_roll=0),200)
    def test_power(self): self.assertAlmostEqual(d(1000,700,power=500,soulshot=True,ssboost=1.5,random_roll=0),275)
    def test_crit(self): self.assertAlmostEqual(d(1000,700,critical=True,crit_vulnerability=.65,random_roll=0),130)
    def test_shield(self): self.assertAlmostEqual(d(1000,700,blocked=True,shield_def=300,random_roll=0),70)
    def test_perfect(self): self.assertEqual(d(1000,700,blocked=True,perfect=True,pvp_multiplier=2),2)
    def test_random(self): self.assertAlmostEqual(d(1000,700),105)
