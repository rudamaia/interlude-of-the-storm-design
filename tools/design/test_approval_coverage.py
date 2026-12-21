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
            'resolvedFields': 2178,
            'mappedFields': 1700,
            'unmappedFields': 478,
            'coveragePercent': 78.1,
            'unmappedByFieldType': {'natural': 259, 'slots': 139, 'talents': 80},
        })
        self.assertIn('not infer approval', report['meaning'])
        self.assertEqual(len(report['classesById']), 89)
        self.assertTrue(any(item['unmappedFieldPointers'] for item in report['classesById']))


if __name__ == '__main__':
    unittest.main()
