"""Generate a reverse map from approval clauses to affected resolved class fields."""
import argparse
from collections import defaultdict
import json
from pathlib import Path

from approval_clauses import load_clause_index
from design_query import class_query
from design_resolver import resolve_design

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = 'docs/maintenance/semantic-impact.json'


def render_report(root=ROOT):
    root = Path(root)
    design = resolve_design(root)
    index = load_clause_index(root)
    clauses = {clause['id']: clause for clause in index['clauses']}
    superseded_by = defaultdict(list)
    for clause in index['clauses']:
        for prior_id in clause['supersedes']:
            superseded_by[prior_id].append(clause['id'])
    affected = defaultdict(lambda: defaultdict(set))
    for class_key in design['classes']:
        query = class_query(root, design, int(class_key), validated_clauses=index)
        for pointer, refs in query['provenance']['resolvedFieldClauseRefs'].items():
            for ref in refs:
                affected[ref['id']][int(class_key)].add(pointer)

    entries = []
    for clause_id, clause in sorted(clauses.items(), key=lambda item: (item[1]['decision'], item[0])):
        classes = affected.get(clause_id, {})
        if classes:
            projection_status = 'projected'
        elif superseded_by.get(clause_id):
            projection_status = 'superseded'
        elif not clause['resolvedOutputs']:
            projection_status = 'policy_only'
        else:
            projection_status = 'not_projected'
        entries.append({
            'clauseId': clause_id,
            'decision': clause['decision'],
            'approvalKind': clause['approvalKind'],
            'targets': [
                {'path': target['path'], 'pointer': target['pointer'], 'fields': target['fields']}
                for target in clause['targets']
            ],
            'projectionStatus': projection_status,
            'supersededBy': sorted(superseded_by.get(clause_id, [])),
            'affectedClasses': [
                {'classId': class_id, 'resolvedFieldPointers': sorted(pointers)}
                for class_id, pointers in sorted(classes.items())
            ],
            **({'projectionNote': clause['projectionNote']} if 'projectionNote' in clause else {}),
        })
    report = {
        'schemaVersion': 1,
        'purpose': 'reverse_semantic_impact_map_for_approval_clause_projections',
        'meaning': 'Affected classes and fields are the class-query projections that matched a clause scope, source identity, and resolved output pointer. This map is navigational evidence, not a runtime dependency graph or proof that every target field authorizes every value.',
        'summary': {
            'clauses': len(entries),
            'projectedClauses': sum(entry['projectionStatus'] == 'projected' for entry in entries),
            'unprojectedClauses': sum(entry['projectionStatus'] == 'not_projected' for entry in entries),
            'policyOnlyClauses': sum(entry['projectionStatus'] == 'policy_only' for entry in entries),
            'supersededClauses': sum(entry['projectionStatus'] == 'superseded' for entry in entries),
            'affectedClasses': len({item['classId'] for entry in entries for item in entry['affectedClasses']}),
            'resolvedClassFieldLinks': sum(len(item['resolvedFieldPointers']) for entry in entries for item in entry['affectedClasses']),
        },
        'clauses': entries,
    }
    return json.dumps(report, ensure_ascii=False, indent=2) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--check', action='store_true')
    args = parser.parse_args()
    path = ROOT / OUTPUT
    rendered = render_report()
    if args.write:
        path.write_text(rendered, encoding='utf-8')
        print(f'Wrote {OUTPUT}')
        return
    if not path.exists() or path.read_text(encoding='utf-8') != rendered:
        parser.error(f'{OUTPUT} is stale; run python3 tools/design/semantic_impact.py --write')
    report = json.loads(rendered)
    print(json.dumps(report['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
