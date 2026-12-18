import unittest
from fighter_effect_probability import effect_probability as p
class Effects(unittest.TestCase):
    def test_neutral(self): self.assertEqual(p(80),.72)
    def test_save(self): self.assertEqual(p(80,save_bonus=1.6),.45)
    def test_resist(self): self.assertEqual(p(80,vulnerability=.3),.4)
    def test_zero_source(self): self.assertEqual(p(80,vulnerability=0),.8)
    def test_magic(self): self.assertEqual(p(80,magic=True,matk=100,mdef=200,shot=4),.99)
    def test_levels(self):
        self.assertEqual(p(80,level_dependent=True,skill_level=40,target_level=41),.67)
        self.assertEqual(p(80,level_dependent=True,skill_level=40,target_level=39),.77)
    def test_immunity(self): self.assertEqual(p(100,immune=True),0)
    def test_bounds(self):
        self.assertEqual(p(0),.01)
        self.assertEqual(p(1000),.99)
