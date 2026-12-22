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
            'mappedFields': 2235,
            'unmappedFields': 0,
            'coveragePercent': 100.0,
            'unmappedByFieldType': {},
        })
        self.assertIn('not infer approval', report['meaning'])
        self.assertEqual(len(report['classesById']), 89)
        self.assertFalse(any(item['unmappedFieldPointers'] for item in report['classesById']))
        self.assertEqual(report['explicitUnmappedAuthority'], [])


if __name__ == '__main__':
    unittest.main()
