import json
import unittest
from pathlib import Path

from archer_controls import apply_human_bow, apply_shared_archer_design
from design_resolver import slot_override

ROOT = Path(__file__).resolve().parents[2]


class ArcherControlsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archer = json.loads((ROOT / 'Shared/archer-design.json').read_text())

    @staticmethod
    def node(class_id, slots):
        return {'id': class_id, 'slots': slots, 'natural': [], 'talents': [],
                'ancestry': [str(class_id)]}

    def test_shared_bow_layout_uses_data_scoped_professions_and_dark_holds(self):
        nodes = {
            '7': self.node(7, [{'key': 'Q', 'id': 56}]),
            '9': self.node(9, [{'key': 'Q', 'id': 56}, {'key': 'W', 'id': 24},
                                {'key': 'E', 'id': 19}, {'key': 'D', 'id': 417}]),
            '24': self.node(24, [{'key': 'Q', 'id': 56}, {'key': 'W', 'id': 24}]),
            '102': self.node(102, [{'key': 'Q', 'id': 56}, {'key': 'W', 'id': 24}, {'key': 'E', 'id': 343}]),
            '37': self.node(37, [{'key': 'Q', 'id': 56}, {'key': 'W', 'id': 101},
                                 {'key': 'Hold Q', 'id': 314}, {'key': 'E', 'id': 105}]),
            '92': self.node(92, [{'key': 'Q', 'id': 56}, {'key': 'W', 'id': 101},
                                 {'key': 'E', 'id': 343}]),
            '109': self.node(109, [{'key': 'Q', 'id': 101}, {'key': 'E', 'id': 354}]),
        }
        nodes['9']['parent'] = 7
        source = {'classes': {str(cid): [] for cid in nodes}}
        apply_shared_archer_design(nodes, source, self.archer, slot_override)
        self.assertEqual([(s['key'], s.get('id')) for s in nodes['9']['slots']], [('D', 417), ('Q', 19), ('W', 101)])
        self.assertEqual(nodes['9']['evolutions'], [
            {'fromSkillId': 56, 'toSkillId': 19, 'decision': 299}])
        self.assertEqual({s['key']: s['id'] for s in nodes['37']['slots']},
                         {'Q': 19, 'Hold Q': 314, 'W': 101})
        self.assertEqual({s['key']: s['id'] for s in nodes['92']['slots']},
                         {'Q': 19, 'W': 101, 'Hold W': 343, 'Hold E': 354})
        self.assertEqual({s['key']: s['id'] for s in nodes['109']['slots']},
                         {'Q': 19, 'Hold Q': 314, 'W': 101, 'Hold W': 343, 'Hold E': 354})
        self.assertFalse(any(slot.get('id') == 417 and slot.get('weapons') for slot in nodes['9']['slots']))
        self.assertTrue(all(slot.get('weapons') == ['Bow'] for cid in ('37', '92', '109')
                            for slot in nodes[cid]['slots'] if slot.get('id') in {19, 101, 314, 343, 354}))

    def test_human_bow_applies_only_data_scoped_d_and_selected_action(self):
        slots = [{'key': 'D', 'id': 999}, {'key': 'Hold D', 'id': 998}]
        apply_human_bow(slots, 92, self.archer, slot_override)
        self.assertEqual([(s['key'], s['id']) for s in slots], [('D', 417), ('Hold D', 313)])
        self.assertEqual(slots[1]['talent'], 313)
        self.assertNotIn('weapons', slots[0])
        self.assertEqual(slots[1]['weapons'], ['Bow'])
        outside = [{'key': 'D', 'id': 77}]
        apply_human_bow(outside, 37, self.archer, slot_override)
        self.assertEqual(outside, [{'key': 'D', 'id': 77}])

    def test_new_archer_fields_validate_against_schema(self):
        from jsonschema import Draft202012Validator
        schema = json.loads((ROOT / 'Shared/schemas/archer-design.schema.json').read_text())
        Draft202012Validator(schema).validate(self.archer)


if __name__ == '__main__':
    unittest.main()
