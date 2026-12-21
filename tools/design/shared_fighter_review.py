"""Screen legacy talent review candidates and control conflicts; do not select replacements."""
import argparse
import re
from collections import defaultdict
from pathlib import Path

import shared_registry as shared
import shared_fighter_reconciliation as recon

ROOT = shared.ROOT
OUTPUT = Path("Shared/fighter-review-docket.json")


def compile_review(root):
    ledger = recon.compile_reconciliation(root)
    registry, _ = shared.compile_design(root)
    source = shared.read(root, "Shared/source-acquisitions.json")["skills"]
    resolved = shared.read(root, "Shared/resolved-source-trees.json")["classes"]
    rows = {r["id"]: r for path in shared.ROSTERS for r in shared.read(root, path)}
    type_evidence = shared.read(root, "Reference/fighter/fighter-passive-talent-source.json")
    known_passives = {r["id"] for r in type_evidence
                      if re.search(r'name="operateType"\s+val="OP_PASSIVE"', r["xml"])}
    pending = defaultdict(list)
    for item in ledger["pendingTalentReviews"]:
        pending[item["classId"]].append(item)

    def name_keys(sid):
        return {n.casefold() for n in source[str(sid)]["names"]}

    # Predicates established in the existing reviewed design, not generic
    # permission to use an inherited skill with another weapon.
    weapon_predicates = {113: {"Bow"}, 144: {"Dual"}, 208: {"Bow"},
                         209: {"Dagger"}, 216: {"Polearm"},
                         217: {"Sword", "Blunt"}, 257: {"Sword", "Blunt", "Greatsword"},
                         431: {"Bow"}, 432: {"Dagger"}}
    rules = shared.read(root, "Shared/fighter-reconciliation-rules.json")
    rejected = {(r["classId"], r["sourceId"]): r for r in rules.get("rejectedTalentProposals", [])}
    shared.require(len(rejected) == len(rules.get("rejectedTalentProposals", [])), "duplicate rejected talent proposal")
    talent_reviews = []
    for cid, items in pending.items():
        row = rows[cid]
        chain = resolved[str(cid)]["chain"]
        eligible = {int(k.split(":")[0]) for k in resolved[str(cid)]["skills"]}
        already_offered = {sid for x in chain if x in rows and rows[x]["level"] > 1
                           for sid in rows[x]["talents"]}
        approved_choices = [r for r in ledger["approvedIndividualTalentReplacements"] if r["classId"] in chain]
        for approved_choice in approved_choices:
            already_offered.update(recon.choice_source_ids(approved_choice["choice"]))
        offered_names = set().union(*(name_keys(sid) for sid in already_offered if str(sid) in source))
        candidates = []
        name_collision_review = []
        legacy_ids = set(row["passives"])
        source_only = []
        incompatible = []
        # Keep source-only evidence separate, never promote it to a playable grant.
        for sid in sorted(eligible & known_passives):
            if sid in already_offered or sid in (141, 142) or (cid, sid) in rejected:
                continue
            policies = shared.active_policies(registry, sid, cid)
            if any(x["state"] in ("excluded", "natural_only") for x in policies):
                continue
            record = {"sourceId": sid, "names": source[str(sid)]["names"],
                      "state": "candidate_only"}
            if sid in weapon_predicates and not (weapon_predicates[sid] & set(row["weapons"])):
                incompatible.append(record)
            elif name_keys(sid) & offered_names:
                name_collision_review.append(record)
            elif sid in legacy_ids:
                candidates.append(record)
            else:
                source_only.append(record)
        talent_reviews.append({
            "classId": cid, "className": row["name"], "issues": items,
            "eligibleLegacyPassiveCandidates": candidates,
            "sameNameAsExistingTalentReview": name_collision_review,
            "sourceOnlyCandidatesRequireEligibilityReview": source_only,
            "incompatibleWeaponCandidatesExcludedFromScreening": incompatible,
            "approvedIndividualChoices": [r["choice"] for r in approved_choices if r["classId"] == cid],
            "rejectedCandidates": [r for (class_id, _), r in rejected.items() if class_id == cid],
            "selectedReplacement": None,
        })

    progress = rules["reviewProgress"]
    proposal = progress["nextDecisionProposal"]
    archer = shared.read(root, "Shared/archer-design.json")
    snipe = archer["shared"]["snipeRangeReview"]
    range_rule = shared.read(root, "Shared/global-design-rules.json")["rules"]["talentRangeAmplification"]
    shared.require(
        snipe["state"] == "approved" and snipe["approvedDecision"] == 273 and
        snipe["approvedAttackRangeBonus"] == snipe["approvedSkillCastRangeBonus"] == 0 and
        range_rule["snipeResolutionDecision"] == 273 and range_rule["snipeAdditionalAttackRange"] == 0 and
        range_rule["snipeAdditionalSkillCastRange"] == 0 and range_rule["preserveNaturalRange"] and
        snipe["retainTalentGate"] and snipe["retainsNaturalArcherRange"] and
        snipe["preservePriorOffensiveEffects"] and snipe["independentRapidShotCooldown"] and
        (snipe["approvedDurationSeconds"], snipe["approvedCooldownSeconds"], snipe["approvedCastSeconds"]) == (15, 60, 2) and
        snipe["immobility"] and not snipe["voluntaryCancel"] and snipe["requiresBow"] and snipe["attacksAndSkillsAllowed"] and
        re.search(r'stat="pAtkRange"\s+val="300"', next(x["xml"] for x in type_evidence if x["id"] == snipe["sourceId"])) is not None and
        all(any(x["id"] == snipe["sourceId"] and x["key"] == snipe["binding"] and x.get("talent") == snipe["sourceId"]
                for x in rows[cid]["skills"]) for cid in snipe["classIds"]),
        "approved Snipe adaptation conflicts with preserved talent gate, timing or no-range rule")
    ultimate_review = shared.read(root, "Shared/global-design-rules.json")["rules"]["ultimateReview"]
    vengeance_review = shared.read(root, "Shared/knight-design.json")["shared"]["vengeanceReview"]
    shared.require(ultimate_review["decision"] == 274 and ultimate_review["status"] == "deferred_for_dedicated_review" and
                   ultimate_review["preservePriorExclusions"] and ultimate_review["noNewGrantsOrTuning"] and
                   ultimate_review["explicitShillienTemplarExclusion"] and
                   vengeance_review["decision"] == 274 and vengeance_review["retainExistingHumanDesign"] and
                   vengeance_review["excludedClassIds"] == [106] and
                   vengeance_review["provisionalHumanBindings"] == {"90": "D", "91": "R"} and
                   any(p["state"] == "excluded" for p in shared.active_policies(registry, 368, 106)) and
                   all(not any(p["state"] == "excluded" for p in shared.active_policies(registry, 368, cid)) and
                       any(x["id"] == 368 and x["key"] == vengeance_review["provisionalHumanBindings"][str(cid)]
                           for x in rows[cid]["skills"]) for cid in (90,91)),
                   "deferred ultimate review must preserve prior Vengeance decisions")
    rogue = shared.read(root, "Shared/rogue-design.json")
    approved_aux = rogue["approvedAuxiliaryBindings"]
    shared.require(approved_aux["decision"] == 275 and approved_aux["accuracy"] ==
                   {"sourceId": 256, "auxiliary": None, "whenEligible": True, "conversionDecision":280} and
                   approved_aux["classSpecificBuffs"] == [
                       {"sourceId": 356, "classIds": [8,93], "auxiliary": 3, "requiresSelectedTalent": True},
                       {"sourceId": 131, "classIds": [9,92], "auxiliary": None,
                        "requiresSelectedTalent": True, "historicalAuxiliary": 3,
                        "operation": "selected_talent_passive", "conversionDecision": 302,
                        "preserveBothSourceEffectAndPenalty": True}] and
                   approved_aux["preserveEffectsCostsAndEligibility"] and
                   len(rogue["resolvedControlConflicts"]) == 5 and
                   [x["resolutionDecision"] for x in rogue["resolvedControlConflicts"]] == [275,275,276,277,278],
                   "approved Human and Assassin Rogue bindings not preserved")
    assassin = approved_aux["assassin"]
    shared.require(assassin["decision"] == 276 and assassin["classIds"] == [35,36,37,108,109] and
                   assassin["bindings"] == {"77":None,"91":None} and
                   assassin["conversionDecision"] == 292 and not assassin["moveAttackAuraAtPromotionOnly"] and assassin["preserveOtherDarkFighterBindings"] and
                   assassin["preserveEffectsCostsAndEligibility"] and
                   shared.read(root, "Shared/fighter-starter-design.json")["naturalDarkFighter"]["77"]["auxiliary"] is None,
                   "Assassin auxiliary override conflicts with starter binding")
    main_bar = rogue["approvedMainBarBindings"]
    shared.require(main_bar["decision"] == 277 and main_bar["classIds"] == [7,35] and
                   main_bar["bindings"] == {"7":{"Q":{"tap":16,"hold":96},"W":{"tap":56,"hold":101}},
                                             "35":{"Q":{"tap":16},"W":{"tap":56,"hold":101}}} and
                   main_bar["independentCooldowns"] and main_bar["acquisitionPredicatesPreserved"] and
                   main_bar["preserveExistingED"] and main_bar["noAutomaticDescendantOverrides"] and
                   main_bar["bleedAssassinNotApproved"] and
                   all(any(k.startswith(f"{sid}:") for k in resolved[str(cid)]["skills"])
                       for cid, ids in [(7,[16,56,96,101]),(35,[16,56,101])] for sid in ids),
                   "approved Rogue Q/W input mapping changed")
    rapid = rogue["approvedRapidShot"]
    shared.require(rapid["decision"] == 278 and rapid["revision"] == 3 and rapid["conversionDecision"] == 303 and rapid["sourceRankBonusesPercent"] == [8,12] and rapid["stacksWithHaste"] and
                   rapid["bindings"] == {"7":{"D":{}},"35":{"D":{}}} and
                   rapid["requiresBow"] and rapid["naturalAcquisition"] and rapid["holdDEmpty"] and
                   rapid["noAutomaticDescendantOverrides"] and
                   all(any(k.startswith("99:") for k in resolved[str(cid)]["skills"]) for cid in (7,35)) and
                   all(any(x["state"] == "excluded" and x["scope"] == "global"
                           for x in shared.active_policies(registry, 115, int(cid))) for cid in resolved),
                   "approved Rapid Shot must preserve global Power Break exclusion")
    pair = shared.read(root, "Shared/global-design-rules.json")["rules"]["accuracyViciousStanceTalentPair"]
    migration = rules["approvedTierMigrationPlan"]
    eligible = {int(cid) for cid, node in resolved.items()
                if all(any(k.startswith(f"{sid}:") for k in node["skills"]) for sid in (256,312))}
    roots = {cid for cid in eligible if not (set(resolved[str(cid)]["chain"][:-1]) & eligible)}
    shared.require(pair["decision"] == 279 and pair["option"] == "B" and pair["tier"] == 15 and
                   pair["mutuallyExclusive"] and not pair["naturalUnlock"] and pair["inheritSelectedTalent"] and
                   pair["bindings"] == {"256":None,"312":None} and pair["noDuplicateLaterOffers"] and
                   pair["noAutomaticPlayableGrant"] and set(pair["sourceEligibleClassIds"]) == eligible and
                   set(pair["eligibleRootClassIds"]) == roots and set(pair["reviewedRoots"]) == roots & set(rows) and
                   set(pair["unreviewedRoots"]) == roots - set(rows) and pair["unreviewedTreesRequireFullReview"],
                   "global toggle talent plan conflicts with source scope or selected tier")
    # The legacy roster is pinned evidence; overlay approved tier offers rather than
    # silently treating historical talent IDs as current playable authority.
    migrations = migration["approvedReviews"] + migration["additionalEffectFamilyReviews"]
    effective = {cid: [{sid} for sid in row["talents"]]
                 for cid, row in rows.items() if row["level"] > 1}
    for r in ledger["approvedIndividualTalentReplacements"]:
        cid = r["classId"]
        effective[cid] = [recon.choice_source_ids(r["choice"]) if x == {r["legacyVacancyId"]} else x
                          for x in effective[cid]]
    for item in migrations:
        cid = item["classId"]
        offers = item["approvedOffers"]
        baseline = item.get("previousApprovedOffers", item["existingOffers"])
        shared.require(item["state"] == "approved" and item["preserveNaturalPassives"] and
                       item["tier"] == rows[cid]["level"] + 5 and item["existingOffers"] == rows[cid]["talents"] and
                       len(offers) == len(set(offers)) == 3 and
                       set(item["retireOfferIds"]) == set(baseline) - set(offers),
                       f"invalid approved tier migration {cid}")
        for sid in set(offers) - set(baseline):
            shared.require(any(k.startswith(f"{sid}:") for k in resolved[str(cid)]["skills"]) and
                           (sid in known_passives or sid in pair["sourceIds"]) and
                           not any(x["state"] in ("excluded", "natural_only")
                                   for x in shared.active_policies(registry, sid, cid)),
                           f"new talent is not an eligible passive: {cid}/{sid}")
        if "requiredOffers" in item:
            shared.require(set(item["requiredOffers"]).issubset(offers), "missing shared pair")
            file, pointer = item["canonicalOfferSetRef"].split("#")
            definition = shared.read(root, "Shared/" + file)
            for key in pointer.split("."):
                definition = definition[key]
            shared.require(offers == definition["sourceIds"] and cid in definition["classIds"] and
                           item["tier"] == definition["tier"], "shared offer definition drift")
        else:
            shared.require(not set(offers) & set(pair["sourceIds"]), "later duplicate shared pair")
            file, pointer = item["canonicalSpecializationRef"].split("#")
            definition = shared.read(root, "Shared/" + file)
            for key in pointer.split("."):
                definition = definition[key]
            shared.require(definition["sourceId"] in offers and
                           {"classId": cid, "tier": item["tier"]} in definition["approvedTalentOffers"],
                           "specialization definition drift")
        effective[cid] = [{sid} for sid in offers]
    shared.require(not migration["pendingReviews"] and len(migration["approvedReviews"]) == 6 and
                   len(migration["additionalEffectFamilyReviews"]) == 2 and
                   set(effective[7][0] | effective[7][1] | effective[7][2]) ==
                   set(effective[35][0] | effective[35][1] | effective[35][2]),
                   "reviewed migration incomplete")
    for cid in rows:
        chain = resolved[str(cid)]["chain"]
        if not set(chain) & set(pair["reviewedRoots"]):
            continue
        options = [sid for ancestor in chain if ancestor in effective for choice in effective[ancestor] for sid in choice]
        shared.require(len(options) == len(set(options)), f"repeated talent in reviewed ancestry {cid}")
        shared.require(len(set(options) & {193, 312}) <= 1,
                       f"duplicate cAtkAdd talent effect family in reviewed ancestry {cid}")
    toggle_inventory = shared.read(root, "Shared/toggle-review.json")
    conversion = shared.read(root, "Shared/global-design-rules.json")["rules"]["passiveConversions"]
    candidates = toggle_inventory["candidates"]
    shared.require(conversion["sourceIds"] == [256,312,197,288,322] and conversion["keepUnchanged"] == [340,317] and
                   conversion["activationMp"] == conversion["recurringMp"] == 0 and conversion["actionSlot"] is None and
                   conversion["selectedTalentIds"] == [256,312,197] and conversion["naturalIds"] == [288,322] and
                   conversion["evolution"] == {"base":288,"successor":322,"stacking":False} and
                   set(conversion["balancePending"]) | {int(x) for x in conversion["approvedMagnitudes"]} == set(conversion["sourceIds"]) and
                   not (set(conversion["balancePending"]) & {int(x) for x in conversion["approvedMagnitudes"]}) and
                   conversion["balancePending"] == toggle_inventory["balanceReviewPending"] and
                   toggle_inventory["approvedConversionIds"] == conversion["sourceIds"] and
                   all(any(x["state"] == "passive_only" for x in shared.active_policies(registry,sid,1))
                       for sid in conversion["sourceIds"]) and
                   all(not any(x["state"] == "passive_only" for x in shared.active_policies(registry,sid,1))
                       for sid in conversion["keepUnchanged"]),
                   "approved passive conversion policy changed")
    magnitudes = conversion["approvedMagnitudes"]
    shared.require(not conversion["balancePending"] and conversion["gameplayValidationPending"] and
                   magnitudes["256"]["accuracy"] == 2 and magnitudes["256"]["legacyAccuracy"] == 3 and
                   magnitudes["312"]["legacyRankBonusMultiplier"] == .6 and
                   magnitudes["312"]["criticalDamageFlat"] ==
                   [(3*x + 2)//5 for x in magnitudes["312"]["legacyCriticalDamageFlat"]] and
                   magnitudes["312"]["legacyCriticalDamageFlat"] ==
                   rogue["passiveTalentEffects"]["312"]["legacyToggleBaseline"]["criticalDamageFlat"] and
                   magnitudes["312"]["scope"] == "physical basic critical hits only" and
                   magnitudes["197"]["darkResistancePercent"] == [5,8] and
                   magnitudes["288"]["flatPDefRanks"] == [36.54,48.33,63.63,76.95] and
                   magnitudes["288"]["shieldBlockChanceMultiplier"] == 1.2 and
                   magnitudes["322"]["additionalShieldDefenseEndpoints"] == [178.4,224] and
                   not magnitudes["322"]["stacking"] and magnitudes["322"]["inheritsBasePassive"] == 288 and
                   all(magnitudes[str(sid)]["requiresTalent"] == (sid in conversion["selectedTalentIds"])
                       for sid in conversion["sourceIds"]),
                   "consolidated approved passive magnitudes changed")
    for sid in pair["sourceIds"]:
        effect = rogue["passiveTalentEffects"][str(sid)]
        shared.require(effect["approvedMagnitudeRef"] == pair["approvedMagnitudeRefs"][str(sid)] ==
                       f"global-design-rules.json#rules.passiveConversions.approvedMagnitudes.{sid}" and
                       effect["requiresTalent"] and effect["activationMp"] == effect["recurringMp"] == 0 and
                       effect["binding"] is None, "selected passive reference or gating changed")
    shared.require(proposal is None and progress["lastApprovedDecision"]["decision"] == 291,
                   "reviewed tier migration should not leave a stale proposal")
    active_source = {x["id"]: x for x in shared.read(root, "Reference/fighter/fighter-active-effects-source.json")}
    vengeance = active_source[368]
    ultimate = active_source[110]
    shared.require(any("pDefSpec" in e["attributes"] for e in vengeance["effects"]) and
                   any("pDefSpec" in e["attributes"] for e in ultimate["effects"]),
                   "defensive family evidence changed; review again")
    shared.require(any("Invincible" in e["attributes"] for e in active_source[442]["effects"]),
                   "Sonic Barrier evidence changed; review again")
    defense = [
        {"sourceId": 368, "state": "deferred_for_ultimate_review", "classIds": [90, 91],
         "classExcluded": 106, "decisions": [230, 252, 274],
         "evidence": "same defensive effect family as excluded Ultimate Defense in existing source evidence; distinct taunt also present",
         "recommendation": "approved deferral; preserve existing Human configuration provisionally"},
        {"sourceId": 442, "state": "deferred_for_ultimate_review", "classIds": [88], "decisions": [230, 274],
         "evidence": "temporary invincibility in existing effect evidence; not the same source identity as Ultimate Defense",
         "recommendation": "include in approved dedicated ultimate review; no automatic exclusion"},
        {"name": "Ultimate Escape", "state": "source_identity_unverified",
         "decisions": [230], "evidence": "not present by this name in pinned acquisition registry; do not infer identity"},
    ]
    return {
        "schemaVersion": 1,
        "status": "review docket; no new gameplay decisions or grants",
        "counts": {"classesWithPendingTalents": len(talent_reviews),
                   "pendingTalentIssues": sum(len(x["issues"]) for x in talent_reviews),
                   "rogueInputConflictGroups": len(rogue["controlConflicts"]),
                   "pendingTierMigrationReviews": len(migration["pendingReviews"]),
                   "approvedTierMigrationReviews": len(migration["approvedReviews"]),
                   "approvedEffectFamilyReviews": len(migration["additionalEffectFamilyReviews"]),
                   "pendingTierMigrationOfferReplacements": sum(x["replacedOfferCount"] for x in migration["pendingReviews"]),
                   "advancedDefensiveVariantReviews": len(defense)},
        "talentReviews": talent_reviews,
        "resolvedRangeReviews": [snipe],
        "rejectedTalentProposals": list(rejected.values()),
        "rogueInputConflicts": rogue["controlConflicts"],
        "resolvedRogueInputConflicts": rogue["resolvedControlConflicts"],
        "advancedDefensiveVariantReviews": defense,
        "deferredUltimateReview": ultimate_review,
        "approvedGlobalToggleTalentPlan": pair,
        "toggleConversionInventory": toggle_inventory,
        "approvedPassiveConversions": conversion,
        "approvedSelfBuffPolicy": rules["approvedSelfBuffPolicy"],
        "suspendedDecisionProposal": progress.get("suspendedDecisionProposal"),
        "pendingTierMigrationReviews": migration["pendingReviews"],
        "approvedTierMigrationReviews": migration["approvedReviews"],
        "approvedEffectFamilyReviews": migration["additionalEffectFamilyReviews"],
        "lastApprovedDecision": progress["lastApprovedDecision"],
        "ownerCorrections": progress.get("ownerCorrections", []),
        "nextDecisionProposal": proposal,
        "limitations": [
            "Candidate screening uses known passive type, source ancestry and reviewed weapon compatibility; source-only entries are separated from legacy passives. It is not exhaustive or approval.",
            "Names are a collision signal, not effect-family equivalence. Verify semantic overlap and class/weapon predicates individually.",
            "Generic replaced starter masteries are excluded from this screening only; no gameplay decision is changed.",
            "Explicitly rejected talent proposals are excluded only for the reviewed class; natural effects are not changed. Authored active specialization proposals require verified class binding and ancestry; proposals do not grant or tune skills.",
            "Approved migration overlays historical evidence; no playable export. Future unreviewed lineages still require review.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    report = compile_review(ROOT)
    data = shared.dump(report)
    if args.check:
        shared.require((ROOT / OUTPUT).read_text() == data, "review docket stale")
    else:
        (ROOT / OUTPUT).write_text(data)
    print(shared.dump(report["counts"]), end="")


if __name__ == "__main__":
    main()
