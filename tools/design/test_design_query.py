import unittest
from pathlib import Path

from build_wiki import build_data
from design_query import class_query

ROOT = Path(__file__).resolve().parents[2]


class DesignQueryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.design = build_data()

    def test_query_returns_the_same_resolved_record_for_every_class(self):
        for cid, resolved in self.design['classes'].items():
            with self.subTest(class_id=cid):
                query = class_query(ROOT, self.design, cid)
                self.assertEqual(query['resolved'], resolved)
                self.assertEqual(query['provenance']['identity']['jsonPointer'], f'/classes/{cid}')
                self.assertEqual(query['provenance']['sourceAcquisition']['path'],
                                 'Shared/source-acquisitions.json')
                self.assertIn('does not authorize', query['provenance']['sourceAcquisition']['meaning'])

    def test_reviewed_input_locator_is_present_only_for_reviewed_classes(self):
        self.assertIsNotNone(class_query(ROOT, self.design, '92')['provenance']['reviewedClassInput'])
        self.assertIsNone(class_query(ROOT, self.design, '10')['provenance']['reviewedClassInput'])

    def test_unknown_class_is_not_guessed(self):
        with self.assertRaisesRegex(KeyError, 'Unknown class ID: 99999'):
            class_query(ROOT, self.design, '99999')
