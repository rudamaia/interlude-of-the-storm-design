import copy
import unittest
from pathlib import Path

from approval_clauses import CLAUSE_FILE, validate_clause_index

ROOT = Path(__file__).resolve().parents[2]


class ApprovalClauseTests(unittest.TestCase):
    def test_archer_approval_clauses_resolve_and_do_not_conflict(self):
        result = validate_clause_index(ROOT)
        self.assertEqual(result['validatedDecisions'], [299, 300, 301, 302, 303])
        self.assertGreater(result['targets'], result['clauses'])

    def test_disjoint_skill_scopes_do_not_conflict(self):
        import json
        document = json.loads((ROOT / CLAUSE_FILE).read_text())
        clauses = {clause['decision']: clause for clause in document['clauses']}
        clauses[300]['scope']['sourceSkillIds'] = [303, 415]
        clauses[301]['scope']['sourceSkillIds'] = [416]
        self.assertEqual(validate_clause_index(ROOT, document)['clauses'], 5)

    def test_same_field_and_overlapping_scope_is_rejected(self):
        import json
        document = json.loads((ROOT / CLAUSE_FILE).read_text())
        duplicate = copy.deepcopy(document['clauses'][0])
        duplicate['id'] = 'decision:303:test-conflict'
        duplicate['decision'] = 303
        duplicate['historyHeading'] = 'Decision 303 — Owner correction: Rapid Shot and scope of non-stacking'
        duplicate['scope'] = {'classIds': [9], 'sourceSkillIds': [19]}
        document['clauses'].append(duplicate)
        with self.assertRaisesRegex(ValueError, 'conflicting clauses'):
            validate_clause_index(ROOT, document)
