import json
import unittest
from pathlib import Path

from design_contract import render_contract

ROOT = Path(__file__).resolve().parents[2]


class DesignContractTests(unittest.TestCase):
    def test_handoff_contains_resolved_design_and_explicit_blockers(self):
        rendered = render_contract(ROOT)
        self.assertEqual(rendered, (ROOT / 'docs/implementation/design-contract.json').read_text(encoding='utf-8'))
        contract = json.loads(rendered)
        self.assertEqual(contract['schemaVersion'], 1)
        self.assertEqual(contract['coverage']['classes'], 89)
        self.assertEqual(contract['validatedSourceRecords'], {
            'classes': 89, 'acquisitionClasses': 89, 'rosterClasses': 27, 'sourceSkillIds': 602,
        })
        self.assertEqual(len(contract['resolvedDesign']['classes']), 89)
        self.assertEqual(contract['readiness']['approvalProjection'], 'partial')
        self.assertFalse(contract['readiness']['runtimeExportable'])
        self.assertEqual(contract['coverage']['unmappedFields'], 210)
        self.assertTrue(any(fields['unmapped'] for fields in contract['classFieldAuthority'].values()))
        self.assertTrue(all(fields['mapped'] or fields['unmapped']
                            for fields in contract['classFieldAuthority'].values()))


if __name__ == '__main__':
    unittest.main()
