import json
import tempfile
import unittest
from pathlib import Path

from skill_source import SkillSourceCatalog

ROOT = Path(__file__).resolve().parents[2]


class SkillSourceCatalogTests(unittest.TestCase):
    def test_lookup_preserves_raw_rank_tables_and_source_provenance(self):
        catalog = SkillSourceCatalog(ROOT)
        record = catalog.get(1, 2)
        self.assertEqual(record['status'], 'found')
        self.assertEqual(record['rank']['values']['#mpConsume'], '48')
        self.assertEqual(record['tables']['#mpConsume'][:2], ['47', '48'])
        self.assertEqual(record['source']['revision'], catalog.revision)
        self.assertEqual(record['source']['xmlLocator'], "skill[@id='1']")
        self.assertEqual(len(record['source']['shardDigest']), 64)

    def test_lookup_reports_missing_and_out_of_range_rank(self):
        catalog = SkillSourceCatalog(ROOT)
        self.assertEqual(catalog.get(999999)['status'], 'missing')
        result = catalog.get(1, 999)
        self.assertEqual(result['status'], 'unresolved')
        self.assertIn('exceeds source skill levels', result['reason'])

    def test_duplicate_ids_are_ambiguous(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp) / 'Reference/interlude-c6'
            shards = base / 'skills'
            shards.mkdir(parents=True)
            manifest = {'sourceRepository': 'fixture/repo', 'revision': 'r1', 'files': [
                {'path': 'Reference/interlude-c6/skills/0000-0099.json', 'source': 'a.xml'},
                {'path': 'Reference/interlude-c6/skills/0100-0199.json', 'source': 'b.xml'}]}
            (base / 'index.json').write_text(json.dumps(manifest))
            record = {'id': 4, 'name': 'Four', 'levels': 1, 'tables': {'#mpConsume': ['3']}}
            for name, source in [('0000-0099', 'a.xml'), ('0100-0199', 'b.xml')]:
                payload = {'sourceRevision': 'r1', 'sourcePath': source, 'skills': [record]}
                (shards / f'{name}.json').write_text(json.dumps(payload))
            shared = Path(temp) / 'Shared'
            shared.mkdir()
            (shared / 'source-acquisitions.json').write_text(json.dumps({'columns': [], 'skills': {}, 'classes': {}}))
            self.assertEqual(SkillSourceCatalog(temp).get(4)['status'], 'ambiguous')

    def test_audit_reports_ambiguous_active_table_without_selecting_a_value(self):
        catalog = SkillSourceCatalog(ROOT)
        report = catalog.audit_tables()
        self.assertEqual(report['skillIdsChecked'], 602)
        self.assertTrue(any(issue['skillId'] == 1048 and issue['table'] == '#mpConsume'
                            and issue['kind'] == 'ambiguousTable' for issue in report['issues']))
        rank = catalog.get(1048, 1)['rank']
        self.assertNotIn('#mpConsume', rank['values'])

    def test_audit_carries_direct_acquisition_columns_and_digests(self):
        report = SkillSourceCatalog(ROOT).audit()
        self.assertIn('acquisitionRows', report['counts'])
        self.assertEqual(len(report['provenance']['acquisitionsDigest']), 64)
        self.assertEqual(report['provenance']['revision'], 'f3d3b329657c0f031dab107e6d4ceb5ddad0bea6')
        self.assertIn(report['status'], ('ok', 'issues'))


if __name__ == '__main__':
    unittest.main()
