"""Generate a per-class map of resolved fields with clause projections."""
import argparse
from collections import Counter
import json
from pathlib import Path

from approval_clauses import load_clause_index
from design_query import class_query
from design_resolver import resolve_design

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = 'docs/maintenance/approval-coverage.json'


def render_report(root=ROOT):
    root = Path(root)
    design = resolve_design(root)
    clauses = load_clause_index(root)
    classes = []
    resolved_classes = design['classes']
    for class_id, resolved in design['classes'].items():
        coverage = class_query(root, design, class_id, validated_clauses=clauses)['provenance']['fieldCoverage']
        classes.append({
            'classId': int(class_id),
            'className': resolved['name'],
            'resolvedFieldCount': coverage['resolvedFieldCount'],
            'mappedFieldCount': coverage['mappedFieldCount'],
            'unmappedFieldPointers': coverage['unmappedFieldPointers'],
        })
    total = sum(item['resolvedFieldCount'] for item in classes)
    mapped = sum(item['mappedFieldCount'] for item in classes)
    unmapped_by_field_type = Counter(
        pointer.strip('/').split('/')[0]
        for item in classes for pointer in item['unmappedFieldPointers']
    )
    report = {
        'schemaVersion': 1,
        'purpose': 'approval_clause_projection_coverage_not_approval_status',
        'meaning': 'A mapped field has at least one explicit clause projection. An unmapped field has no migrated clause projection; this does not infer approval, rejection or pending status.',
        'summary': {
            'classes': len(classes),
            'resolvedFields': total,
            'mappedFields': mapped,
            'unmappedFields': total - mapped,
            'coveragePercent': round(100 * mapped / total, 1) if total else 0.0,
            'unmappedByFieldType': dict(sorted(unmapped_by_field_type.items())),
        },
        'explicitUnmappedAuthority': [
            {
                'classId': 31,
                'decision': 239,
                'status': 'exact_binding_reconciliation_pending',
                'meaning': 'Decision 239 lists the Dark Fighter starter actions and proposes Q/W/E/D bindings, but explicitly leaves the exact bindings subject to Human binding reconciliation.',
                'fields': [
                    {
                        'pointer': pointer,
                        'sourceSkillId': int(resolved_classes['31']['slots'][int(pointer.split('/')[2])]['id']),
                    }
                    for pointer in next(item['unmappedFieldPointers'] for item in classes if item['classId'] == 31)
                    if pointer.startswith('/slots/')
                ],
            }
        ],
        'classesById': sorted(classes, key=lambda item: item['classId']),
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
        parser.error(f'{OUTPUT} is stale; run python3 tools/design/approval_coverage.py --write')
    report = json.loads(rendered)
    print(json.dumps(report['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
