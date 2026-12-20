import unittest

import shared_fighter_reconciliation as recon
import shared_registry as shared


class FighterReconciliationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = recon.compile_reconciliation(shared.ROOT)

    def test_no_unclassified_findings(self):
        self.assertNotIn("unclassified_review_required", self.report["counts"]["byDisposition"])
        self.assertEqual(self.report["counts"]["legacyAuditFindingsReconciled"],
                         len(self.report["findings"]))

    def test_level5_tattoo_retirement(self):
        retired = self.report["retiredStarterTalents"]
        self.assertEqual({(r["classId"], r["skillId"]) for r in retired},
                         {(0, 168), (0, 211), (0, 198), (31, 77), (31, 91), (31, 294)})
        self.assertEqual(self.report["counts"]["byDisposition"]["superseded_starter_tier"], 2)

    def test_recovery_exclusion_preserves_source(self):
        records = [r for r in self.report["findings"] if r["disposition"] == "exclude_resting_recovery"]
        self.assertEqual(len(records), 16)
        self.assertTrue(all(r["skillId"] == 226 and r["role"] == "passive" for r in records))
        registry, _ = shared.compile_design(shared.ROOT)
        for sid in (148, 226):
            self.assertIn(str(sid), registry["skills"])
            self.assertEqual(shared.active_policies(registry, sid, 0)[0]["state"], "excluded")

    def test_approved_sets_and_namespaced_keys(self):
        sets = self.report["approvedTalentSets"]
        self.assertEqual(set(sets), {"34", "106", "107"})
        self.assertEqual({c["name"] for c in sets["106"]["choices"]},
                         {"Knighthood", "Life Leech Mastery", "Cubic Mastery"})
        self.assertEqual({c["name"] for c in sets["107"]["choices"]},
                         {"Inner Rhythm", "Blade Discipline", "Vampiric Blade"})
        self.assertEqual({c["name"] for c in sets["34"]["choices"]},
                         {"Dual Weapon Mastery", "Martial Discipline", "Arcane Ritual"})

    def test_pending_talents_are_not_guessed(self):
        self.assertEqual(len(self.report["pendingTalentReviews"]), 0)
        self.assertFalse(any(r["classId"] in (106, 107) for r in self.report["pendingTalentReviews"]))
        self.assertEqual({r["retiredSkillId"] for r in self.report["pendingTalentReviews"] if r["classId"] == 90}, set())
        allocation = self.report["approvedTierAllocations"][0]
        self.assertEqual((allocation["retainedTier"], allocation["retiredTier"]), (15, 35))
        replacement = self.report["approvedIndividualTalentReplacements"][0]
        self.assertEqual((replacement["classId"], replacement["legacyVacancyId"], replacement["choice"]["sourceId"]), (90, 153, 429))
        self.assertEqual(self.report["counts"]["byDisposition"]["replace_with_approved_individual_talent"], 14)

    def test_compound_armor_talent_one_choice_distinct_ids(self):
        choices = [r["choice"] for r in self.report["approvedIndividualTalentReplacements"] if r["classId"] == 88]
        self.assertEqual(len(choices), 2)
        armor = next(c for c in choices if "designKey" in c)
        self.assertEqual(recon.choice_source_ids(armor), {227, 231})
        self.assertNotIn("sourceId", armor)
        rule = shared.read(shared.ROOT, "Shared/warrior-design.json")["sharedRules"]["adaptiveArmorMasterySpecialization"]
        self.assertFalse(rule["stacking"])
        self.assertTrue(rule["variants"]["Light"]["preserveNaturalEvasion"])
        self.assertEqual({v["sourceId"] for v in rule["variants"].values()}, {227, 231})
        with self.assertRaisesRegex(ValueError, "invalid compound choice"):
            recon.choice_source_ids({"designKey":"talent:invalid", "componentSourceIds":[227,227]})

    def test_approved_authored_fatal_counter_mastery_is_not_new_active(self):
        replacement = next(x for x in self.report["approvedIndividualTalentReplacements"]
                           if x["classId"] == 109)
        self.assertEqual((replacement["tier"], replacement["legacyVacancyId"], replacement["decisions"]), (35, 328, [272]))
        choice = replacement["choice"]
        self.assertEqual(choice["designKey"], "talent:fatal-counter-mastery")
        self.assertEqual(recon.choice_source_ids(choice), {314})
        self.assertNotIn("sourceId", choice)
        archer = shared.read(shared.ROOT, "Shared/archer-design.json")
        ghost = archer["darkOverrides"]["ghostSentinel"]
        self.assertEqual(ghost["talents35Review"]["choices"], [330, 225, choice["designKey"]])
        effect = ghost["fatalCounterMastery"]
        self.assertEqual(effect["missingHpDamageBonusMultiplier"], 1.5)
        self.assertEqual(effect["baseDamageMultiplier"], 1)
        self.assertTrue(all(effect["preserve"].values()))
        self.assertEqual(effect["approvedTalentOffers"], [{"classId": 109, "tier": 35}])
        self.assertTrue(ghost["rejectedTalent"]["naturalEffectUnchanged"])
        self.assertEqual(archer["uniqueEffects"]["fatalCounter"], {
            "id": 314, "usesCasterHpAtRelease": True, "hpCost": False, "availableAtAnyHp": True})
        with self.assertRaisesRegex(ValueError, "invalid active specialization identity"):
            recon.choice_source_ids({"kind": "active_skill_specialization", "designKey": "talent:bad"})

    def test_talent_range_rule_retires_long_shot_not_natural_passive(self):
        pending = [x for x in self.report["pendingTalentReviews"] if x["classId"] == 37]
        self.assertEqual(pending, [])
        replacement = next(x for x in self.report["approvedIndividualTalentReplacements"] if x["classId"] == 37)
        self.assertEqual((replacement["legacyVacancyId"], replacement["choice"]["sourceId"]), (113,171))
        self.assertEqual(replacement["supersededChoice"]["sourceId"], 193)
        registry, _ = shared.compile_design(shared.ROOT)
        self.assertEqual(shared.active_policies(registry, 113, 37)[0]["state"], "natural_only")
        archer = shared.read(shared.ROOT, "Shared/archer-design.json")["shared"]
        self.assertTrue(archer["longShot"]["preserveNaturalRange"])
        self.assertEqual(archer["archerySpecialization"]["naturalRangeContributionMultiplier"], 1)
        self.assertEqual(archer["archerySpecialization"]["naturalBowPAtkContributionMultiplier"], 2)

    def test_adaptations_not_silently_deleted(self):
        records = [r for r in self.report["findings"] if r["disposition"] == "document_approved_adaptation"]
        self.assertEqual({(r["classId"], r["skillId"]) for r in records}, {(4, 288), (6, 287), (8, 356)})

    def test_generated_report_current(self):
        self.assertEqual((shared.ROOT / recon.OUTPUT).read_text(), shared.dump(self.report))


if __name__ == "__main__":
    unittest.main()
