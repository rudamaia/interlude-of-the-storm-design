"""Small non-wiki query consumer for resolved design records."""
import argparse
import json
from pathlib import Path

from design_resolver import read, resolve_design


def class_query(root, design, class_id):
    """Return one resolved class with source locators and authority limits."""
    root = Path(root)
    cid = str(class_id)
    if cid not in design['classes']:
        raise KeyError(f'Unknown class ID: {class_id}')
    resolved = design['classes'][cid]
    reviewed_path = None
    for path in ('HumanFighter/classes.json', 'DarkFighter/classes.json'):
        if any(str(record['id']) == cid for record in read(root, path)):
            reviewed_path = path
            break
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
            'limits': ('Record-level locators only. This query does not resolve field-level '
                       'approval clauses or certify implementation readiness.'),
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
