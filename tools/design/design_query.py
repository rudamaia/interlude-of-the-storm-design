"""Small non-wiki query consumer for resolved design records."""
import argparse
import json
from pathlib import Path

from approval_clauses import (load_clause_index, matching_clause_refs,
                               unprojected_clause_refs, validate_clause_index)
from design_resolver import read, resolve_design


def class_query(root, design, class_id, validated_clauses=None):
    """Return one resolved class with source locators and authority limits."""
    root = Path(root)
    cid = str(class_id)
    if validated_clauses is None:
        validated_clauses = load_clause_index(root)
        validate_clause_index(root, validated_clauses)
    if cid not in design['classes']:
        raise KeyError(f'Unknown class ID: {class_id}')
    resolved = design['classes'][cid]
    reviewed_path = None
    for path in ('HumanFighter/classes.json', 'DarkFighter/classes.json'):
        if any(str(record['id']) == cid for record in read(root, path)):
            reviewed_path = path
            break
    field_clause_refs = {}

    def add_field_refs(pointer, value):
        try:
            source_id = int(value)
        except (TypeError, ValueError):
            return
        refs = matching_clause_refs(root, int(cid), source_id, pointer, validated_clauses)
        if refs:
            field_clause_refs[pointer] = refs

    for index, source_id in enumerate(resolved.get('natural', [])):
        add_field_refs(f'/natural/{index}', source_id)
    for index, source_id in enumerate(resolved.get('talents', [])):
        add_field_refs(f'/talents/{index}', source_id)
    for index, slot in enumerate(resolved.get('slots', [])):
        if slot.get('id') is not None:
            add_field_refs(f'/slots/{index}/id', slot['id'])
    for index, source_id in enumerate(resolved.get('selectedPassiveTalents', [])):
        add_field_refs(f'/selectedPassiveTalents/{index}', source_id)
    for index, constraint in enumerate(resolved.get('selectionConstraints', [])):
        for source_index, source_id in enumerate(constraint.get('sourceSkillIds', [])):
            add_field_refs(f'/selectionConstraints/{index}/sourceSkillIds/{source_index}', source_id)
    return {
        'schemaVersion': 1,
        'classId': int(cid),
        'resolved': resolved,
        'provenance': {
            'identity': {
                'path': 'Shared/class-hierarchy.json',
                'jsonPointer': f'/classes/{cid}',
            },
            'sourceAcquisition': {
                'path': 'Shared/source-acquisitions.json',
                'jsonPointer': f'/classes/{cid}',
                'meaning': 'Original source evidence; it does not authorize a MOBA grant.',
            },
            'reviewedClassInput': reviewed_path,
            'resolvedFieldClauseRefs': field_clause_refs,
            'unprojectedApprovalClauses': unprojected_clause_refs(root, int(cid), design, validated_clauses),
            'limits': ('Clause refs are matched by class, source skill and declared resolved-output pointer. They remain navigational '
                       'evidence; mappings are explicit projections, not proof that every target field authorizes each value; '
                       'this query does not certify implementation readiness.'),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--class-id', type=int, required=True)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    design = resolve_design(args.root)
    try:
        result = class_query(args.root, design, args.class_id)
    except KeyError as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
