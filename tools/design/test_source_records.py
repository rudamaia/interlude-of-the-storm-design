import json
import tempfile
import unittest
from pathlib import Path

from source_records import validate_core_source_records

ROOT = Path(__file__).resolve().parents[2]


class SourceRecordTests(unittest.TestCase):
    def test_canonical_hierarchy_and_acquisitions_have_valid_shape_and_references(self):
        summary = validate_core_source_records(ROOT)
        self.assertEqual(summary, {
            'classes': 89, 'acquisitionClasses': 89, 'rosterClasses': 27, 'sourceSkillIds': 602,
        })

    def test_rejects_embedded_class_id_that_differs_from_its_identity_key(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for relative in ('Shared/class-hierarchy.json', 'Shared/source-acquisitions.json',
                             'Shared/schemas/class-hierarchy.schema.json',
                             'Shared/schemas/source-acquisitions.schema.json',
                             'Shared/schemas/knight-design.schema.json', 'Shared/knight-design.json',
                             'Shared/schemas/legacy-class-roster.schema.json',
                             'HumanFighter/classes.json', 'DarkFighter/classes.json'):
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / relative).read_bytes())
            hierarchy_path = root / 'Shared/class-hierarchy.json'
            hierarchy = json.loads(hierarchy_path.read_text(encoding='utf-8'))
            hierarchy['classes']['0']['id'] = 1
            hierarchy_path.write_text(json.dumps(hierarchy), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'does not match embedded id'):
                validate_core_source_records(root)

    def test_rejects_cyclic_source_ancestry(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for relative in ('Shared/class-hierarchy.json', 'Shared/source-acquisitions.json',
                             'Shared/schemas/class-hierarchy.schema.json',
                             'Shared/schemas/source-acquisitions.schema.json',
                             'Shared/schemas/knight-design.schema.json', 'Shared/knight-design.json',
                             'Shared/schemas/legacy-class-roster.schema.json',
                             'HumanFighter/classes.json', 'DarkFighter/classes.json'):
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / relative).read_bytes())
            hierarchy_path = root / 'Shared/class-hierarchy.json'
            hierarchy = json.loads(hierarchy_path.read_text(encoding='utf-8'))
            hierarchy['classes']['0']['parent'] = 1
            hierarchy_path.write_text(json.dumps(hierarchy), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'ancestry cycle'):
                validate_core_source_records(root)

    def test_scoped_knight_overlay_schema_rejects_changed_focus_mind_rank_table(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for relative in ('Shared/class-hierarchy.json', 'Shared/source-acquisitions.json',
                             'Shared/schemas/class-hierarchy.schema.json',
                             'Shared/schemas/source-acquisitions.schema.json',
                             'Shared/schemas/legacy-class-roster.schema.json',
                             'Shared/schemas/knight-design.schema.json', 'Shared/knight-design.json',
                             'HumanFighter/classes.json', 'DarkFighter/classes.json'):
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / relative).read_bytes())
            design_path = root / 'Shared/knight-design.json'
            design = json.loads(design_path.read_text(encoding='utf-8'))
            design['shared']['focusMindTalent']['rankValuesPer3Seconds'][0] = 1.2
            design_path.write_text(json.dumps(design), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'knight-design.json.*rankValuesPer3Seconds'):
                validate_core_source_records(root)

    def test_scoped_knight_overlay_schema_rejects_changed_majesty_cooldown(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for relative in ('Shared/class-hierarchy.json', 'Shared/source-acquisitions.json',
                             'Shared/schemas/class-hierarchy.schema.json',
                             'Shared/schemas/source-acquisitions.schema.json',
                             'Shared/schemas/legacy-class-roster.schema.json',
                             'Shared/schemas/knight-design.schema.json', 'Shared/knight-design.json',
                             'HumanFighter/classes.json', 'DarkFighter/classes.json'):
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / relative).read_bytes())
            design_path = root / 'Shared/knight-design.json'
            design = json.loads(design_path.read_text(encoding='utf-8'))
            design['shared']['majestyBuff']['cooldownSeconds'] = 61
            design_path.write_text(json.dumps(design), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'knight-design.json.*cooldownSeconds'):
                validate_core_source_records(root)


if __name__ == '__main__':
    unittest.main()
