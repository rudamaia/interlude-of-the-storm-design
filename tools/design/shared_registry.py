"""Decision 256: validate Shared source references and audit legacy roster records.

This is a design migration tool, not a gameplay or skill-grant generator.
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AUDIT = Path("Shared/registry-audit.json")
ROSTERS = ("HumanFighter/classes.json", "DarkFighter/classes.json")


def read(root, path):
    return json.loads((root / path).read_text(encoding="utf-8"))


def dump(data):
    return json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ancestry(classes, cid):
    chain = []
    while cid is not None:
        key = str(cid)
        require(key in classes, f"unknown parent/class: {key}")
        require(cid not in chain, f"ancestry cycle: {key}")
        chain.append(cid)
        cid = classes[key]["parent"]
    return list(reversed(chain))


def resolve(source, hierarchy):
    classes = hierarchy["classes"]
    require(set(classes) == set(source["classes"]), "class coverage differs")
    require(source["columns"] == ["skillId", "rank", "sourceLevel", "sp"], "source columns changed")
    require(all(str(x["id"]) == k for k, x in classes.items()), "class ID/key mismatch")
    for cid, rows in source["classes"].items():
        for row in rows:
            require(len(row) == 4 and all(type(x) is int for x in row), f"invalid source row: {cid}: {row}")
            sid, rank, level, sp = row
            require(str(sid) in source["skills"], f"unknown source skill: {sid}")
            require(rank > 0 and level > 0 and sp >= 0, f"invalid source acquisition: {row}")
    result = {}
    for key in classes:
        chain = ancestry(classes, int(key))
        skills = defaultdict(list)
        for cid in chain:
            for sid, rank, level, sp in source["classes"][str(cid)]:
                entry = [cid, level, sp]
                if entry not in skills[f"{sid}:{rank}"]:
                    skills[f"{sid}:{rank}"].append(entry)
        result[key] = {"chain": chain, "skills": dict(skills)}
    return result


def validate_policies(root, policies, source, hierarchy):
    require(policies["schemaVersion"] == 1, "unsupported policy schema")
    allowed = {"excluded", "natural_only", "approved_policy_reference", "passive_only"}
    for sid, rules in policies["overrides"].items():
        require(sid in source["skills"], f"unknown policy skill {sid}")
        for rule in rules:
            require(rule["state"] in allowed, f"unknown policy state: {sid}")
            scope = rule["scope"]
            require(scope == "global" or (isinstance(scope, list) and scope and
                    all(str(c) in hierarchy["classes"] for c in scope)), f"invalid scope: {sid}")
            require(rule["decisions"] and all(type(d) is int and d > 0 for d in rule["decisions"]),
                    f"missing decision reference: {sid}")
            file, key = rule["ref"].split("#", 1)
            require("/" not in file and file.endswith(".json"), f"invalid reference: {sid}")
            target = read(root, Path("Shared") / file)
            try:
                for part in key.split("."):
                    target = target[part]
            except (KeyError, TypeError) as exc:
                raise ValueError(f"broken policy reference: {sid}: {rule['ref']}") from exc


def make_registry(source, policies):
    return {
        "status": "source identity plus explicit approved policy references; no playable grants",
        "skills": {
            sid: {"sourceRef": f"source-acquisitions.json#skills.{sid}",
                  "policies": policies["overrides"].get(sid, [])}
            for sid in sorted(source["skills"], key=int)
        },
    }


def name_collisions(source):
    names = defaultdict(set)
    for sid, skill in source["skills"].items():
        for name in skill["names"]:
            names[name.casefold()].add(int(sid))
    return [{"nameKey": k, "ids": sorted(v)} for k, v in sorted(names.items()) if len(v) > 1]


def active_policies(registry, sid, cid):
    return [r for r in registry["skills"].get(str(sid), {}).get("policies", [])
            if r["scope"] == "global" or cid in r["scope"]]


def audit_rosters(rosters, registry, source, resolved):
    findings = []
    for roster_path, rows in rosters.items():
        by_id = {x["id"]: x for x in rows}
        require(len(rows) == len(by_id), f"duplicate class IDs: {roster_path}")
        for row in rows:
            cid = row["id"]
            require(str(cid) in resolved, f"unknown roster class {cid}")
            chain = resolved[str(cid)]["chain"]
            require(row["parent"] == (chain[-2] if len(chain) > 1 else -1), f"legacy parent differs: {cid}")
            eligible = {int(k.split(":")[0]) for k in resolved[str(cid)]["skills"]}
            def add(kind, sid, **fields):
                names = source["skills"].get(str(sid), {}).get("names", [])
                findings.append(dict(kind=kind, roster=roster_path, classId=cid,
                                     skillId=sid, names=names, **fields))
            for role, ids in (("active", [x["id"] for x in row["skills"]]),
                              ("passive", row["passives"]), ("talent", row["talents"])):
                for sid in sorted(set(ids)):
                    if str(sid) not in registry["skills"]:
                        add("unknown_source_id", sid, role=role)
                    elif sid not in eligible:
                        add("outside_source_ancestry_review", sid, role=role)
                    for policy in active_policies(registry, sid, cid):
                        if policy["state"] == "excluded" or (policy["state"] == "natural_only" and role == "talent") or (policy["state"] == "passive_only" and role == "active"):
                            add("legacy_policy_conflict", sid, role=role, decisions=policy["decisions"])
            for sid in sorted(set(row["talents"])):
                for earlier in chain[:-1]:
                    if earlier in by_id and sid in by_id[earlier]["talents"]:
                        add("repeated_legacy_talent_id", sid, earlierClassId=earlier, decision=234)
    return findings


def compile_design(root):
    source = read(root, "Shared/source-acquisitions.json")
    hierarchy = read(root, "Shared/class-hierarchy.json")
    resolved = resolve(source, hierarchy)
    existing = read(root, "Shared/resolved-source-trees.json")
    require(existing["valueColumns"] == ["acquiringClassId", "sourceLevel", "sp"], "resolved columns changed")
    require(resolved == existing["classes"], "stored resolved source trees differ from recomputed ancestry")
    policies = read(root, "Shared/skill-policy-overrides.json")
    validate_policies(root, policies, source, hierarchy)
    registry = make_registry(source, policies)
    rosters = {path: read(root, path) for path in ROSTERS}
    collisions = name_collisions(source)
    findings = audit_rosters(rosters, registry, source, resolved)
    counts = defaultdict(int)
    for f in findings:
        counts[f["kind"]] += 1
    report = {
        "schemaVersion": 1,
        "status": "legacy migration audit, not playable authority or automatic corrections",
        "counts": {
            "sourceClasses": len(resolved),
            "sourceSkillIds": len(registry["skills"]),
            "directSourceRows": sum(map(len, source["classes"].values())),
            "resolvedClassSkillRanks": sum(len(c["skills"]) for c in resolved.values()),
            "skillsWithPolicyReferences": len(policies["overrides"]),
            "legacyClassesAudited": sum(map(len, rosters.values())),
            "sameNameDistinctIdGroups": len(collisions),
            "findingsByKind": dict(counts),
        },
        "sameNameDistinctIdGroups": collisions,
        "findings": findings,
        "limitations": [
            "Legacy rows are not approved final grants. Outside-source records may be intentional adaptations.",
            "Repeated identical IDs flag candidates; different IDs may still share an effect family (decision 234).",
            "The policy index is partial; no inference about unspecified skills, overrides or numeric balance.",
            "No runtime or asset generation. Class-level decisions must be reviewed before playable export.",
        ],
    }
    return registry, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check", action="store_true", help="verify committed audit is current")
    modes.add_argument("--registry", action="store_true", help="print canonical identity index (no gameplay grants)")
    args = parser.parse_args()
    registry, report = compile_design(ROOT)
    if args.registry:
        print(dump(registry), end="")
        return
    data = dump(report)
    if args.check:
        require((ROOT / AUDIT).read_text(encoding="utf-8") == data, "registry audit is stale")
    else:
        (ROOT / AUDIT).write_text(data, encoding="utf-8")
    print(json.dumps(report["counts"], sort_keys=True))


if __name__ == "__main__":
    main()
