import unittest
from fighter_reference_calculator import calculate, effective

class ReferenceTests(unittest.TestCase):
    def test_mapping(self):
        self.assertEqual([effective(x) for x in (1,10,20,30,40)], [1,20,40,68,80])
    def test_bronze(self):
        self.assertAlmostEqual(calculate(90,1,68,26)['p_def'],165.375)
    def test_shield(self):
        self.assertAlmostEqual(calculate(90,40,6364,6373,6377)['shield_rate_raw'],40)
    def test_mixed_grade(self):
        self.assertAlmostEqual(calculate(90,40,6364,6373)['m_def'],calculate(90,40,68,6373)['m_def'])
    def test_two_handed_shield(self):
        with self.assertRaises(ValueError): calculate(88,40,6580,6373,6377)
    def test_all_levels(self):
        for route in (88,89,90,91,92,93,106,107,108,109):
            for level in range(1,41):
                with self.subTest(route=route,level=level):
                    r=calculate(route,level,68,26)
                    self.assertTrue(all(r[k]>0 for k in ('max_hp','max_mp','p_atk','p_def','m_def','natural_hp_per_second','natural_mp_per_second')))
if __name__=='__main__': unittest.main()
