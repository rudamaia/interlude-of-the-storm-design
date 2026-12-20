import unittest
from fighter_combat_probability import *
class ProbabilityTests(unittest.TestCase):
    def test_accuracy(self): self.assertEqual(accuracy_evasion(30,80,-3,7),(123,133))
    def test_position(self): self.assertAlmostEqual(condition_multiplier('back',51,True),1.03)
    def test_height_boundary(self): self.assertEqual(condition_multiplier('front',50),1)
    def test_hit(self): self.assertEqual(hit_probability(100,100),.801)
    def test_limits(self): self.assertEqual((hit_probability(0,100),hit_probability(100,0)),(.201,.981))
    def test_critical(self): self.assertEqual(critical_rate(12,30),132)
    def test_shield(self): self.assertEqual(shield_probability(40,30,bow=True),.58)
    def test_facing(self): self.assertEqual(shield_probability(40,30,facing_eligible=False),0)
    def test_aegis(self): self.assertEqual(shield_probability(40,30,facing_eligible=False,aegis=True),.44)
