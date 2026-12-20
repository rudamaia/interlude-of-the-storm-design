import unittest
from fighter_skill_timing import skill_timing
class TimingTests(unittest.TestCase):
    def test_neutral(self): self.assertEqual(skill_timing(1080,720,13000,333),dict(hit_ms=1080,recovery_ms=720,reuse_ms=13000,execution_ms=1800))
    def test_speed(self): self.assertEqual(skill_timing(1080,720,13000,666)['reuse_ms'],6500)
    def test_shot(self): self.assertEqual(skill_timing(1000,500,10000,333,magic=True,spiritshot=True)['execution_ms'],1050)
    def test_physical_shot(self): self.assertEqual(skill_timing(1000,500,10000,333,spiritshot=True)['execution_ms'],1500)
    def test_static(self): self.assertEqual(skill_timing(1000,500,10000,666,static_hit=True,static_reuse=True)['execution_ms'],1500)
    def test_truncation(self): self.assertEqual(skill_timing(1000,500,1001,666,reuse_modifier=.75)['reuse_ms'],375)
    def test_mastery(self): self.assertEqual(skill_timing(1000,500,10000,333,mastery_reset=True)['reuse_ms'],0)
    def test_invalid(self):
        with self.assertRaises(ValueError): skill_timing(1000,500,10000,0)
