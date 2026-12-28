import copy
import unittest
from pathlib import Path

from approval_clauses import load_clause_index, validate_clause_file, validate_clause_index

ROOT = Path(__file__).resolve().parents[2]


class ApprovalClauseTests(unittest.TestCase):
    def test_versioned_schema_rejects_unknown_clause_fields(self):
        import json
        schema = json.loads((ROOT / 'Shared/approval-clauses/schema.json').read_text())
        document = json.loads((ROOT / 'Shared/approval-clauses/archer.json').read_text())
        document['clauses'][0]['resolvedOutputs'][0]['silentDefault'] = True
        with self.assertRaisesRegex(ValueError, 'schema validation failed'):
            validate_clause_file(document, schema, 'archer.json')

    def test_full_elf_scope_expands_to_existing_output_ids(self):
        import json
        raw = json.loads((ROOT / 'Shared/approval-clauses/elven-fighter.json').read_text())
        schema = json.loads((ROOT / 'Shared/approval-clauses/schema.json').read_text())
        source = raw['clauses'][0]
        resolved = next(clause for clause in load_clause_index(ROOT)['clauses']
                        if clause['id'] == source['id'])
        references = 0
        for original, output in zip(source['resolvedOutputs'], resolved['resolvedOutputs']):
            if original.get('sourceSkillIdsFromScope'):
                self.assertEqual(output['sourceSkillIds'], source['scope']['sourceSkillIds'])
                self.assertNotIn('sourceSkillIdsFromScope', output)
                references += 1
        self.assertEqual(references, 5)
        source['resolvedOutputs'][0]['sourceSkillIds'] = [3]
        with self.assertRaisesRegex(ValueError, 'schema validation failed'):
            validate_clause_file(raw, schema)

    def test_archer_approval_clauses_resolve_and_do_not_conflict(self):
        result = validate_clause_index(ROOT)
        self.assertEqual(result['validatedDecisions'], [2, 5, 6, 7, 9, 10, 14, 15, 17, 18, 19, 24, 25, 26, 34, 94, 131, 132, 149, 151, 172, 173, 180, 182, 187, 188, 190, 191, 193, 194, 195, 196, 200, 202, 203, 208, 210, 218, 226, 227, 231, 232, 234, 235, 237, 238, 239, 240, 241, 242, 244, 245, 246, 252, 253, 254, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269, 270, 272, 273, 275, 277, 278, 279, 280, 285, 286, 287, 288, 289, 290, 291, 292, 293, 294, 296, 297, 298, 299, 300, 301, 302, 303, 304, 305, 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, *range(319, 337)])
        self.assertEqual(result['clauses'], 139)
        self.assertEqual(result['targets'], 168)

    def test_disjoint_skill_scopes_do_not_conflict(self):
        import json
        document = load_clause_index(ROOT)
        clauses = {clause['decision']: clause for clause in document['clauses']}
        clauses[300]['scope']['sourceSkillIds'] = [303, 415]
        clauses[301]['scope']['sourceSkillIds'] = [416]
        self.assertEqual(validate_clause_index(ROOT, document)['clauses'], 139)

    def test_unprojected_clause_requires_explicit_reason(self):
        document = load_clause_index(ROOT)
        clause = next(c for c in document['clauses'] if c['decision'] == 194)
        clause['resolvedOutputs'] = []
        clause.pop('projectionNote', None)
        with self.assertRaisesRegex(ValueError, 'needs a projectionNote'):
            validate_clause_index(ROOT, document)

    def test_same_field_and_overlapping_scope_is_rejected(self):
        import json
        document = load_clause_index(ROOT)
        duplicate = copy.deepcopy(next(c for c in document['clauses'] if c['decision'] == 202))
        duplicate['id'] = 'decision:303:test-conflict'
        duplicate['decision'] = 303
        duplicate['historyHeading'] = 'Decision 303 — Owner correction: Rapid Shot and scope of non-stacking'
        duplicate['approvalKind'] = 'owner_correction'
        duplicate['scope'] = {'classIds': [24], 'sourceSkillIds': [77]}
        document['clauses'].append(duplicate)
        with self.assertRaisesRegex(ValueError, 'conflicting clauses'):
            validate_clause_index(ROOT, document)
