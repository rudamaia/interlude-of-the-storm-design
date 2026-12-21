import unittest

from talent_family_audit import audit


class TalentFamilyAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_registered_critical_damage_family_matches_decision_234(self):
        self.assertEqual(self.result['registeredEffectFamilies']['physicalBasicCriticalDamage'], [193, 312])
        pair = next(row for row in self.result['specializations'] if row['sourceId'] == 193)
        self.assertEqual(pair['approvedClassIds'], [])
        self.assertEqual(pair['historicalOffers'], [{'classId': 36, 'tier': 25}, {'classId': 37, 'tier': 25}])

    def test_equal_attack_stat_candidates_are_not_inferred_as_one_family(self):
        pairs = self.result['sameStatCandidatePairs']
        self.assertEqual(len(pairs), 3)
        self.assertTrue(all(row['interpretation'] == 'same_stat_candidate_only; family_not_inferred'
                            for row in pairs))
        self.assertTrue(all(row['overlappingPlayableClassIds'] == [] for row in pairs))


if __name__ == '__main__':
    unittest.main()
