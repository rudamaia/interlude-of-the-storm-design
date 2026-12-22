import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator, ValidationError

from design_contract import render_contract

ROOT = Path(__file__).resolve().parents[2]


class DesignContractTests(unittest.TestCase):
    def test_handoff_contains_resolved_design_and_explicit_blockers(self):
        rendered = render_contract(ROOT)
        self.assertEqual(rendered, (ROOT / 'docs/implementation/design-contract.json').read_text(encoding='utf-8'))
        contract = json.loads(rendered)
        self.assertEqual(contract['schemaVersion'], 2)
        audit = contract['sourceAudit']
        self.assertEqual(audit['counts']['matchedRows'], audit['counts']['acquisitionRows'])
        self.assertEqual(audit['counts']['uniqueSkillIds'], 602)
        classes = contract['resolvedDesign']['classes']
        self.assertEqual(set(contract['progressionStages']), {k for k, v in classes.items() if v['reviewed']})
        for class_id, stage in contract['progressionStages'].items():
            for pointer in stage['slotsAdded'] + stage['slotsRemoved']:
                _, _, owner, _, index = pointer.split('/')
                ancestry = [cid for cid in classes[class_id]['ancestry'] if classes[cid]['reviewed']]
                self.assertEqual(owner, class_id if pointer in stage['slotsAdded'] else ancestry[-2])
                self.assertIn('key', classes[owner]['slots'][int(index)])
            for refs in contract['classFieldAuthority'][class_id]['mapped'].values():
                self.assertTrue(set(refs) <= contract['clauseIndex'].keys())
        self.assertEqual(contract['coverage']['classes'], 89)
        self.assertEqual(contract['validatedSourceRecords'], {
            'classes': 89, 'acquisitionClasses': 89, 'rosterClasses': 27, 'sourceSkillIds': 602,
        })
        self.assertEqual(len(contract['resolvedDesign']['classes']), 89)
        self.assertEqual(contract['readiness']['approvalProjection'], 'complete')
        self.assertFalse(contract['readiness']['runtimeExportable'])
        self.assertEqual(contract['coverage']['resolvedFields'], 2235)
        self.assertEqual(contract['coverage']['mappedFields'], 2235)
        self.assertEqual(contract['coverage']['unmappedFields'], 0)
        self.assertFalse(any(fields['unmapped'] for fields in contract['classFieldAuthority'].values()))
        for index in range(4):
            self.assertEqual(contract['classFieldAuthority']['31']['mapped'][f'/slots/{index}/id'],
                             ['decision:305:dark-fighter-starter-bindings'])
        self.assertTrue(all(fields['mapped'] or fields['unmapped']
                            for fields in contract['classFieldAuthority'].values()))

    def test_contract_schema_rejects_unsupported_resolved_cooldown_policy(self):
        contract = json.loads(render_contract(ROOT))
        schema = json.loads((ROOT / 'Shared/schemas/design-contract.schema.json').read_text(encoding='utf-8'))
        contract['resolvedDesign']['classes']['33']['slotInteractions'][0]['cooldownPolicy'] = 'shared'
        with self.assertRaises(ValidationError):
            Draft202012Validator(schema).validate(contract)


if __name__ == '__main__':
    unittest.main()
