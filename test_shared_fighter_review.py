import unittest

import shared_fighter_review as review
import shared_registry as shared


class FighterReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = review.compile_review(shared.ROOT)
        cls.classes = {r["classId"]: r for r in cls.report["talentReviews"]}

    def test_all_pending_issues_are_reviewed_not_chosen(self):
        self.assertEqual(self.report["counts"]["classesWithPendingTalents"], 1)
        self.assertEqual(self.report["counts"]["pendingTalentIssues"], 1)
        self.assertTrue(all(r["selectedReplacement"] is None for r in self.classes.values()))

    def test_excluded_and_specialized_ids_not_proposed(self):
        forbidden = {148, 226, 328, 329, 141, 142}
        for row in self.classes.values():
            for key in ("eligibleLegacyPassiveCandidates", "sourceOnlyCandidatesRequireEligibilityReview"):
                self.assertFalse(forbidden & {s["sourceId"] for s in row[key]})
        self.assertNotIn(90, self.classes)

    def test_270_approved_271_not_selected(self):
        approved = self.report["lastApprovedDecision"]
        self.assertEqual((approved["decision"], approved["classId"], approved["sourceId"]), (270, 108, 432))
        proposed = self.report["nextDecisionProposal"]
        self.assertEqual((proposed["classId"], proposed["sourceId"]), (109, 294))
        self.assertEqual(proposed["status"], "not approved")
        self.assertIsNone(proposed["replacement"])
        self.assertNotIn(108, self.classes)
        dagger = shared.read(shared.ROOT, "Shared/dagger-design.json")
        self.assertEqual(dagger["reviewedOverrides"]["darkElf"]["108"]["talents35Review"]["choices"], [330,225,432])
        specialty = dagger["shared"]["assassinationSpecialization"]
        self.assertEqual(specialty["naturalDaggerPAtkContributionMultiplier"], 1)
        self.assertEqual(specialty["naturalBlowSuccessContributionMultiplier"], 2)
        self.assertFalse(specialty["lethalProbabilityBonus"])
        self.assertIn(294, {x["sourceId"] for x in self.classes[109]["sourceOnlyCandidatesRequireEligibilityReview"]})

    def test_weapon_constraints(self):
        for cid, forbidden in ((109, 209),):
            self.assertNotIn(forbidden, {s["sourceId"] for s in self.classes[cid]["eligibleLegacyPassiveCandidates"]})
            self.assertIn(forbidden, {s["sourceId"] for s in self.classes[cid]["incompatibleWeaponCandidatesExcludedFromScreening"]})

    def test_rogue_binding_precedence_not_invented(self):
        rogue = shared.read(shared.ROOT, "Shared/rogue-design.json")
        self.assertNotIn("requiredPair", rogue["reviewedOverrides"]["darkElf"])
        self.assertIn("not approved", rogue["reviewedOverrides"]["darkElf"]["proposalOnlyPair"]["status"])
        self.assertEqual(rogue["toggleEffects"]["256"]["recurringMpPerLevel"], .2)
        self.assertEqual(len(self.report["rogueInputConflicts"]), 4)

    def test_defensive_variant_review_is_not_global_exclusion(self):
        rows = self.report["advancedDefensiveVariantReviews"]
        self.assertEqual(rows[0]["state"], "review_required")
        self.assertEqual(rows[0]["classExcluded"], 106)
        self.assertEqual(rows[2]["state"], "source_identity_unverified")

    def test_docket_current(self):
        self.assertEqual((shared.ROOT / review.OUTPUT).read_text(), shared.dump(self.report))


if __name__ == "__main__":
    unittest.main()
