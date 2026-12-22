import unittest
from pathlib import Path

from design_contract import build_contract

ROOT = Path(__file__).resolve().parents[2]


class DesignContractTests(unittest.TestCase):
    def test_handoff_contains_resolved_design_and_explicit_blockers(self):
        contract = build_contract(ROOT)
        self.assertEqual(contract['schemaVersion'], 1)
        self.assertEqual(contract['coverage']['classes'], 89)
        self.assertEqual(len(contract['resolvedDesign']['classes']), 89)
        self.assertEqual(contract['readiness']['approvalProjection'], 'partial')
        self.assertFalse(contract['readiness']['runtimeExportable'])
        self.assertEqual(contract['coverage']['unmappedFields'], 212)
        self.assertTrue(any(fields['unmapped'] for fields in contract['classFieldAuthority'].values()))
        self.assertTrue(all(fields['mapped'] or fields['unmapped']
                            for fields in contract['classFieldAuthority'].values()))


if __name__ == '__main__':
    unittest.main()
