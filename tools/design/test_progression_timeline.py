import unittest

from progression_timeline import progression_timeline


class ProgressionTimelineTests(unittest.TestCase):
    def test_groups_stage_acquisition_rows_and_shows_observed_changes(self):
        design = {'classes': {
            '1': {'id': 1, 'name': 'Base', 'reviewed': True, 'ancestry': ['1'],
                  'level': 1, 'tier': 5, 'slots': [{'key': 'Q', 'id': 10}],
                  'natural': ['20'], 'talents': [], 'talentOffers': [],
                  'sourceRows': [[10, 1, 5, 0], [10, 2, 10, 0], [20, 1, 12, 0]]},
            '2': {'id': 2, 'name': 'Advanced', 'reviewed': True, 'ancestry': ['1', '2'],
                  'level': 20, 'tier': 25, 'slots': [{'key': 'Q', 'id': 11}],
                  'natural': ['20', '21'], 'talents': ['30', '31'],
                  'talentOffers': [{'sourceSkillId': 32, 'tier': 25, 'decision': 195}],
                  'evolutions': [{'fromSkillId': 10, 'toSkillId': 11, 'decision': 42}],
                  'sourceRows': [[11, 1, 40, 0], [21, 1, 43, 0]]},
        }}
        timeline = progression_timeline(design, 2)
        self.assertEqual([stage['classId'] for stage in timeline['stages']], [1, 2])
        self.assertIsNone(timeline['stages'][0]['selectionTier'])
        self.assertEqual(timeline['stages'][1]['slotsRemoved'], [{'key': 'Q', 'id': 10}])
        self.assertEqual(timeline['stages'][1]['naturalAdded'], ['21'])
        self.assertEqual(timeline['stages'][1]['evolutions'][0]['fromSkillId'], 10)
        self.assertEqual(timeline['stages'][1]['talentOffers'], [
            {'tier': 25, 'choices': ['30', '31', '32']}])
        self.assertEqual(timeline['stages'][1]['sourceAcquisitions'][0]['sourceLevel'], 40)

    def test_gate_changes_and_continuing_ranks_survive_an_unreviewed_stage(self):
        design = {'classes': {
            '1': {'id': 1, 'name': 'A', 'reviewed': True, 'slots': [{'key': 'E', 'id': 1}],
                  'natural': ['20']},
            '2': {'id': 2, 'reviewed': False},
            '3': {'id': 3, 'name': 'C', 'reviewed': True, 'ancestry': ['1', '2', '3'],
                  'slots': [{'key': 'E', 'id': 1, 'minCharges': 3}], 'natural': ['20'],
                  'talentOffers': [{'sourceSkillId': 7, 'tier': 15, 'inheritedFromClassId': 1}],
                  'sourceRows': [[20, 2, 21, 0], [20, 3, 21, 1]]}}}
        stage = progression_timeline(design, 3)['stages'][-1]
        self.assertEqual(stage['slotsRemoved'], design['classes']['1']['slots'])
        self.assertEqual(stage['slotsAdded'], design['classes']['3']['slots'])
        self.assertEqual(stage['naturalAdded'], [])
        self.assertEqual(stage['talentOffers'], [])
        self.assertEqual(stage['sourceAcquisitions'], [{
            'skillId': '20', 'sourceLevel': 21, 'ranks': [2, 3], 'sourceRowRefs': [
                'Shared/source-acquisitions.json#/classes/3/0',
                'Shared/source-acquisitions.json#/classes/3/1'] }])

    def test_unknown_or_unreviewed_classes_are_not_presented_as_reviewed_progression(self):
        with self.assertRaisesRegex(KeyError, 'Unknown class ID'):
            progression_timeline({'classes': {}}, 10)
        with self.assertRaisesRegex(ValueError, 'no reviewed progression'):
            progression_timeline({'classes': {'10': {'id': 10, 'reviewed': False}}}, 10)


if __name__ == '__main__':
    unittest.main()
