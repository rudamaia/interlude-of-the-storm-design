import unittest

import shared_fighter_review as review
import shared_registry as shared


class FighterReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = review.compile_review(shared.ROOT)
        cls.classes = {r["classId"]: r for r in cls.report["talentReviews"]}

    def test_all_pending_issues_are_reviewed_not_chosen(self):
        self.assertEqual(self.report["counts"]["classesWithPendingTalents"], 5)
        self.assertEqual(self.report["counts"]["pendingTalentIssues"], 5)
        self.assertTrue(all(r["selectedReplacement"] is None for r in self.classes.values()))

    def test_excluded_and_specialized_ids_not_proposed(self):
        forbidden = {148, 226, 328, 329, 141, 142}
        for row in self.classes.values():
            for key in ("eligibleLegacyPassiveCandidates", "sourceOnlyCandidatesRequireEligibilityReview"):
                self.assertFalse(forbidden & {s["sourceId"] for s in row[key]})
        self.assertNotIn(90, self.classes)

    def test_265_approved_266_not_selected(self):
        approved = self.report["lastApprovedDecision"]
        self.assertEqual((approved["decision"], approved["classId"], approved["tier"]), (265, 89, 35))
        self.assertEqual(set(approved["componentSourceIds"]), {227,231})
        proposed = self.report["nextDecisionProposal"]
        self.assertEqual((proposed["classId"], proposed["sourceId"]), (89, 290))
        self.assertEqual(proposed["status"], "not approved")
        self.assertIsNone(proposed["replacement"])
        armor_components = {227,231}
        self.assertFalse(armor_components & {x["sourceId"] for x in self.classes[89]["eligibleLegacyPassiveCandidates"]})
        self.assertEqual(self.classes[89]["approvedIndividualChoices"][0]["designKey"], approved["designKey"])
        warrior = shared.read(shared.ROOT, "Shared/warrior-design.json")
        self.assertEqual(warrior["human"]["dreadnought"]["talents35Review"]["choices"], [330,approved["designKey"],None])

    def test_weapon_constraints(self):
        for cid, forbidden in ((89, 257), (92, 209), (93, 208)):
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
