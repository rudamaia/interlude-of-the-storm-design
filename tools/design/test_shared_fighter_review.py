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

    def test_consolidated_magnitudes_and_all_reviewed_migrations(self):
        approved = self.report["lastApprovedDecision"]
        self.assertEqual(approved["decision"], 291)
        self.assertTrue(approved["gameplayValidationPending"])
        global_plan = self.report["approvedGlobalToggleTalentPlan"]
        self.assertEqual(global_plan["eligibleRootClassIds"], [1,7,22,35,45])
        self.assertEqual(len(global_plan["sourceEligibleClassIds"]), 23)
        self.assertTrue(global_plan["mutuallyExclusive"])
        self.assertFalse(global_plan["naturalUnlock"])
        self.assertEqual(self.report["counts"]["pendingTierMigrationReviews"], 0)
        self.assertEqual(self.report["counts"]["pendingTierMigrationOfferReplacements"], 0)
        actual = {x["classId"]: x["approvedOffers"] for x in self.report["approvedTierMigrationReviews"]}
        self.assertEqual(actual, {1:[256,312,211], 7:[256,312,169], 35:[256,312,169],
                                  2:[451,290,287], 8:[171,356,137], 9:[313,137,131]})
        family = {x["classId"]: x["approvedOffers"] for x in self.report["approvedEffectFamilyReviews"]}
        self.assertEqual(family, {36:[209,171,233],37:[208,171,233]})
        self.assertIsNone(self.report["nextDecisionProposal"])
        conversion = self.report["approvedPassiveConversions"]
        self.assertEqual(conversion["activationMp"], 0)
        self.assertEqual(conversion["recurringMp"], 0)
        self.assertIsNone(conversion["actionSlot"])
        self.assertEqual(conversion["keepUnchanged"], [340,317])
        self.assertEqual(conversion["balancePending"], [])
        magnitudes = conversion["approvedMagnitudes"]
        self.assertEqual(magnitudes["256"]["accuracy"], 2)
        self.assertEqual((magnitudes["312"]["criticalDamageFlat"][0],magnitudes["312"]["criticalDamageFlat"][-1]),(21,365))
        self.assertEqual(magnitudes["197"]["darkResistancePercent"], [5,8])
        self.assertEqual(magnitudes["288"]["shieldBlockChanceMultiplier"], 1.2)
        self.assertEqual(magnitudes["322"]["additionalShieldDefenseEndpoints"], [178.4,224])
        self.assertFalse(magnitudes["322"]["stacking"])
        inventory = self.report["toggleConversionInventory"]["candidates"]
        self.assertEqual({x["sourceId"] for x in inventory if x["category"] == "stat_modifier"}, {256,312,197,288,322})
        self.assertEqual({x["sourceId"] for x in inventory if x["category"] == "tactical_mode"}, {317,340})
        self.assertIsNone(self.report["suspendedDecisionProposal"])
        self.assertEqual(self.report["ownerCorrections"][0]["sourceId"], 115)
        rogue = shared.read(shared.ROOT, "Shared/rogue-design.json")
        self.assertEqual(rogue["approvedRapidShot"]["bindings"]["35"]["D"], {})
        self.assertTrue(rogue["approvedRapidShot"]["requiresBow"])
        self.assertNotIn(35, rogue["sharedControls"]["extensions"]["bleedHoldQ"]["eligibleClassIds"])
        self.assertTrue(rogue["sharedControls"]["independentCooldowns"])
        self.assertEqual(len(self.report["resolvedRogueInputConflicts"]), 5)
        ultimate = self.report["deferredUltimateReview"]
        self.assertEqual(ultimate["status"], "deferred_for_dedicated_review")
        self.assertTrue(ultimate["preservePriorExclusions"])
        self.assertTrue(ultimate["noNewTuning"])
        self.assertEqual(ultimate["vengeanceRestorationDecision"],316)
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
        self.assertEqual(rogue["passiveTalentEffects"]["256"]["legacyToggleBaseline"]["recurringMpPerLevel"], .2)
        self.assertEqual(rogue["passiveTalentEffects"]["256"]["recurringMp"], 0)
        self.assertEqual(rogue["passiveTalentEffects"]["256"]["approvedMagnitudeRef"], "global-design-rules.json#rules.passiveConversions.approvedMagnitudes.256")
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
