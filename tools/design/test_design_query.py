import unittest
from pathlib import Path
import json

from build_wiki import build_data
from approval_clauses import load_clause_index, validate_clause_index
from design_query import class_query, compact_class_query

ROOT = Path(__file__).resolve().parents[2]


class DesignQueryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.design = build_data()
        cls.clauses = load_clause_index(ROOT)
        validate_clause_index(ROOT, cls.clauses)

    @classmethod
    def query(cls, class_id, selected_talent_ids=None):
        return class_query(ROOT, cls.design, class_id, validated_clauses=cls.clauses,
                           selected_talent_ids=selected_talent_ids)

    def test_query_returns_the_same_resolved_record_for_every_class(self):
        for cid, resolved in self.design['classes'].items():
            with self.subTest(class_id=cid):
                query = self.query(cid)
                self.assertEqual(query['resolved'], resolved)
                self.assertEqual(query['provenance']['identity']['jsonPointer'], f'/classes/{cid}')
                self.assertEqual(query['provenance']['sourceAcquisition']['path'],
                                 'Shared/source-acquisitions.json')
                self.assertIn('does not authorize', query['provenance']['sourceAcquisition']['meaning'])

    def test_dark_starter_projects_owner_approved_bindings(self):
        query = self.query('31')
        coverage = query['provenance']['fieldCoverage']
        self.assertEqual(coverage['status'], 'complete_for_query_fields')
        self.assertEqual(coverage['unmappedFieldPointers'], [])
        self.assertEqual([(slot['key'], slot['id']) for slot in query['resolved']['slots']],
                         [('Q', 3), ('Q', 16), ('Q', 56), ('W', 70)])
        for index in range(4):
            refs = query['provenance']['resolvedFieldClauseRefs'][f'/slots/{index}/id']
            self.assertEqual([ref['decision'] for ref in refs], [305])

    def test_decision_149_maps_natural_passives_only_in_its_human_lineage(self):
        human_ids = ('0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '88', '89', '90', '91', '92', '93')
        for class_id in human_ids:
            query = self.query(class_id)
            refs = query['provenance']['resolvedFieldClauseRefs']
            decisions = {ref['decision'] for pointer, group in refs.items()
                         if pointer.startswith('/natural/') for ref in group}
            self.assertIn(149, decisions, class_id)
        dark = self.query('31')['provenance']['resolvedFieldClauseRefs']
        self.assertNotIn(149, {ref['decision'] for pointer, group in dark.items()
                               if pointer.startswith('/natural/') for ref in group})

    def test_dark_starter_and_palus_natural_passives_have_scoped_authority(self):
        starter = self.query('31')
        natural_refs = starter['provenance']['resolvedFieldClauseRefs']
        mapped_ids = {starter['resolved']['natural'][int(pointer.split('/')[-1])]:
                      {ref['decision'] for ref in refs}
                      for pointer, refs in natural_refs.items() if pointer.startswith('/natural/')}
        for source_id in ('141', '142', '294'):
            self.assertIn(239, mapped_ids[source_id])
        palus = self.query('32')
        mapped_ids = {palus['resolved']['natural'][int(pointer.split('/')[-1])]:
                      {ref['decision'] for ref in refs}
                      for pointer, refs in palus['provenance']['resolvedFieldClauseRefs'].items()
                      if pointer.startswith('/natural/')}
        for source_id in ('147', '191', '232'):
            self.assertIn(241, mapped_ids[source_id])

    def test_explicit_talent_offer_clauses_map_only_scoped_offers(self):
        expectations = {
            '3': {26, 187}, '4': {193}, '32': {241}, '9': {273, 302},
            '88': {196}, '89': {196}, '93': {196}, '92': {196},
            '108': {270}, '109': {272},
        }
        for class_id, expected in expectations.items():
            query = self.query(class_id)
            decisions = {ref['decision']
                         for pointer, refs in query['provenance']['resolvedFieldClauseRefs'].items()
                         if pointer.startswith('/talents/') for ref in refs}
            self.assertTrue(expected.issubset(decisions), (class_id, expected, decisions))
        for class_id in ('5', '92'):
            query = self.query(class_id)
            decisions = {ref['decision']
                         for pointer, refs in query['provenance']['resolvedFieldClauseRefs'].items()
                         if pointer.startswith('/talents/') for ref in refs}
            self.assertNotIn(193 if class_id == '5' else 273, decisions)

    def test_namespaced_design_talents_match_explicit_authority(self):
        sentinel = self.query('109')
        field = next(pointer for pointer in sentinel['provenance']['resolvedFieldClauseRefs']
                     if pointer.startswith('/talents/') and
                     sentinel['resolved']['talents'][int(pointer.split('/')[-1])] == 'talent:fatal-counter-mastery')
        self.assertIn(272, {ref['decision'] for ref in sentinel['provenance']['resolvedFieldClauseRefs'][field]})
        for class_id in ('18', '19', '20', '21', '22', '23', '24', '99', '100', '101', '102'):
            query = self.query(class_id)
            for index, talent_id in enumerate(query['resolved']['talents']):
                if isinstance(talent_id, str) and talent_id.startswith('talent:'):
                    refs = query['provenance']['resolvedFieldClauseRefs'][f'/talents/{index}']
                    self.assertIn(318 if talent_id == 'talent:touch-of-life-mastery' else 323 if talent_id in ('talent:elven-blade-discipline','talent:silent-verse') else 296, {ref['decision'] for ref in refs}, (class_id, talent_id))

    def test_approved_natural_passive_rules_map_only_their_source_ids(self):
        query = self.query('106')
        refs = query['provenance']['resolvedFieldClauseRefs']
        decisions_by_id = {}
        for pointer, group in refs.items():
            if pointer.startswith('/natural/'):
                index = int(pointer.split('/')[-1])
                decisions_by_id[query['resolved']['natural'][index]] = {ref['decision'] for ref in group}
        self.assertIn(280, decisions_by_id['322'])

    def test_wisdom_and_health_are_natural_only_across_all_resolved_classes(self):
        forbidden = {'328', '329'}
        for cid, resolved in self.design['classes'].items():
            with self.subTest(class_id=cid):
                self.assertFalse(forbidden.intersection(resolved.get('talents', [])))
                exclusion = next(item for item in resolved['selectionConstraints'] if item['decision'] == 232)
                self.assertEqual(exclusion['sourceSkillIds'], [328, 329])
        for cid in ('88', '89', '90', '91', '92', '93'):
            self.assertEqual(len(self.design['classes'][cid]['talents']), 3)
        self.assertIn('328', self.design['classes']['88']['natural'])
        self.assertIn('329', self.design['classes']['88']['natural'])

    def test_global_wisdom_health_exclusion_has_resolved_clause_provenance(self):
        for class_id in ('10', '88', '93'):
            query = self.query(class_id)
            constraints = {item['decision']: item for item in query['resolved'].get('selectionConstraints', [])}
            self.assertEqual(constraints[232]['sourceSkillIds'], [328, 329])
            refs = [ref for pointer, group in query['provenance']['resolvedFieldClauseRefs'].items()
                    if pointer.startswith('/selectionConstraints/') for ref in group]
            self.assertIn(232, {ref['decision'] for ref in refs})
            self.assertNotIn(232, {clause['decision']
                                   for clause in query['provenance']['unprojectedApprovalClauses']})

    def test_power_break_is_excluded_from_every_active_kit_and_traced_as_owner_correction(self):
        for cid, resolved in self.design['classes'].items():
            self.assertFalse(any(slot.get('id') == 115 for slot in resolved.get('slots', [])), cid)
        query = self.query('35')
        constraints = [item for item in query['resolved']['selectionConstraints'] if item['decision'] == 278]
        self.assertEqual(len(constraints), 1)
        refs = [ref for pointer, group in query['provenance']['resolvedFieldClauseRefs'].items()
                if pointer.startswith('/selectionConstraints/') for ref in group]
        correction = next(ref for ref in refs if ref['decision'] == 278)
        self.assertEqual(correction['approvalKind'], 'owner_correction')

    def test_symbols_are_excluded_from_every_kit_and_traced_as_owner_direction(self):
        symbols = {454, 455, 456, 457, 458, 459, 460}
        for cid, resolved in self.design['classes'].items():
            self.assertFalse(symbols.intersection(slot.get('id') for slot in resolved.get('slots', [])), cid)
        query = self.query('92')
        refs = [ref for pointer, group in query['provenance']['resolvedFieldClauseRefs'].items()
                if pointer.startswith('/selectionConstraints/') for ref in group]
        symbol = next(ref for ref in refs if ref['decision'] == 298)
        self.assertEqual(symbol['approvalKind'], 'owner_directed')

    def test_range_rules_preserve_natural_range_and_trace_selected_snipe(self):
        for cid, resolved in self.design['classes'].items():
            rule = next(item for item in resolved['selectionConstraints'] if item['decision'] == 267)
            self.assertEqual(rule['sourceSkillIds'], [113, 313, 431])
        for class_id in ('9', '92'):
            query = self.query(class_id, ['313'])
            snipe = next(effect for effect in query['build']['effects'] if effect['sourceSkillIds'] == [313])
            self.assertEqual((snipe['additionalAttackRange'], snipe['additionalSkillCastRange']), (0, 0))
            self.assertTrue(snipe['preserveNaturalRange'])
            refs = [ref for pointer, group in query['provenance']['resolvedFieldClauseRefs'].items()
                    if pointer.startswith('/buildEffects/') for ref in group]
            self.assertTrue({267, 273}.issubset({ref['decision'] for ref in refs}))
        archery = self.query('92', ['431'])
        effect = next(item for item in archery['build']['effects'] if item['sourceSkillIds'] == [431])
        self.assertEqual(effect['additionalAttackRange'], 0)
        self.assertEqual(effect['naturalRangeContributionMultiplier'], 1)

    def test_elven_songs_follow_approved_shared_segment_sequence(self):
        elf = json.loads((ROOT / 'Shared/elven-fighter-design.json').read_text())
        dancer = json.loads((ROOT / 'Shared/dancer-singer-design.json').read_text())
        groups = elf['songGroups']
        sequence = dancer['approvedDarkElf']['sequence']
        self.assertEqual(groups['classIds'], [21, 100])
        self.assertIn(297, sequence['decisions'])
        self.assertNotIn('Song grouping and shared sequence applicability not approved', dancer['pending'])
        self.assertTrue(sequence['continuousSegmentedCast'])
        self.assertTrue(sequence['applyAndChargeAtSegmentCompletion'])
        self.assertTrue(sequence['cancelPreservesCompletedSegments'])
        self.assertTrue(sequence['surchargeCountsActiveSupportSongsAndDances'])
        self.assertTrue(sequence['innerRhythmPerSegment'])
        expected = {
            '21': {'1': [268, 269], '2': [265, 304], 'Hold 2': [264,266,305], '3': [267], '4': [270,306,308]},
            '100': {'1': [268,269,364], '2': [265,304], 'Hold 2': [264,266,305], '3': [267,349,363], '4': [270,306,308]},
        }
        for class_id, by_key in expected.items():
            query = self.query(class_id)
            slots = query['resolved'].get('slots', [])
            mapped = [slot for slot in slots if slot.get('sequenceName') == 'songs']
            self.assertEqual({slot['key']: slot['sequenceIds'] for slot in mapped}, by_key)
            for slot in mapped:
                index = slots.index(slot)
                for source_index, source_id in enumerate(slot['sequenceIds']):
                    refs = query['provenance']['resolvedFieldClauseRefs'][
                        f'/slots/{index}/sequenceIds/{source_index}']
                    self.assertIn(319, {ref['decision'] for ref in refs})

    def test_insufficient_mp_stops_shared_song_and_dance_sequences(self):
        policy = json.loads((ROOT / 'Shared/dancer-singer-design.json').read_text())['approvedDarkElf']['sequence']
        handling = policy['insufficientMPHandling']
        self.assertEqual(handling['decision'], 304)
        self.assertTrue(handling['stopBeforeFirstUnaffordableSegment'])
        self.assertTrue(handling['completedSegmentBuffsPersist'])
        self.assertTrue(handling['completedSegmentMpChargesPersist'])
        self.assertEqual(handling['unstartedSegmentMpCost'], 0)
        self.assertFalse(handling['unstartedSegmentEffectApplied'])
        self.assertFalse(handling['laterSegmentsAttempted'])
        self.assertNotIn('insufficient MP handling', policy['pending'])
        for class_id in ('21', '34', '100', '107'):
            query = self.query(class_id)
            resolved = query['resolved']
            groups = [slot for slot in resolved['slots']
                      if slot.get('sequenceName') in {'songs', 'dances'}]
            self.assertTrue(groups, class_id)
            for slot in groups:
                if slot['sequenceName'] == 'dances':
                    self.assertEqual(slot['decision'], 213)
                    self.assertIn(304, slot['sequenceDecisions'])
                index = resolved['slots'].index(slot)
                for source_index, _source_id in enumerate(slot['sequenceIds']):
                    refs = query['provenance']['resolvedFieldClauseRefs'][
                        f'/slots/{index}/sequenceIds/{source_index}']
                    self.assertIn(304, {ref['decision'] for ref in refs}, class_id)

    def test_armor_eligibility_is_resolved_and_traced_for_all_classes(self):
        rule = json.loads((ROOT / 'Shared/global-design-rules.json').read_text())['rules']['armorEligibility']
        exceptions = set(rule['dualArmorExceptionClassIds'])
        self.assertEqual(exceptions, {2, 88})
        for class_id, resolved in self.design['classes'].items():
            armor = set(resolved.get('armor', []))
            if int(class_id) in exceptions:
                self.assertEqual(armor, {'Light', 'Heavy'})
            else:
                self.assertLessEqual(len(armor), 1)
            query = self.query(class_id)
            armor_refs = [ref for pointer, refs in query['provenance']['resolvedFieldClauseRefs'].items()
                          if pointer.startswith('/armor/') for ref in refs]
            if armor:
                self.assertIn(294, {ref['decision'] for ref in armor_refs}, class_id)
            else:
                self.assertEqual(armor_refs, [], class_id)

    def test_elven_progression_authority_maps_only_its_reviewed_class_lineage(self):
        for class_id in ('18', '19', '20', '21', '22', '23', '24', '99', '100', '101', '102'):
            query = self.query(class_id)
            refs = [ref for values in query['provenance']['resolvedFieldClauseRefs'].values()
                    for ref in values]
            self.assertIn(296, {ref['decision'] for ref in refs}, class_id)
        for class_id in ('31', '32', '34', '35', '36', '37', '107'):
            query = self.query(class_id)
            refs = [ref for values in query['provenance']['resolvedFieldClauseRefs'].values()
                    for ref in values]
            self.assertNotIn(296, {ref['decision'] for ref in refs}, class_id)

    def test_global_talent_uniqueness_is_enforced_and_projected(self):
        rules = json.loads((ROOT / 'Shared/global-design-rules.json').read_text())['rules']['talentUniqueness']
        families = rules['selectedEffectFamilies']
        for cid, resolved in self.design['classes'].items():
            ancestry_offers = {source_id for ancestor in resolved['ancestry']
                               for source_id in self.design['classes'][str(ancestor)].get('talents', [])}
            for family, members in families.items():
                self.assertLessEqual(len(ancestry_offers.intersection(map(str, members))), 1,
                                     f'{cid} repeats talent family {family}')
            constraint = next(item for item in resolved['selectionConstraints'] if item['decision'] == 234)
            self.assertEqual(constraint['effectFamilies'], families)
        query = self.query('36')
        refs = [ref for pointer, group in query['provenance']['resolvedFieldClauseRefs'].items()
                if pointer.startswith('/selectionConstraints/') for ref in group]
        self.assertIn(234, {ref['decision'] for ref in refs})

    def test_reviewed_input_locator_is_present_only_for_reviewed_classes(self):
        self.assertIsNotNone(self.query('92')['provenance']['reviewedClassInput'])
        self.assertIsNone(self.query('10')['provenance']['reviewedClassInput'])

    def test_aura_fields_link_only_scope_matching_clause_records(self):
        human = self.query('18')['provenance']['resolvedFieldClauseRefs']
        human_auras = [refs for pointer, refs in human.items() if pointer.startswith('/natural/')
                       and any(item['decision'] == 202 for item in refs)]
        self.assertEqual(len(human_auras), 1)
        self.assertEqual({item['decision'] for item in human_auras[0]}, {202, 296})

        dark = self.query('31')['provenance']['resolvedFieldClauseRefs']
        dark_auras = [refs for pointer, refs in dark.items() if pointer.startswith('/natural/')
                      and any(item['decision'] == 202 for item in refs)]
        self.assertEqual(len(dark_auras), 1)
        self.assertEqual([item['decision'] for item in dark_auras[0]], [202, 292])

    def test_clause_refs_require_an_explicit_output_projection(self):
        refs = self.query('18')['provenance']['resolvedFieldClauseRefs']
        all_decisions = {item['decision'] for group in refs.values() for item in group}
        self.assertNotIn(303, all_decisions)
        aura_refs = next(group for pointer, group in refs.items()
                         if pointer.startswith('/natural/') and any(item['decision'] == 202 for item in group))
        aura_authority = next(ref for ref in aura_refs if ref['decision'] == 202)
        self.assertEqual(aura_authority['resolvedOutputs'],
                         [{'pointerPattern': '/natural/*', 'sourceSkillIds': [77]}])

    def test_decision_303_maps_rapid_shot_as_natural_only_in_eligible_classes(self):
        eligible_ids = ('7', '8', '9', '35', '36', '37', '92', '93', '108', '109')
        for class_id in eligible_ids:
            query = self.query(class_id)
            refs = query['provenance']['resolvedFieldClauseRefs']
            natural_pointer = next(pointer for pointer, skill_id in
                                   ((f'/natural/{index}', value) for index, value in
                                   enumerate(query['resolved']['natural'])) if int(skill_id) == 99)
            decision_refs = refs[natural_pointer]
            rapid_shot = next(ref for ref in decision_refs if ref['decision'] == 303)
            self.assertEqual(rapid_shot['resolvedOutputs'],
                             [{'pointerPattern': '/natural/*', 'sourceSkillIds': [99]}])

        for class_id in ('0', '31', '18', '32'):
            refs = self.query(class_id)['provenance']['resolvedFieldClauseRefs']
            self.assertNotIn(303, {ref['decision'] for pointer, group in refs.items()
                                   if pointer.startswith('/natural/') for ref in group})

    def test_reflect_damage_clause_maps_only_the_selected_active_slot(self):
        for class_id in ('6', '91'):
            query = self.query(class_id)
            mapped = [(pointer, refs) for pointer, refs in query['provenance']['resolvedFieldClauseRefs'].items()
                      if pointer.startswith('/slots/') and any(ref['decision'] == 190 for ref in refs)]
            self.assertEqual(len(mapped), 1)
            pointer, refs = mapped[0]
            slot_index = int(pointer.split('/')[2])
            slot = query['resolved']['slots'][slot_index]
            self.assertEqual((slot['key'], slot['id']), ('1', 86))
            self.assertEqual([ref['decision'] for ref in refs], [190])

    def test_focus_chance_retains_active_buff_and_uses_decision_275_slot(self):
        for class_id in ('8', '93'):
            query = self.query(class_id)
            mapped = [(pointer, refs) for pointer, refs in query['provenance']['resolvedFieldClauseRefs'].items()
                      if pointer.startswith('/slots/') and any(ref['decision'] == 191 for ref in refs)]
            self.assertEqual(len(mapped), 1)
            pointer, refs = mapped[0]
            slot = query['resolved']['slots'][int(pointer.split('/')[2])]
            self.assertEqual((slot['key'], slot['id']), ('3', 356))
            self.assertEqual([ref['decision'] for ref in refs], [191, 275] if class_id == '8' else [332, 191, 275])

    def test_deflect_arrow_authority_maps_to_human_knight_active_slot(self):
        for class_id in ('4', '5', '6', '90', '91'):
            query = self.query(class_id)
            mapped = [(pointer, refs) for pointer, refs in query['provenance']['resolvedFieldClauseRefs'].items()
                      if pointer.startswith('/slots/') and any(ref['decision'] == 193 for ref in refs)]
            self.assertEqual(len(mapped), 1)
            pointer, refs = mapped[0]
            slot = query['resolved']['slots'][int(pointer.split('/')[2])]
            self.assertEqual((slot['key'], slot['id']), ('3', 112))
            self.assertEqual([ref['decision'] for ref in refs], [193])
        for class_id in ('19', '32', '99'):
            query = self.query(class_id)
            self.assertNotIn(193, {ref['decision'] for refs in query['provenance']['resolvedFieldClauseRefs'].values() for ref in refs})

    def test_new_active_slot_clauses_follow_their_exact_class_scope(self):
        expected = {
            '1': {24, 34}, '2': {24},
            '4': {293}, '5': {293}, '6': set(),
            '9': {298}, '92': {298}, '37': set(),
            '7': {277}, '35': {277}, '22': set(),
            '32': {240}, '33': {242, 244, 245, 246},
            '106': {242, 244, 245, 246, 252},
            '34': {226, 227}, '107': {218, 226, 227},
            '3': {34, 182, 187}, '88': {14}, '89': {15, 34, 182, 187},
        }
        for class_id, decisions in expected.items():
            with self.subTest(class_id=class_id):
                query = self.query(class_id)
                actual = {ref['decision']
                          for pointer, refs in query['provenance']['resolvedFieldClauseRefs'].items()
                          if pointer.startswith('/slots/') for ref in refs
                          if ref['decision'] in {14, 15, 24, 26, 34, 182, 187, 218, 226, 227, 240, 242, 244, 245, 246, 252, 277, 293, 298}}
                self.assertEqual(actual, decisions)

    def test_shillien_life_leech_decision_covers_both_segments_of_its_d_binding(self):
        for class_id in ('33', '106'):
            query = self.query(class_id)
            refs = query['provenance']['resolvedFieldClauseRefs']
            for index, slot in enumerate(query['resolved']['slots']):
                if slot.get('id') in (105, 289):
                    self.assertIn(242, {ref['decision'] for ref in refs[f'/slots/{index}/id']})

    def test_global_tap_hold_policy_is_materialized_and_traced_for_each_pair(self):
        pair_count = 0
        for class_id in self.design['classes']:
            query = self.query(class_id)
            slots = query['resolved'].get('slots', [])
            expected_keys = []
            for slot in slots:
                key = slot['key']
                if not key.startswith('Hold ') and any(other['key'] == 'Hold ' + key for other in slots):
                    if key not in expected_keys:
                        expected_keys.append(key)
            interactions = query['resolved'].get('slotInteractions', [])
            self.assertEqual([item['key'] for item in interactions], expected_keys, class_id)
            for index, item in enumerate(interactions):
                pair_count += 1
                self.assertEqual(item['cooldownPolicy'], 'independent')
                self.assertIn(254, {ref['decision'] for ref in
                                    query['provenance']['resolvedFieldClauseRefs'][
                                        f'/slotInteractions/{index}/cooldownPolicy']})
        self.assertEqual(pair_count, 67)

    def test_approved_accuracy_pair_and_tier_migrations_project_exact_offers(self):
        expected = {
            '1': {256: {279, 287}, 312: {279, 287}, 211: {287}},
            '2': {451: {288}, 290: {288}, 287: {288}},
            '7': {256: {279, 285}, 312: {279, 285}, 169: {285}},
            '8': {171: {289}, 356: {289}, 137: {289}},
            '9': {313: {290}, 137: {290}, 131: {290}},
            '22': {256: {279}, 312: {279}},
            '35': {256: {279, 286}, 312: {279, 286}, 169: {286}},
        }
        for class_id, offers in expected.items():
            query = self.query(class_id)
            refs = query['provenance']['resolvedFieldClauseRefs']
            for index, talent_id in enumerate(query['resolved']['talents']):
                if talent_id in offers:
                    self.assertTrue(offers[talent_id].issubset(
                        {ref['decision'] for ref in refs[f'/talents/{index}']}),
                        (class_id, talent_id, refs.get(f'/talents/{index}')))

    def test_hawk_eye_is_only_projected_as_decision_302_selected_passive(self):
        query = self.query('9')
        refs = query['provenance']['resolvedFieldClauseRefs']['/selectedPassiveTalents/0']
        self.assertEqual([ref['decision'] for ref in refs], [302])
        self.assertFalse(any(ref.get('decision') in (192, 275)
                             for values in query['provenance']['resolvedFieldClauseRefs'].values()
                             for ref in values))

    def test_judgment_composite_is_build_conditioned_and_authority_traced(self):
        for class_id in ('6', '91'):
            query = self.query(class_id)
            self.assertEqual(query['build']['selectionStatus'], 'not_supplied')
            self.assertEqual(query['build']['effects'], [])
            selected = self.query(class_id, ['401'])
            effect = next(effect for effect in selected['build']['effects'] if effect['decision'] == 194)
            self.assertEqual(effect['sourceSkillIds'], [401, 92])
            self.assertEqual(effect['effect']['durationSeconds'], 30)
            refs = [ref for pointer, group in selected['provenance']['resolvedFieldClauseRefs'].items()
                    if pointer.startswith('/buildEffects/') for ref in group]
            self.assertIn(194, {ref['decision'] for ref in refs})
        with self.assertRaisesRegex(ValueError, 'not offered'):
            self.query('4', ['401'])

    def test_esprit_selection_resolves_shared_effect_and_authority(self):
        expected = {'8': 195, '92': 195, '93': 195, '36': 291, '37': 291}
        for class_id, decisions in expected.items():
            with self.subTest(class_id=class_id):
                query = self.query(class_id, ['171'])
                offer = next(offer for offer in query['resolved']['talentOffers']
                             if offer['sourceSkillId'] == 171)
                self.assertEqual(offer['decision'], decisions)
                if class_id == '93':
                    self.assertEqual(offer['tier'], 25)
                    self.assertEqual(offer['inheritedFromClassId'], 8)
                    self.assertEqual(query['provenance']['resolvedFieldClauseRefs'][
                        '/talentOffers/0/sourceSkillId'][0]['decision'], 195)
                effect = next(effect for effect in query['build']['effects'] if effect['sourceSkillIds'] == [171])
                self.assertEqual(effect['decision'], decisions)
                self.assertEqual(effect['specialization']['naturalContributionMultiplier'], 2)
                refs = [ref for pointer, group in query['provenance']['resolvedFieldClauseRefs'].items()
                        if pointer.startswith('/buildEffects/') for ref in group]
                self.assertIn(decisions, {ref['decision'] for ref in refs})

    def test_talent_selection_allows_at_most_one_choice_per_ancestry_tier(self):
        with self.assertRaisesRegex(ValueError, 'one talent.*per selection tier'):
            self.query('92', ['330', '431'])
        with self.assertRaisesRegex(ValueError, 'duplicates'):
            self.query('92', ['330', '330'])
        with self.assertRaisesRegex(ValueError, 'not offered'):
            self.query('92', ['999999'])

    def test_query_can_include_compact_progression_timeline(self):
        query = class_query(ROOT, self.design, '92', validated_clauses=self.clauses,
                            include_timeline=True)
        timeline = query['progressionTimeline']
        self.assertEqual(timeline['classId'], 92)
        self.assertEqual([stage['classId'] for stage in timeline['stages']], [0, 7, 9, 92])
        self.assertTrue(all('slotsAdded' in stage and 'naturalAdded' in stage
                            for stage in timeline['stages']))
        self.assertTrue(all('choices' in group for stage in timeline['stages']
                            for group in stage['talentOffers']))
        for stage in timeline['stages']:
            for acquisition in stage['sourceAcquisitions']:
                self.assertTrue(acquisition['sourceRowRefs'])
                self.assertEqual(len(acquisition['ranks']), len(acquisition['sourceRowRefs']))
                for rank, ref in zip(acquisition['ranks'], acquisition['sourceRowRefs']):
                    _, owner, index = ref.rsplit('/', 2)
                    self.assertEqual(owner, str(stage['classId']))
                    row = self.design['classes'][owner]['sourceRows'][int(index)]
                    self.assertEqual(row[:3], [int(acquisition['skillId']), rank, acquisition['sourceLevel']])
        self.assertNotIn('mobaUnlockLevel', str(timeline))

    def test_compact_query_preserves_usable_fields_and_references(self):
        full = class_query(ROOT, self.design, 106, validated_clauses=self.clauses,
                           include_timeline=True)
        compact = compact_class_query(full)
        self.assertEqual(compact['resolved']['slots'], full['resolved']['slots'])
        self.assertIn('sourceRows', full['resolved'])
        self.assertNotIn('sourceRows', compact['resolved'])
        for path, refs in full['provenance']['resolvedFieldClauseRefs'].items():
            self.assertEqual(compact['provenance']['resolvedFieldClauseRefs'][path],
                             [ref['id'] for ref in refs])
        stages = compact['progressionTimeline']['stages']
        self.assertEqual(stages[-1]['sourceAcquisitionRef'], 'Shared/source-acquisitions.json#/classes/106')
        self.assertLess(len(json.dumps(compact)), len(json.dumps(full)))

    def test_unknown_class_is_not_guessed(self):
        with self.assertRaisesRegex(KeyError, 'Unknown class ID: 99999'):
            self.query('99999')
