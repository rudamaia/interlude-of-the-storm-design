import copy
import unittest
from pathlib import Path

import shared_registry as sr


class SharedRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = sr.read(sr.ROOT, "Shared/source-acquisitions.json")
        cls.hierarchy = sr.read(sr.ROOT, "Shared/class-hierarchy.json")
        cls.policies = sr.read(sr.ROOT, "Shared/skill-policy-overrides.json")
        cls.registry, cls.report = sr.compile_design(sr.ROOT)

    def test_full_source_coverage(self):
        self.assertEqual(len(self.registry["skills"]), len(self.source["skills"]))
        self.assertEqual(self.report["counts"]["sourceClasses"], len(self.hierarchy["classes"]))
        self.assertEqual(self.report["counts"]["legacyClassesAudited"], 27)

    def test_canonical_id_does_not_merge_same_name(self):
        self.assertIn("141", self.registry["skills"])
        self.assertIn("249", self.registry["skills"])
        self.assertNotEqual(self.registry["skills"]["141"]["sourceRef"], self.registry["skills"]["249"]["sourceRef"])
        self.assertIn({"nameKey": "weapon mastery", "ids": [141, 249, 250]},
                      self.report["sameNameDistinctIdGroups"])

    def test_no_implicit_grants(self):
        self.assertEqual(self.registry["skills"]["141"]["policies"], [])
        for entry in self.registry["skills"].values():
            self.assertEqual(set(entry), {"sourceRef", "policies"})

    def test_policy_scoping(self):
        self.assertEqual(sr.active_policies(self.registry, 368, 106)[0]["state"], "approved_policy_reference")
        self.assertEqual(sr.active_policies(self.registry, 368, 90)[0]["state"], "approved_policy_reference")
        self.assertEqual(sr.active_policies(self.registry, 328, 90)[0]["state"], "natural_only")
        self.assertEqual(sr.active_policies(self.registry, 130, 89)[0]["state"], "approved_policy_reference")
        self.assertEqual(sr.active_policies(self.registry, 130, 88), [])

    def test_power_break_globally_excluded(self):
        for cid in self.hierarchy["classes"]:
            rules = sr.active_policies(self.registry, 115, int(cid))
            self.assertEqual(rules[0]["state"], "excluded")
            self.assertEqual(rules[0]["scope"], "global")
        self.assertTrue(any(f["kind"] == "legacy_policy_conflict" and f["skillId"] == 115
                            and f["classId"] == 35 for f in self.report["findings"]))

    def test_passive_conversions_flag_stale_guard_active(self):
        for sid in (256,312,197,288,322):
            self.assertTrue(any(r["state"] == "passive_only" for r in sr.active_policies(self.registry, sid, 4)))
        self.assertTrue(any(f["kind"] == "legacy_policy_conflict" and f["classId"] == 4 and
                            f["skillId"] == 288 and f["role"] == "active" for f in self.report["findings"]))
        for sid in (317,340):
            self.assertFalse(any(r["state"] == "passive_only" for r in sr.active_policies(self.registry, sid, 3)))

    def test_global_lethal_and_shadows_precedence(self):
        for sid in (343, 344):
            self.assertEqual(sr.active_policies(self.registry, sid, 93)[0]["decisions"], [54, 55, 56, 57])
        rule = sr.read(sr.ROOT, "Shared/dancer-singer-design.json")["approvedDarkElf"]["shadows"]
        self.assertFalse(rule["reconceal"])
        self.assertIn(222, rule["decisions"])
        self.assertTrue(rule["binding"]["independentCooldown"])

    def test_cycle_fails(self):
        classes = copy.deepcopy(self.hierarchy["classes"])
        classes["0"]["parent"] = 1
        with self.assertRaisesRegex(ValueError, "cycle"):
            sr.ancestry(classes, 1)

    def test_unknown_skill_fails(self):
        source = copy.deepcopy(self.source)
        source["classes"]["0"].append([9999999, 1, 1, 0])
        with self.assertRaisesRegex(ValueError, "unknown source skill"):
            sr.resolve(source, self.hierarchy)

    def test_broken_policy_reference_fails(self):
        policies = copy.deepcopy(self.policies)
        policies["overrides"]["110"][0]["ref"] = "global-design-rules.json#rules.not_real"
        with self.assertRaisesRegex(ValueError, "broken policy reference"):
            sr.validate_policies(sr.ROOT, policies, self.source, self.hierarchy)

    def test_conflicts_are_visible(self):
        def has(kind, cid, sid):
            return any(f["kind"] == kind and f["classId"] == cid and f["skillId"] == sid
                       for f in self.report["findings"])
        self.assertFalse(has("legacy_policy_conflict", 106, 368))
        self.assertTrue(has("legacy_policy_conflict", 88, 328))
        self.assertTrue(has("repeated_legacy_talent_id", 1, 211))
        self.assertTrue(has("outside_source_ancestry_review", 4, 288))

    def test_generated_report_is_current(self):
        self.assertEqual((sr.ROOT / sr.AUDIT).read_text(), sr.dump(self.report))


if __name__ == "__main__":
    unittest.main()
