import copy
import json
import unittest
from pathlib import Path
from rogue_controls import apply_rogue_controls, validate_rogue_controls

ROOT = Path(__file__).resolve().parents[2]


class RogueControlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rogue = json.loads((ROOT / 'Shared/rogue-design.json').read_text())
        cls.elf = json.loads((ROOT / 'Shared/elven-fighter-design.json').read_text())
        cls.source = json.loads((ROOT / 'Shared/source-acquisitions.json').read_text())

    def test_core_and_partial_bleed_deltas_preserve_order_weapons_and_owners(self):
        expected = {
            7: [('Q', 16, 328, 'Dagger'), ('Hold Q', 96, 328, 'Dagger'),
                ('W', 56, 277, 'Bow'), ('Hold W', 101, 277, 'Bow')],
            35: [('Q', 16, 328, 'Dagger'), ('Hold Q',96,328,'Dagger'), ('W', 56, 277, 'Bow'),
                 ('Hold W', 101, 277, 'Bow')],
            22: [('W', 56, 277, 'Bow'), ('Hold W', 101, 277, 'Bow'),
                 ('1', 21, 297, None), ('2', 61, 297, None),
                 ('Q', 16, 328, 'Dagger'), ('Hold Q', 96, 328, 'Dagger'),
                 ('E', 102, 297, None), ('D', 58, 297, None)],
        }
        for cid, want in expected.items():
            slots = [{'key':k, 'id':sid, **({'decision':297} if cid == 22 else {})}
                     for k, sid in [('E', 102), ('Q', 999), ('W', 999), ('1', 21), ('2', 61), ('D', 58)]]
            klass = {'slots': slots}
            apply_rogue_controls(klass, cid, self.rogue, self.source, self.elf)
            focus = klass['slots'] if cid == 22 else [s for s in klass['slots'] if s['key'] in {'Q','Hold Q','W','Hold W'}]
            actual = [(s['key'], s['id'], s.get('decision', 297), s.get('weapons',[None])[0]) for s in focus]
            self.assertEqual(want, actual)
            self.assertTrue(any(s['key'] == 'E' and s['id'] == 102 for s in klass['slots']))

    def test_rejects_source_ineligible_bleed_extension(self):
        source = copy.deepcopy(self.source)
        source['classes']['22'] = [row for row in source['classes']['22'] if row[0] != 96]
        with self.assertRaisesRegex(ValueError, 'Class 22 does not directly acquire.*96'):
            validate_rogue_controls(self.rogue, source, self.elf)

    def test_rejects_bleed_scope_conflict(self):
        rogue = copy.deepcopy(self.rogue)
        rogue['sharedControls']['extensions']['bleedHoldQ']['eligibleClassIds'].append(35)
        with self.assertRaisesRegex(ValueError, 'Bleed Hold Q is approved for'):
            validate_rogue_controls(rogue, self.source, self.elf)


if __name__ == '__main__':
    unittest.main()
