import unittest
from pathlib import Path

from progression_docs import render

ROOT = Path(__file__).resolve().parents[2]


class ProgressionDocsTests(unittest.TestCase):
    def test_stable_progression_document_matches_shared_resolver_output(self):
        self.assertEqual(render(ROOT), (ROOT / 'PROGRESSION-TABLE.md').read_text(encoding='utf-8'))

    def test_milestones_are_labeled_as_moba_and_base_has_no_tier_five_offer(self):
        document = render(ROOT)
        self.assertIn('**MOBA class milestone:**', document)
        self.assertNotIn('Source class level:', document)
        base = document.split('### Human Fighter — class 0', 1)[1].split('\n### ', 1)[0]
        self.assertIn('**MOBA class milestone:** 1', base)
        self.assertNotIn('talent offer tier(s): 5', base)

    def test_source_only_classes_and_unmapped_starter_bindings_are_not_granted(self):
        document = render(ROOT)
        self.assertIn('38 reviewed class records; 51 source-only class identities; 89 total source classes.', document)
        dark_starter = document.split('### Dark Fighter — class 31', 1)[1].split('\n### ', 1)[0]
        self.assertIn('Unresolved binding: source skill Power Strike (ID 3)', dark_starter)
        self.assertIn('Unresolved binding: source skill Drain Health (ID 70)', dark_starter)
        self.assertNotIn('Q Power Strike (ID 3)', dark_starter)


if __name__ == '__main__':
    unittest.main()
