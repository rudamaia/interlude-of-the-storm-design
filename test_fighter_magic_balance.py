import unittest
from fighter_magic_balance import *
class MagicTests(unittest.TestCase):
    def test_stats(self):
        self.assertEqual(magic_stats(11),(213,.003))
        self.assertEqual(magic_stats(12),(226,.003))
    def test_shots(self):
        self.assertAlmostEqual(magic_damage(100,200,108,shot=4),2*magic_damage(100,200,108))
    def test_crit(self):
        self.assertAlmostEqual(magic_damage(100,200,108,critical=True),3*magic_damage(100,200,108))
    def test_heal(self):
        self.assertEqual(heal(546,1000,shot=4),819)
    def test_percent(self):
        self.assertEqual(heal(50,3000,shot=4,effectiveness=.5,kind="percent",max_hp=4000),2000)
    def test_drain(self):
        self.assertEqual(drain(600,400,1000,.8),320)
        self.assertEqual(drain(600,400,50,.8),50)
