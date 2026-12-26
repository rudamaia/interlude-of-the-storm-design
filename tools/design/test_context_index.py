"""Navigation regressions: preserve provenance and reject stale/ambiguous data.

These tests do not approve or grant any gameplay behavior.
"""
import contextlib
from copy import deepcopy
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import context_index as ci


class ContextIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = ci.make_index()

    def test_counts_distinguish_records_identities_and_classes(self):
        counts = self.index['counts']
        self.assertEqual(counts['sourceSkillRecords'], 2684)
        self.assertEqual(counts['classes'], 89)
        self.assertEqual(counts['skillIdentities'], 2683)
        self.assertEqual(counts['primaryHistoryDecisionIds'], 289)

    def test_duplicate_original_occurrences_are_not_overwritten(self):
        record = self.index['skills']['4457']
        self.assertEqual(len(record['source']), 2)
        locations = [ci.expand(self.index, loc) for loc in record['source']]
        self.assertEqual(len({loc['pointer'] for loc in locations}), 2)
        self.assertTrue(all(loc['role'] == 'source_evidence' for loc in locations))

    def test_entity_namespaces_do_not_guess_from_integers(self):
        refs = list(ci.typed_references({
            'classId': 99, 'rank': 99, 'level': 99, 'decision': 99,
            'id': 99, 'unrecognizedNumbers': [99], 'skillId': 416,
            'sourceSkills': [{'id': 415}],
        }))
        self.assertIn(('class', '99', '/classId'), refs)
        self.assertIn(('decision', '99', '/decision'), refs)
        self.assertIn(('skill', '416', '/skillId'), refs)
        self.assertIn(('skill', '415', '/sourceSkills/0/id'), refs)
        self.assertFalse(any(kind == 'skill' and key == '99' for kind, key, _ in refs))

    def test_every_json_locator_resolves(self):
        cache = {}
        for namespace, bucket in (('skill', 'skills'), ('class', 'classes'), ('decision', 'decisions')):
            for entity_id, rec in self.index[bucket].items():
                locations = list(rec['refs'])
                if namespace == 'skill':
                    locations += rec['source']
                elif namespace == 'class':
                    locations.append(rec['source'])
                if 'acquisition' in rec:
                    locations.append(rec['acquisition'])
                for loc in locations:
                    expanded = ci.expand(self.index, loc)
                    path = expanded['path']
                    if path not in cache:
                        cache[path] = ci.read_json(ci.ROOT, path)
                    value = cache[path]
                    with self.subTest(entity=namespace + ':' + entity_id, location=expanded):
                        for token in expanded['pointer'].split('/')[1:]:
                            token = token.replace('~1', '/').replace('~0', '~')
                            value = value[int(token)] if isinstance(value, list) else value[token]

    def test_archer_queries_find_current_and_historical_locations(self):
        expected = {
            99: ('Shared/rogue-design.json', '/approvedRapidShot/sourceId'),
            415: ('Shared/archer-design.json', '/shared/resourcePassiveConversion/sourceIds/1'),
            416: ('Shared/archer-design.json', '/shared/blessingOfSagittariusDecision301/sourceId'),
        }
        for sid, target in expected.items():
            context = ci.context(self.index, 'skill', sid)
            refs = {(loc['path'], loc['pointer']) for loc in context['references']['items']}
            self.assertIn(target, refs)
            self.assertEqual(context['playableGrant'], 'not_resolved_by_navigation')
            self.assertTrue(context['sourceEvidence'])
            self.assertIn('consumers', context)
            self.assertGreater(context['consumers']['total'], 0)
            self.assertLess(len(json.dumps(context).encode()), 8000)

    def test_source_only_lookup_does_not_infer_approval(self):
        context = ci.context(self.index, 'skill', 72)
        self.assertEqual(context['playableGrant'], 'not_resolved_by_navigation')
        self.assertNotIn('approved', context)
        self.assertIn('not playable grants', context['warning'])

    def test_class_query_separates_ancestry_from_playable_kit(self):
        context = ci.context(self.index, 'class', 109)
        self.assertEqual(context['sourceAncestry'][-2:], [37, 109])
        self.assertEqual(context['playableKit'], 'not_resolved_by_navigation')

    def test_history_preserves_revisions_without_latest_wins(self):
        context = ci.context(self.index, 'decision', 154)
        self.assertGreaterEqual(context['history']['total'], 2)
        self.assertEqual(context['approvalStatus'], 'not_inferred_from_history_heading')
        self.assertTrue(all(x['line'] <= x['endLine'] for x in context['history']['items']))

    def test_missing_primary_history_can_have_explicit_supplementary_evidence(self):
        context = ci.context(self.index, 'decision', 135)
        self.assertTrue(context['history']['items'])
        self.assertTrue(all(x['kind'] == 'supplementary_history_heading'
                            and x['path'].startswith('docs/design/')
                            for x in context['history']['items']))

    def test_reference_and_impact_results_report_truncation(self):
        context = ci.context(self.index, 'skill', 99, limit=1)
        self.assertEqual(len(context['references']['items']), 1)
        self.assertGreater(context['references']['omitted'], 0)
        impact = ci.impact(self.index, 'Shared/rogue-design.json', limit=1)
        self.assertLessEqual(len(impact['directConsumers']['items']), 1)
        self.assertLessEqual(len(impact['transitiveConsumers']['items']), 1)
        self.assertLessEqual(len(impact['mentionedEntities']['items']), 1)
        self.assertEqual(impact['semanticImpact'], 'not_proven_by_path_or_entity_matches')

    def test_source_revision_disagreement_is_rejected(self):
        original = ci.read_json

        def wrong_revision(root, path):
            value = original(root, path)
            if path == 'Reference/interlude-c6/skills/0000-0099.json':
                value['sourceRevision'] = 'different-source-revision'
            return value

        with patch.object(ci, 'read_json', side_effect=wrong_revision):
            with self.assertRaisesRegex(ValueError, 'provenance/count mismatch'):
                ci.make_index()

    def test_render_is_deterministic_and_generator_is_an_input(self):
        self.assertEqual(ci.render(self.index), ci.render(ci.make_index()))
        self.assertIn('tools/design/context_index.py', [p for p, _, _ in self.index['files']])
        self.assertNotIn(ci.OUTPUT, [p for p, _, _ in self.index['files']])

    def test_rendered_index_is_valid_json_and_round_trips_all_content(self):
        parsed = json.loads(ci.render(self.index))
        self.assertEqual(json.dumps(parsed, sort_keys=True), json.dumps(self.index, sort_keys=True))

    def make_fresh_fixture(self, root):
        source = root / 'Shared/example.json'
        source.parent.mkdir(parents=True)
        source.write_text('{"skillId": 99}\n')
        generator = root / 'tools/design/context_index.py'
        generator.parent.mkdir(parents=True)
        generator.write_text('# fixture generator\n')
        index = {'schemaVersion': ci.VERSION,
                 'files': [[p, digest, ci.role(p)] for p, digest in ci.fingerprints(root).items()]}
        output = root / ci.OUTPUT
        output.parent.mkdir(parents=True)
        output.write_text(json.dumps(index))
        return source, generator

    def test_changed_added_deleted_and_generator_inputs_are_stale(self):
        for mutation in ('changed', 'added', 'deleted', 'generator'):
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                source, generator = self.make_fresh_fixture(root)
                ci.load_fresh(root)
                if mutation == 'changed':
                    source.write_text('{"skillId": 416}\n')
                elif mutation == 'added':
                    (source.parent / 'new.json').write_text('{}\n')
                elif mutation == 'deleted':
                    source.unlink()
                else:
                    generator.write_text('# changed generator\n')
                with self.assertRaisesRegex(ValueError, 'stale'):
                    ci.load_fresh(root)

    def test_query_refuses_stale_index_before_returning_context(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source, _ = self.make_fresh_fixture(root)
            source.write_text('{"skillId": 415}\n')
            stdout, stderr = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                result = ci.main(['--skill', '99'], root=root)
            self.assertEqual(result, 1)
            self.assertEqual(stdout.getvalue(), '')
            self.assertIn('stale', stderr.getvalue())

    def test_check_rejects_edited_generated_payload(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / ci.OUTPUT
            output.parent.mkdir(parents=True)
            altered = deepcopy(self.index)
            altered['skills']['99']['names'] = ['Accidentally edited generated name']
            output.write_text(ci.render(altered))
            with patch.object(ci, 'make_index', return_value=self.index):
                with contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(ci.main(['--check'], root=root), 1)


if __name__ == '__main__':
    unittest.main()
