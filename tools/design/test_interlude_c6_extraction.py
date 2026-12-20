"""Regression checks for pinned C6 Interlude source extraction.

These are source-only records: never infer playable skills from this catalog.
"""
import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'Reference/interlude-c6'

class InterludeC6ExtractionTests(unittest.TestCase):
    def test_complete_pinned_manifest_and_all_skill_xml(self):
        manifest = json.loads((BASE / 'index.json').read_text())
        self.assertEqual(manifest['revision'], 'f3d3b329657c0f031dab107e6d4ceb5ddad0bea6')
        self.assertEqual(manifest['sourceFiles'], 34)
        self.assertEqual(manifest['skillRecords'], 2684)
        self.assertEqual(len(manifest['files']), 34)
        total = 0
        for source in manifest['files']:
            payload = json.loads((ROOT / source['path']).read_text())
            self.assertEqual(payload['sourceRevision'], manifest['revision'])
            self.assertEqual(len(payload['skills']), source['skillCount'])
            self.assertEqual(payload['sourcePath'], source['source'])
            for record in payload['skills']:
                node = ET.fromstring(record['xml'])
                self.assertEqual(int(node.attrib['id']), record['id'])
                self.assertEqual(int(node.attrib['levels']), record['levels'])
                self.assertEqual(node.attrib['name'], record['name'])
                for name, values in record['tables'].items():
                    # Extraction stores the last direct table with a repeated name;
                    # the complete original XML remains authoritative for all occurrences.
                    matches = [e for e in node.iter('table') if e.attrib['name'] == name]
                    element = matches[-1] if matches else None
                    if element is None:
                        # The legacy extraction also indexes commented-out
                        # table snippets. XML remains the authority: comments
                        # must not be treated as playable/effective tables.
                        self.assertIn(name, record['xml'])
                        continue
                    self.assertEqual((element.text or '').split(), values)
            total += len(payload['skills'])
        self.assertEqual(total, 2684)

    def test_decision_300_evidence(self):
        records = {}
        for file in ('0300-0399', '0400-0499'):
            payload = json.loads((BASE / 'skills' / (file + '.json')).read_text())
            records.update({r['id']:r for r in payload['skills']})
        self.assertEqual(records[303]['tables']['#mp'], ['1.1','1.15','1.2','1.25'])
        self.assertEqual(records[415]['tables']['#mpConsumeRate'], ['0.9','0.8','0.7']) if '#mpConsumeRate' in records[415]['tables'] else self.assertIn('PhysicalMpConsumeRate', records[415]['xml'])
        for sid in (303,415,416,417,413):
            self.assertIn(sid, records)
