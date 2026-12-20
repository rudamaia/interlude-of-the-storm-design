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

    def test_273_approved_274_not_selected(self):
        approved = self.report["lastApprovedDecision"]
        self.assertEqual((approved["decision"], approved["classIds"], approved["sourceId"]), (273, [9, 92], 313))
        self.assertEqual(approved["option"], "A")
        self.assertEqual(approved["approvedAttackRangeBonus"], 0)
        proposed = self.report["nextDecisionProposal"]
        self.assertEqual((proposed["proposedDecision"], proposed["sourceId"], proposed["classIds"]), (274, 368, [90, 91]))
        self.assertEqual(proposed["reviewKind"], "advanced_defense_review")
        self.assertEqual(proposed["status"], "not approved")
        self.assertIsNone(proposed["replacement"])
        self.assertIn(230, proposed["priorDecisions"])
        self.assertIn(252, proposed["priorDecisions"])
        self.assertEqual(proposed["legacyBindings"], {"90": "D", "91": "R"})
        self.assertTrue(proposed["shillienTemplarExclusionUnchanged"])
        self.assertEqual(proposed["revision"], 2)
        ultimate = proposed["futureUltimateReview"]
        self.assertEqual(ultimate["status"], "proposed")
        self.assertTrue(ultimate["preservePriorExclusions"])
        self.assertTrue(ultimate["noNewGrantsOrTuning"])
        self.assertEqual({x["sourceId"] for x in ultimate["include"]}, {368, 442})
        self.assertEqual(self.report["rejectedTalentProposals"][0]["sourceId"], 294)
        dagger = shared.read(shared.ROOT, "Shared/dagger-design.json")
        self.assertEqual(dagger["reviewedOverrides"]["darkElf"]["108"]["talents35Review"]["choices"], [330,225,432])
        specialty = dagger["shared"]["assassinationSpecialization"]
        self.assertEqual(specialty["naturalDaggerPAtkContributionMultiplier"], 1)
        self.assertEqual(specialty["naturalBlowSuccessContributionMultiplier"], 2)
        self.assertFalse(specialty["lethalProbabilityBonus"])

    def test_snipe_approved_removes_range_only(self):
        archer = shared.read(shared.ROOT, "Shared/archer-design.json")
        snipe = archer["shared"]["snipeRangeReview"]
        self.assertEqual(snipe["priorApprovedRangeBonus"], 300)
        self.assertEqual(snipe["priorApprovedDurationSeconds"], 15)
        self.assertEqual(snipe["priorApprovedCooldownSeconds"], 60)
        self.assertEqual(snipe["priorApprovedCastSeconds"], 2)
        self.assertTrue(snipe["immobility"])
        self.assertEqual(snipe["state"], "approved")
        self.assertEqual(snipe["approvedDecision"], 273)
        self.assertEqual(snipe["approvedAttackRangeBonus"], 0)
        self.assertEqual(snipe["approvedSkillCastRangeBonus"], 0)
        self.assertEqual((snipe["approvedDurationSeconds"], snipe["approvedCooldownSeconds"], snipe["approvedCastSeconds"]), (15, 60, 2))
        self.assertTrue(snipe["retainTalentGate"])
        self.assertTrue(snipe["retainsNaturalArcherRange"])
        self.assertTrue(snipe["preservePriorOffensiveEffects"])
        self.assertTrue(snipe["independentRapidShotCooldown"])
        self.assertFalse(snipe["voluntaryCancel"])
        self.assertEqual(self.report["resolvedRangeReviews"], [snipe])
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
