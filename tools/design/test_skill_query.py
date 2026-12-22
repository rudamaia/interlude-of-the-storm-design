import unittest
from pathlib import Path

from skill_query import skill_query

ROOT = Path(__file__).resolve().parents[2]


def design_for(class_id, *, natural=(), talents=(), slots=(), evolutions=(), offers=(), ancestry=None,
               reviewed=True, policy=None):
    ancestry = [class_id] if ancestry is None else ancestry
    cls = {
        'id': class_id, 'name': f'Class {class_id}', 'ancestry': ancestry,
        'reviewed': reviewed, 'natural': list(map(str, natural)), 'talents': list(map(str, talents)),
        'talentOffers': list(offers), 'selectedPassiveTalents': [], 'slots': list(slots),
        'evolutions': list(evolutions), 'weapons': ['Dagger'], 'armor': ['Light'], 'shield': 'none',
    }
    return {'classes': {str(class_id): cls}, 'policy': policy or {'fallbacks': {}}}


def projection(class_id, available=(), refs=None):
    return {'classId': class_id, 'build': {'availableTalentIds': list(map(str, available))},
            'provenance': {'resolvedFieldClauseRefs': refs or {}}}


class SkillQueryTests(unittest.TestCase):
    def test_source_rank_and_ancestry_acquisition_are_separate_from_actions(self):
        for class_id in (7, 22, 35):
            with self.subTest(class_id=class_id):
                design = design_for(class_id, slots=[{'key': 'Hold Q', 'id': 96, 'weapons': ['Dagger']}]
                                    if class_id in (7, 22) else [])
                result = skill_query(ROOT, 96, class_id, 1, design=design,
                                     projection=projection(class_id))
                self.assertEqual(result['source']['status'], 'found')
                self.assertEqual(result['source']['requestedRank']['rank'], 1)
                self.assertEqual(result['sourceAcquisitions']['rows'][0]['rank'], 1)
                self.assertEqual(result['resolvedClass']['status'], 'reviewed')
                self.assertEqual(bool(result['resolvedClass']['actions']), class_id in (7, 22))
                delta = result['resolvedClass']['sourceDelta']
                self.assertTrue(delta['sourceAcquiredInAncestry'])
                self.assertEqual(delta['resolvedAction'], class_id in (7, 22))
                self.assertEqual(delta['sourceAcquisitionWithoutResolvedPresence'], class_id == 35)
                self.assertIn('locator', result['source'])
                rank = result['source']['requestedRank']
                self.assertEqual(rank['sourceSets']['mpConsume'], rank['values']['#mpConsume'])
                self.assertEqual(rank['sourceSets']['reuseDelay'], '13000')
                self.assertFalse(any(key.lower().startswith('#ench') for key in rank['values']))

    def test_unmapped_action_identity_does_not_publish_a_binding(self):
        view = projection(31)
        view['provenance']['fieldCoverage'] = {'unmappedFieldPointers': ['/slots/0/id']}
        result = skill_query(ROOT, 3, 31, design=design_for(31, slots=[{'id': 3, 'key': 'Q'}]),
                             projection=view)
        action, = result['resolvedClass']['actions']
        self.assertEqual(action['bindingStatus'], 'unresolved')
        self.assertNotIn('key', action)

    def test_rapid_shot_reports_policy_magnitude_and_actual_natural_presence(self):
        policy = {'fallbacks': {'99': {'operation': 'natural_passive', 'gate': 'natural',
                                       'magnitude': {'unit': 'percent', 'ranks': [8, 12], 'legacy': [8, 12]},
                                       'decision': 303, 'designScope': 'approved_reviewed'}}}
        result = skill_query(ROOT, 99, 7, 2,
                             design=design_for(7, natural=[99], policy=policy), projection=projection(7))
        self.assertEqual(result['policy']['magnitude']['ranks'], [8, 12])
        self.assertTrue(result['resolvedClass']['presence']['natural'])
        self.assertEqual(result['source']['requestedRank']['values']['#rate'], '1.12')

    def test_compound_effect_is_labeled_conditional_and_unreviewed_is_explicit(self):
        compound = {'decision': 194, 'sourceSkillId': 401, 'hostSkillId': 92,
                    'requiresSelectedTalent': True, 'effect': {'noAdditionalDirectDamage': True}}
        design = design_for(6, talents=[401], evolutions=[compound])
        result = skill_query(ROOT, 401, 6, design=design, projection=projection(6))
        self.assertTrue(result['resolvedClass']['presence']['talent'])
        self.assertTrue(result['resolvedClass']['presence']['talentOffer'])
        self.assertEqual(result['resolvedClass']['compoundEffects'], [compound])
        design = design_for(901, natural=[401], reviewed=False)
        unresolved = skill_query(ROOT, 401, 901, design=design, projection=projection(901))
        self.assertEqual(unresolved['resolvedClass']['status'], 'unreviewed')
        self.assertIn('not a playable grant', unresolved['resolvedClass']['limits'])

    def test_acquisition_ancestry_keeps_inherited_source_rows(self):
        design = design_for(7, ancestry=[0, 7])
        result = skill_query(ROOT, 96, 7, design=design, projection=projection(7))
        self.assertEqual(result['sourceAcquisitions']['ancestry'], [0, 7])
        self.assertTrue(all(row['acquiringClassId'] in (0, 7)
                            for row in result['sourceAcquisitions']['rows']))

    def test_source_only_class_reports_acquisition_delta_without_grant_inference(self):
        result = skill_query(ROOT, 96, 35, design=design_for(35, ancestry=[0, 35]),
                             projection=projection(35))
        delta = result['resolvedClass']['sourceDelta']
        self.assertTrue(delta['sourceAcquiredInAncestry'])
        self.assertTrue(delta['sourceAcquisitionWithoutResolvedPresence'])
        self.assertIn('does not authorize a grant', delta['meaning'])


if __name__ == '__main__':
    unittest.main()
