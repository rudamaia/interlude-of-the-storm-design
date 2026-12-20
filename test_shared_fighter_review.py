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

    def test_278_approved_279_not_selected(self):
        approved = self.report["lastApprovedDecision"]
        self.assertEqual((approved["decision"], approved["classIds"], approved["skillIds"]), (278, [7,35], [99]))
        self.assertEqual(approved["option"], "A")
        self.assertEqual(approved["canonicalRef"], "rogue-design.json#approvedRapidShot")
        proposed = self.report["nextDecisionProposal"]
        self.assertEqual((proposed["proposedDecision"], proposed["skillIds"], proposed["classIds"]), (279, [256,312], [7,8,9,93,92,35,36,37,108,109]))
        self.assertEqual(proposed["reviewKind"], "rogue_talent_tier_review")
        self.assertEqual(proposed["status"], "not approved")
        self.assertIsNone(proposed["replacement"])
        self.assertTrue(proposed["preserveWarriorTalent"])
        self.assertTrue(proposed["preserveEffectsAndCosts"])
        self.assertEqual(proposed["revision"], 2)
        self.assertEqual(proposed["preserveBindings"], {"256":1,"312":2})
        self.assertEqual(proposed["tierOptions"]["A"], {"accuracyTier":15,"viciousStanceTier":25,"mutuallyExclusive":False,"displacedOfferCount":4})
        self.assertEqual(proposed["tierOptions"]["B"]["displacedOfferCount"], 6)
        self.assertEqual(proposed["tierOptions"]["C"]["displacedOfferCount"], 6)
        self.assertTrue(proposed["noReplacementSelected"])
        self.assertEqual(proposed["reviewedEffectiveTierOffers"]["37"], [208,193,233])
        registry, _ = shared.compile_design(shared.ROOT)
        self.assertEqual(shared.active_policies(registry, 256, 7), [])
        self.assertEqual(shared.active_policies(registry, 312, 35), [])
        self.assertEqual(self.report["ownerCorrections"][0]["sourceId"], 115)
        rogue = shared.read(shared.ROOT, "Shared/rogue-design.json")
        self.assertEqual(rogue["approvedRapidShot"]["bindings"]["35"]["D"], {"tap":99})
        self.assertTrue(rogue["approvedRapidShot"]["requiresBow"])
        self.assertNotIn("hold", rogue["approvedMainBarBindings"]["bindings"]["35"]["Q"])
        self.assertTrue(rogue["approvedMainBarBindings"]["independentCooldowns"])
        self.assertEqual(len(self.report["resolvedRogueInputConflicts"]), 5)
        ultimate = self.report["deferredUltimateReview"]
        self.assertEqual(ultimate["status"], "deferred_for_dedicated_review")
        self.assertTrue(ultimate["preservePriorExclusions"])
        self.assertTrue(ultimate["noNewGrantsOrTuning"])
        self.assertEqual({x["sourceId"] for x in ultimate["include"]}, {368, 442})
        self.assertEqual(ultimate["legacyBindings"], {"90": "D", "91": "R"})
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
        self.assertEqual(len(self.report["rogueInputConflicts"]), 0)

    def test_defensive_variant_review_is_not_global_exclusion(self):
        rows = self.report["advancedDefensiveVariantReviews"]
        self.assertEqual(rows[0]["state"], "deferred_for_ultimate_review")
        self.assertEqual(rows[1]["state"], "deferred_for_ultimate_review")
        self.assertEqual(rows[0]["classExcluded"], 106)
        self.assertEqual(rows[2]["state"], "source_identity_unverified")

    def test_docket_current(self):
        self.assertEqual((shared.ROOT / review.OUTPUT).read_text(), shared.dump(self.report))


if __name__ == "__main__":
    unittest.main()
