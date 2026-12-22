"""Build a versioned, auditable design handoff for implementation consumers."""
import argparse
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator

from approval_clauses import load_clause_index, validate_clause_index
from design_query import class_query
from progression_timeline import progression_timeline
from skill_source import SkillSourceCatalog
from design_resolver import resolve_design
from source_records import validate_core_source_records

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = Path('docs/implementation/design-contract.json')
SCHEMA = Path('Shared/schemas/design-contract.schema.json')


def canonical_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def build_contract(root=ROOT):
    root = Path(root)
    design = resolve_design(root)
    clauses = load_clause_index(root)
    validate_clause_index(root, clauses)
    catalog = SkillSourceCatalog(root)
    audit = catalog.audit()
    if audit['status'] != 'ok':
        raise ValueError(f"Unresolved C6 source data: {audit['counts']}. Run skill_source.py audit.")
    fields = {}
    stages = {}
    # A target is stored once; projected fields contain only scoped clause IDs.
    authority = {clause['id']: {k: v for k, v in clause.items() if k != 'id'}
                 for clause in clauses['clauses']}
    resolved_count = 0
    mapped_count = 0
    unmapped_count = 0
    unmapped_by_type = {'natural': 0, 'slots': 0, 'talents': 0}
    for class_id in sorted(design['classes'], key=int):
        query = class_query(root, design, class_id, validated_clauses=clauses)
        mapped = query['provenance']['resolvedFieldClauseRefs']
        unmapped = query['provenance']['fieldCoverage']['unmappedFieldPointers']
        fields[class_id] = {
            'mapped': {path: [ref['id'] for ref in refs] for path, refs in mapped.items()},
            'unmapped': unmapped,
        }
        record = design['classes'][class_id]
        if record['reviewed']:
            # Export each milestone once. A class's ancestry orders the stages.
            timeline = progression_timeline(design, class_id)['stages']
            stage = timeline[-1]
            stages[class_id] = {key: stage[key] for key in (
                'reviewedClassMilestone', 'selectionTier', 'naturalAdded', 'naturalRemoved',
                'talentOffers', 'evolutions')}
            previous = design['classes'][str(timeline[-2]['classId'])] if len(timeline) > 1 else {}
            for op, owner in [('slotsAdded', record), ('slotsRemoved', previous)]:
                stages[class_id][op] = [f"/classes/{owner['id']}/slots/{owner['slots'].index(slot)}"
                                        for slot in stage[op]]
            stages[class_id]['unresolvedFields'] = unmapped
        resolved_count += query['provenance']['fieldCoverage']['resolvedFieldCount']
        mapped_count += len(mapped)
        unmapped_count += len(unmapped)
        for pointer in unmapped:
            if pointer.startswith('/natural/'):
                unmapped_by_type['natural'] += 1
            elif pointer.startswith('/slots/'):
                unmapped_by_type['slots'] += 1
            elif pointer.startswith(('/talents/', '/selectedPassiveTalents/')):
                unmapped_by_type['talents'] += 1
    summary = {
        'classes': len(design['classes']),
        'resolvedFields': resolved_count,
        'mappedFields': mapped_count,
        'unmappedFields': unmapped_count,
        'coveragePercent': round(mapped_count * 100 / resolved_count, 1) if resolved_count else 0,
        'unmappedByFieldType': unmapped_by_type,
    }
    design_hash = hashlib.sha256(canonical_json(design).encode('utf-8')).hexdigest()
    return {
        'schemaVersion': 2,
        'clauseIndex': authority,
        'sourceAudit': audit,
        'progressionStages': stages,
        'contractId': 'interlude-of-the-storm-design',
        'readiness': {
            'designResolution': 'resolved',
            'approvalProjection': 'partial' if summary['unmappedFields'] else 'complete',
            'implementationMapping': 'not_defined',
            'runtimeValidation': 'not_run',
            'runtimeExportable': False,
        },
        'designHashSha256': design_hash,
        'coverage': summary,
        'validatedSourceRecords': validate_core_source_records(root),
        'classFieldAuthority': fields,
        'blockers': [
            'Four Dark Fighter starter action identities remain unprojected because decision 239 leaves exact bindings subject to Human binding reconciliation.',
            'Runtime entity mappings and implementation behavior are outside this design repository.',
            'Runtime validation has not been performed by this design repository.',
        ],
        'canonicalInputs': [
            'Reference/interlude-c6/index.json', 'Reference/interlude-c6/skills/*.json',
            'Reference/fighter/*', 'Shared/source-acquisitions.json', 'Shared/class-hierarchy.json',
            'Shared/*-design.json', 'Shared/global-design-rules.json', 'Shared/fighter-composition.json',
            'Shared/skill-policy-overrides.json', 'Shared/fighter-reconciliation-rules.json',
            'Shared/source-only-families.json',
            'Shared/self-buff-policy.json', 'Shared/tattoo-catalog.json',
            'Shared/approval-clauses/*.json',
            'Shared/schemas/class-hierarchy.schema.json',
            'Shared/schemas/source-acquisitions.schema.json',
            'Shared/schemas/knight-design.schema.json',
            'Shared/schemas/fighter-reconciliation.schema.json', 'Shared/schemas/fighter-composition.schema.json',
            'Shared/schemas/elven-fighter-design.schema.json',
            'Shared/schemas/legacy-class-roster.schema.json',
            'Shared/schemas/*-design.schema.json',
            'Shared/schemas/global-design-rules.schema.json',
            'Shared/schemas/self-buff-policy.schema.json',
            'Shared/schemas/skill-policy-overrides.schema.json',
            'Shared/schemas/tattoo-catalog.schema.json',
            'HumanFighter/classes.json', 'DarkFighter/classes.json',
            'HumanFighter/skills.tsv', 'DarkFighter/skills.tsv', 'fighter-gear.tsv',
        ],
        'compatibilityPaths': [
            'HumanFighter/', 'DarkFighter/', 'fighter-gear.tsv', 'PROGRESSION-TABLE.md',
        ],
        'resolvedDesign': design,
    }


def render_contract(root=ROOT):
    document = build_contract(root)
    schema = json.loads((Path(root) / SCHEMA).read_text(encoding='utf-8'))
    Draft202012Validator(schema).validate(document)
    return json.dumps(document, ensure_ascii=False, indent=2) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--write', action='store_true')
    group.add_argument('--check', action='store_true')
    args = parser.parse_args()
    path = ROOT / OUTPUT
    rendered = render_contract()
    if args.write:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(rendered, encoding='utf-8')
        print(f'Wrote {OUTPUT}')
    elif not path.exists() or path.read_text(encoding='utf-8') != rendered:
        parser.error(f'{OUTPUT} is stale; run python3 tools/design/design_contract.py --write')
    else:
        contract = json.loads(rendered)
        print(json.dumps({
            'designHashSha256': contract['designHashSha256'],
            'classes': contract['coverage']['classes'],
            'resolvedFields': contract['coverage']['resolvedFields'],
            'mappedFields': contract['coverage']['mappedFields'],
            'runtimeExportable': contract['readiness']['runtimeExportable'],
        }))


if __name__ == '__main__':
    main()
