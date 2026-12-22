"""Generate the compatibility views for source-only class families."""
import argparse
import json
from pathlib import Path

from shared_registry import read, resolve

ROOT = Path(__file__).resolve().parents[2]
CONFIG = 'Shared/source-only-families.json'
SOURCE_TREE = 'Shared/resolved-source-trees.json'


def family_rows(class_ids, source, hierarchy, resolved, direct):
    classes = []
    skills = {}
    for cid in class_ids:
        classes.append({'id': cid, 'name': hierarchy['classes'][str(cid)]['name']})
        first_levels = {}
        for identity, rows in resolved[str(cid)]['skills'].items():
            sid = int(identity.split(':', 1)[0])
            first_levels.setdefault(sid, None)
            for owner, level, _ in rows:
                if owner == cid:
                    current = first_levels[sid]
                    first_levels[sid] = level if current is None else min(current, level)
        for sid, level in first_levels.items():
            row = skills.setdefault(sid, {'id': sid, 'name': source['skills'][str(sid)]['names'][0],
                                          'eligible': []})
            row['eligible'].append(cid)
            if direct:
                acquisitions = row.setdefault('direct', [])
                if level is not None:
                    acquisitions.append({'classId': cid, 'firstLevel': level})
    return {'classes': classes, 'skills': [skills[sid] for sid in sorted(skills)]}


def views(root=ROOT):
    source = read(root, 'Shared/source-acquisitions.json')
    hierarchy = read(root, 'Shared/class-hierarchy.json')
    resolved = resolve(source, hierarchy)
    families = read(root, CONFIG)
    for name, family in families.items():
        view = {'status': family['status'], 'source': SOURCE_TREE}
        if 'groups' in family:
            view['groups'] = {key: family_rows(ids, source, hierarchy, resolved, direct=False)
                              for key, ids in family['groups'].items()}
        else:
            view.update(family_rows(family['classIds'], source, hierarchy, resolved, direct=True))
        for key, value in family.items():
            if key not in ('status', 'groups', 'classIds'):
                view[key] = value
        yield root / f'Shared/{name}-design.json', view


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--write', action='store_true')
    args = parser.parse_args()
    for path, view in views():
        rendered = json.dumps(view, ensure_ascii=False, indent=2) + '\n'
        if args.write:
            path.write_text(rendered, encoding='utf-8')
        elif path.read_text(encoding='utf-8') != rendered:
            parser.error(f'Stale family view: {path.relative_to(ROOT)}')
    print('Source-only family views are current')


if __name__ == '__main__':
    main()
