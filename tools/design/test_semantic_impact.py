import json
import unittest
from pathlib import Path

from semantic_impact import OUTPUT, render_report

ROOT = Path(__file__).resolve().parents[2]


class SemanticImpactTests(unittest.TestCase):
    def test_generated_reverse_map_is_current_and_scoped(self):
        rendered = render_report(ROOT)
        self.assertEqual(rendered, (ROOT / OUTPUT).read_text(encoding='utf-8'))
        report = json.loads(rendered)
        self.assertEqual(report['summary']['clauses'], 90)
        self.assertEqual(report['summary']['affectedClasses'], 89)
        by_id = {clause['clauseId']: clause for clause in report['clauses']}
        focus_mind = by_id['decision:173:knight-focus-mind-talent']
        self.assertEqual(focus_mind['affectedClasses'], [{
            'classId': 4,
            'resolvedFieldPointers': ['/talents/1'],
        }])
        elf_songs = by_id['decision:297:elven-song-sequence']
        self.assertTrue(all(item['classId'] in (21, 100) for item in elf_songs['affectedClasses']))
        self.assertEqual(by_id['decision:268:phantom-ranger-critical-power']['projectionStatus'], 'superseded')
        self.assertEqual(by_id['decision:303:exact-aura-provider-pairs']['projectionStatus'], 'policy_only')
        self.assertEqual(by_id['decision:195:esprit-adventurer-inherited-offer']['projectionStatus'], 'not_projected')
        self.assertEqual(report['summary']['unprojectedClauses'], 1)
        self.assertIn('navigational evidence', report['meaning'])


if __name__ == '__main__':
    unittest.main()
