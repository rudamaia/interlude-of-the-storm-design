import json
import unittest
from pathlib import Path

from approval_coverage import OUTPUT, render_report

ROOT = Path(__file__).resolve().parents[2]


class ApprovalCoverageTests(unittest.TestCase):
    def test_generated_map_is_current_and_never_labels_unmapped_fields_as_unapproved(self):
        rendered = render_report(ROOT)
        self.assertEqual(rendered, (ROOT / OUTPUT).read_text(encoding='utf-8'))
        report = json.loads(rendered)
        self.assertEqual(report['summary'], {
            'classes': 89,
            'resolvedFields': 2235,
            'mappedFields': 2231,
            'unmappedFields': 4,
            'coveragePercent': 99.8,
            'unmappedByFieldType': {'slots': 4},
        })
        self.assertIn('not infer approval', report['meaning'])
        self.assertEqual(len(report['classesById']), 89)
        self.assertTrue(any(item['unmappedFieldPointers'] for item in report['classesById']))
        self.assertEqual(report['explicitUnmappedAuthority'], [{
            'classId': 31,
            'decision': 239,
            'status': 'exact_binding_reconciliation_pending',
            'meaning': 'Decision 239 lists the Dark Fighter starter actions and proposes Q/W/E/D bindings, but explicitly leaves the exact bindings subject to Human binding reconciliation.',
            'fields': [
                {'pointer': '/slots/0/id', 'sourceSkillId': 3},
                {'pointer': '/slots/1/id', 'sourceSkillId': 16},
                {'pointer': '/slots/2/id', 'sourceSkillId': 56},
                {'pointer': '/slots/3/id', 'sourceSkillId': 70},
            ],
        }])


if __name__ == '__main__':
    unittest.main()
