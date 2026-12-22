"""Apply explicit owner decisions to the legacy audit without creating playable grants."""
import argparse
from collections import Counter
from pathlib import Path

import shared_registry as shared
from offer_sets import resolve_offer_sets

ROOT = shared.ROOT
OUTPUT = Path("Shared/fighter-reconciliation-audit.json")


def choice_source_ids(choice):
    """Resolve audit identities without collapsing a compound talent's source IDs."""
    if "sourceId" in choice:
        shared.require("designKey" not in choice and "componentSourceIds" not in choice,
                       "ambiguous single-source choice")
        return {choice["sourceId"]}
    if choice.get("kind") == "active_skill_specialization":
        shared.require(choice.get("designKey", "").startswith("talent:") and
                       "componentSourceIds" not in choice and isinstance(choice.get("linkedActiveSourceId"), int),
                       "invalid active specialization identity")
        return {choice["linkedActiveSourceId"]}
    ids = choice.get("componentSourceIds", [])
    shared.require(choice.get("designKey", "").startswith("talent:") and len(set(ids)) == len(ids) and len(ids) > 1,
                   "invalid compound choice")
    return set(ids)


def compile_reconciliation(root):
    registry, audit = shared.compile_design(root)
    rules = shared.read(root, "Shared/fighter-reconciliation-rules.json")
    rows = {r["id"]: r for path in shared.ROSTERS for r in shared.read(root, path)}
    starter = rules["starter"]
    starter_ids = set(starter["classes"])
    approved = rules["approvedTalentSets"]
    active = {(r["classId"], r["skillId"]): r for r in rules["excludedActiveSlots"]}
    tier_allocations = {(r["classId"], r["skillId"]): r for r in rules.get("approvedTierAllocations", [])}
    for (cid, sid), allocation in tier_allocations.items():
        retained = rows[allocation["retainedClassId"]]
        retired = rows[cid]
        shared.require(sid in retained["talents"] and sid in retired["talents"],
                       f"stale tier allocation: {cid}/{sid}")
        shared.require(retained["level"] + 5 == allocation["retainedTier"] and
                       retired["level"] + 5 == allocation["retiredTier"],
                       f"invalid tier allocation: {cid}/{sid}")
    exceptions = {(r["classId"], r["skillId"], r["role"]): r
                  for r in rules["approvedSourceAncestryExceptions"]}
    source = shared.read(root, "Shared/source-acquisitions.json")["skills"]
    resolved = shared.read(root, "Shared/resolved-source-trees.json")["classes"]
    replacements_list = rules.get("approvedIndividualTalentReplacements", [])
    replacements = {(r["classId"], r["legacyVacancyId"]): r for r in replacements_list}
    shared.require(len(replacements) == len(replacements_list), "duplicate replacement vacancy")
    seen = set()
    plan = resolve_offer_sets(rules["approvedTierMigrationPlan"],
                              shared.read(root, "Shared/global-design-rules.json")["rules"])
    migrated_offers = {item["classId"]: item["approvedOffers"]
                       for item in plan["approvedReviews"] + plan["additionalEffectFamilyReviews"]}
    for (cid, old), r in replacements.items():
        choice = r["choice"]
        ids = choice_source_ids(choice)
        shared.require(old in rows[cid]["talents"] and r["tier"] == rows[cid]["level"] + 5,
                       f"stale individual replacement: {cid}/{old}")
        chain = resolved[str(cid)]["chain"]
        earlier_offers = {x for ancestor in chain[:-1] if ancestor in rows and rows[ancestor]["level"] > 1
                          for x in migrated_offers.get(ancestor, rows[ancestor]["talents"])}
        for other in replacements_list:
            if other["classId"] in chain[:-1]:
                earlier_offers.update(choice_source_ids(other["choice"]))
        if "sourceId" in choice:
            sid = choice["sourceId"]
            shared.require(str(sid) in source and choice["name"] in source[str(sid)]["names"],
                           "replacement name mismatch")
        else:
            file, pointer = choice["canonicalRef"].split("#", 1)
            definition = shared.read(root, Path("Shared") / file)
            for part in pointer.split("."):
                definition = definition[part]
            if choice.get("kind") == "active_skill_specialization":
                shared.require(
                    definition["designKey"] == choice["designKey"] and
                    definition["name"] == choice["name"] and
                    definition["kind"] == choice["kind"] and
                    definition["linkedActiveSourceId"] == choice["linkedActiveSourceId"] and
                    (any(s["id"] == choice["linkedActiveSourceId"] and
                         s["key"] == definition["linkedActiveBinding"] for s in rows[cid]["skills"])
                     or (cid == 109 and definition["decision"] == 272 and
                         definition["linkedActiveBinding"] == "Hold Q" and
                         any(s["id"] == 314 and s["key"] == "Hold W" for s in rows[cid]["skills"]) and
                         shared.read(root, "Shared/archer-design.json")["reviewedLayouts"]["109"]["Q"]["hold"] == "Fatal Counter")) and
                    {"classId": cid, "tier": r["tier"]} in definition["approvedTalentOffers"] and
                    definition["decision"] in r["decisions"] and
                    definition["missingHpDamageBonusMultiplier"] == 1.5 and
                    definition["baseDamageMultiplier"] == 1 and
                    definition["preserve"] == {"mpCost": True, "hpCost": True, "cooldown": True,
                        "range": True, "bowPredicate": True, "hpAtRelease": True,
                        "otherSkills": True, "lethalProbability": True},
                    f"invalid active skill specialization: {cid}/{old}")
            else:
                shared.require(definition["designKey"] == choice["designKey"] and
                           definition["stacking"] is False and
                           set(definition["variants"]).issubset(rows[cid]["armor"]) and
                           ids == {x["sourceId"] for x in definition["variants"].values()} and
                           {"classId": cid, "tier": r["tier"]} in definition["approvedTalentOffers"],
                           f"invalid compound equipment specialization: {cid}/{old}")
        for sid in ids:
            shared.require(str(sid) in source and any(k.startswith(f"{sid}:") for k in resolved[str(cid)]["skills"]),
                           f"replacement lacks source ancestry: {cid}/{sid}")
            shared.require(sid not in earlier_offers and sid not in rows[cid]["talents"] and (cid, sid) not in seen,
                           f"replacement duplicates existing talent: {cid}/{sid}")
            shared.require(not any(p["state"] in ("excluded", "natural_only") for p in shared.active_policies(registry, sid, cid)),
                           f"replacement conflicts with policy: {cid}/{sid}")
            seen.add((cid, sid))
    applied = set()
    # Fail if the legacy baseline changes under a manual migration record.
    for key, rule in approved.items():
        row = rows[int(key)]
        shared.require(set(rule["retireLegacyIds"]).issubset(row["talents"]), f"stale talent set: {key}")
        shared.require(len(rule["choices"]) == 3, f"invalid talent set: {key}")
        shared.require(rule["tier"] == row["level"] + 5, f"incorrect talent tier: {key}")
        identifiers = []
        for choice in rule["choices"]:
            shared.require(("sourceId" in choice) != ("designKey" in choice), "ambiguous talent identity")
            if "sourceId" in choice:
                sid = choice["sourceId"]
                shared.require(sid in row["talents"] and str(sid) in source, f"unverified retained ID: {key}")
                identifiers.append(str(sid))
            else:
                shared.require(choice["designKey"].startswith("talent:"), "invalid design key")
                identifiers.append(choice["designKey"])
        shared.require(len(set(identifiers)) == 3, f"duplicate talent choice: {key}")
    for (cid, sid), rule in active.items():
        shared.require(any(s["id"] == sid and s["key"] == rule["legacyBinding"] for s in rows[cid]["skills"]),
                       f"stale active exclusion: {cid}/{sid}")

    reviewed = []
    pending = []
    for finding in audit["findings"]:
        cid, sid = finding["classId"], finding["skillId"]
        kind, role = finding["kind"], finding.get("role")
        result = dict(finding)
        if cid in starter_ids and role == "talent":
            result.update(disposition="retire_starter_talent", resolutionDecisions=starter["decisions"])
        elif kind == "repeated_legacy_talent_id" and finding["earlierClassId"] in starter_ids:
            result.update(disposition="superseded_starter_tier", resolutionDecisions=starter["decisions"])
        elif kind == "legacy_policy_conflict" and sid in (148, 226):
            result.update(disposition="exclude_resting_recovery", resolutionDecisions=[154])
        elif kind == "legacy_policy_conflict" and role == "active" and any(
                p["state"] == "passive_only" for p in shared.active_policies(registry, sid, cid)):
            result.update(disposition="convert_to_approved_passive",
                          resolutionDecisions=finding["decisions"],
                          instruction="retire active input; preserve gate and equipment predicates; approved consolidated magnitude; gameplay validation pending")
        elif kind == "legacy_policy_conflict" and (cid, sid) in active:
            result.update(disposition="remove_excluded_active", resolutionDecisions=active[cid, sid]["decisions"],
                          instruction=active[cid, sid]["disposition"])
        elif kind == "legacy_policy_conflict" and role == "talent" and sid == 193 and cid in migrated_offers:
            shared.require(193 not in migrated_offers[cid] and 171 in migrated_offers[cid],
                           "critical-damage family migration is inconsistent")
            result.update(disposition="replace_with_approved_tier_migration",
                          resolutionDecisions=[291], replacement={"sourceId":171,"name":"Esprit"})
        elif kind == "legacy_policy_conflict" and role == "talent" and sid in (113, 328, 329):
            if str(cid) in approved and sid in approved[str(cid)]["retireLegacyIds"]:
                result.update(disposition="replace_with_approved_talent_set",
                              resolutionDecisions=approved[str(cid)]["decisions"])
            elif (cid, sid) in replacements:
                replacement = replacements[cid, sid]
                result.update(disposition="replace_with_approved_individual_talent",
                              resolutionDecisions=replacement["decisions"], replacement=replacement["choice"])
                applied.add((cid, sid))
            else:
                result.update(disposition="remove_from_talents_preserve_natural",
                              resolutionDecisions=finding["decisions"], replacement=None)
                pending.append({"classId": cid, "retiredSkillId": sid,
                                "reason": "natural-only range talent" if sid == 113 else "natural-only talent",
                                "decision": finding["decisions"][-1]})
        elif kind == "outside_source_ancestry_review" and (cid, sid, role) in exceptions:
            e = exceptions[cid, sid, role]
            result.update(disposition="document_approved_adaptation", resolutionDecisions=e["decisions"],
                          instruction=e["disposition"])
        elif kind == "repeated_legacy_talent_id":
            allocation = tier_allocations.get((cid, sid))
            if allocation:
                shared.require(finding["earlierClassId"] == allocation["retainedClassId"],
                               f"tier allocation ancestry mismatch: {cid}/{sid}")
                replacement = replacements.get((cid, sid))
                if replacement:
                    result.update(disposition="replace_with_approved_individual_talent",
                                  resolutionDecisions=sorted(set(allocation["decisions"] + replacement["decisions"])),
                                  replacement=replacement["choice"])
                    applied.add((cid, sid))
                else:
                    result.update(disposition="approved_tier_allocation_replacement_pending",
                                  resolutionDecisions=allocation["decisions"], replacement=None)
                    pending.append({"classId": cid, "retiredSkillId": sid,
                                    "retainedTier": allocation["retainedTier"],
                                    "replacementTier": allocation["retiredTier"],
                                    "reason": "approved retirement of duplicate; distinct replacement pending",
                                    "decision": 257})
            else:
                result.update(disposition="needs_replacement_review", resolutionDecisions=[234], replacement=None)
                pending.append({"classId": cid, "conflictingSkillId": sid, "earlierClassId": finding["earlierClassId"], "reason": "repeated talent; choose which tier retains it before replacement", "decision": 234})
        else:
            result.update(disposition="unclassified_review_required")
        reviewed.append(result)

    shared.require(applied == set(replacements), "individual replacement has no reconciled vacancy")

    # Starter rows contain six stale options; some are covered by multiple audit findings.
    retired_starter = [
        {"classId": cid, "skillId": sid, "decisions": starter["decisions"]}
        for cid in starter["classes"] for sid in rows[cid]["talents"]
    ]
    counts = Counter(x["disposition"] for x in reviewed)
    return {
        "schemaVersion": 1,
        "status": "design migration and review ledger; not runtime authority",
        "counts": {
            "legacyAuditFindingsReconciled": len(reviewed),
            "byDisposition": dict(counts),
            "legacyStarterTalentsRetired": len(retired_starter),
            "approvedFullTalentSets": len(approved),
            "approvedIndividualTalentReplacements": len(replacements),
            "pendingTalentReviews": len(pending),
        },
        "findings": reviewed,
        "retiredStarterTalents": retired_starter,
        "approvedTalentSets": approved,
        "approvedTierAllocations": list(tier_allocations.values()),
        "approvedTierMigrationPlan": rules["approvedTierMigrationPlan"],
        "approvedIndividualTalentReplacements": replacements_list,
        "pendingTalentReviews": pending,
        "nextReview": [
            * (["Resolve remaining talent replacement slots without guessing."] if pending else
               ["Legacy talent vacancy audit resolved; Snipe no-range adaptation approved by 273; generator and runtime sync pending."]),
            "Reviewed inherited Accuracy/Vicious Stance tier migrations and critical-damage family conflicts resolved; see approvedTierMigrationPlan. Future Elf/Orc trees require review.",
            "Dedicated all-class ultimate review deferred under 274; preserve existing Human Vengeance provisionally and Shillien Templar exclusion.",
            "Reconcile all legacy class and binding rows; only then integrate playable generator and runtime."
        ],
        "limitations": rules["limitations"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = compile_reconciliation(ROOT)
    rendered = shared.dump(data)
    if args.check:
        shared.require((ROOT / OUTPUT).read_text() == rendered, "reconciliation ledger is stale")
    else:
        (ROOT / OUTPUT).write_text(rendered)
    print(shared.dump(data["counts"]), end="")


if __name__ == "__main__":
    main()
