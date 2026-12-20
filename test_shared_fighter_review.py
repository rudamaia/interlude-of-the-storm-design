import unittest

import shared_fighter_review as review
import shared_registry as shared


class FighterReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = review.compile_review(shared.ROOT)
        cls.classes = {r["classId"]: r for r in cls.report["talentReviews"]}

    def test_all_pending_issues_are_reviewed_not_chosen(self):
        self.assertEqual(self.report["counts"]["classesWithPendingTalents"], 0)
        self.assertEqual(self.report["counts"]["pendingTalentIssues"], 0)
        self.assertTrue(all(r["selectedReplacement"] is None for r in self.classes.values()))

    def test_excluded_and_specialized_ids_not_proposed(self):
        forbidden = {148, 226, 328, 329, 141, 142}
        for row in self.classes.values():
            for key in ("eligibleLegacyPassiveCandidates", "sourceOnlyCandidatesRequireEligibilityReview"):
                self.assertFalse(forbidden & {s["sourceId"] for s in row[key]})
        self.assertNotIn(90, self.classes)

    def test_272_approved_273_not_selected(self):
        approved = self.report["lastApprovedDecision"]
        self.assertEqual((approved["decision"], approved["classId"], approved["sourceId"]), (272, 109, 314))
        self.assertEqual(approved["option"], "A")
        self.assertEqual(approved["missingHpDamageBonusMultiplier"], 1.5)
        self.assertEqual(approved["revision"], 2)
        proposed = self.report["nextDecisionProposal"]
        self.assertEqual((proposed["proposedDecision"], proposed["sourceId"], proposed["classIds"]), (273, 313, [9, 92]))
        self.assertEqual(proposed["reviewKind"], "active_range_review")
        self.assertEqual(proposed["status"], "not approved")
        self.assertIsNone(proposed["replacement"])
        self.assertIn(267, proposed["priorDecisions"])
        self.assertEqual(self.report["rejectedTalentProposals"][0]["sourceId"], 294)
        dagger = shared.read(shared.ROOT, "Shared/dagger-design.json")
        self.assertEqual(dagger["reviewedOverrides"]["darkElf"]["108"]["talents35Review"]["choices"], [330,225,432])
        specialty = dagger["shared"]["assassinationSpecialization"]
        self.assertEqual(specialty["naturalDaggerPAtkContributionMultiplier"], 1)
        self.assertEqual(specialty["naturalBlowSuccessContributionMultiplier"], 2)
        self.assertFalse(specialty["lethalProbabilityBonus"])

    def test_snipe_review_preserves_prior_approval_until_selection(self):
        archer = shared.read(shared.ROOT, "Shared/archer-design.json")
        snipe = archer["shared"]["snipeRangeReview"]
        self.assertEqual(snipe["priorApprovedRangeBonus"], 300)
        self.assertEqual(snipe["priorApprovedDurationSeconds"], 15)
        self.assertEqual(snipe["priorApprovedCooldownSeconds"], 60)
        self.assertEqual(snipe["priorApprovedCastSeconds"], 2)
        self.assertTrue(snipe["immobility"])
        self.assertTrue(snipe["noAutomaticChange"])
        self.assertEqual(snipe["state"], "review_required")
        self.assertEqual(snipe["binding"], "Hold D")
        rules = shared.read(shared.ROOT, "Shared/fighter-reconciliation-rules.json")
        self.assertTrue(any(x["skillId"] == 294 and x["role"] == "natural passive"
                            for x in rules["starter"]["naturalDarkFighter"]))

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
