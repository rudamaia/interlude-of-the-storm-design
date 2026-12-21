"""Audit registered talent effect families without inferring families from a shared stat."""
import argparse
import json
from collections import defaultdict
from pathlib import Path

from design_resolver import read, resolve_design

ROOT = Path(__file__).resolve().parents[2]


def _walk(value, pointer=''):
    if isinstance(value, dict):
        if isinstance(value.get('sourceId'), int) and isinstance(value.get('approvedTalentOffers'), list):
            yield pointer, value
        for key, child in value.items():
            yield from _walk(child, pointer + '/' + str(key).replace('~', '~0').replace('/', '~1'))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from _walk(child, pointer + '/' + str(index))


def audit(root=ROOT):
    root = Path(root)
    design = resolve_design(root)
    global_rules = read(root, 'Shared/global-design-rules.json')['rules']['talentUniqueness']
    registered = global_rules['selectedEffectFamilies']
    specs = []
    by_stat = defaultdict(list)
    for path in sorted((root / 'Shared').glob('*.json')):
        document = json.loads(path.read_text(encoding='utf-8'))
        for pointer, record in _walk(document):
            offers = record.get('approvedTalentOffers', [])
            class_ids = sorted({offer['classId'] for offer in offers
                                if isinstance(offer, dict) and isinstance(offer.get('classId'), int)})
            row = {
                'ref': f'{path.relative_to(root)}#{pointer}',
                'sourceId': record['sourceId'],
                'name': design['skills'].get(str(record['sourceId']), {}).get('name', record.get('name')),
                'stat': record.get('stat'),
                'approvedClassIds': class_ids,
                'historicalOffers': record.get('historicalTalentOffers', []),
            }
            specs.append(row)
            if row['stat'] and class_ids:
                by_stat[row['stat']].append(row)

    pairs = []
    for stat, rows in sorted(by_stat.items()):
        for index, left in enumerate(rows):
            for right in rows[index + 1:]:
                left_id, right_id = left['sourceId'], right['sourceId']
                overlap_classes = []
                for class_id, class_record in design['classes'].items():
                    available = {source_id for ancestor in class_record.get('ancestry', [class_id])
                                 for source_id in design['classes'][str(ancestor)].get('talents', [])}
                    if str(left_id) in available and str(right_id) in available:
                        overlap_classes.append(int(class_id))
                family = next((name for name, ids in registered.items()
                               if left_id in ids and right_id in ids), None)
                pairs.append({
                    'sourceIds': [left_id, right_id],
                    'stat': stat,
                    'registeredEffectFamily': family,
                    'overlappingPlayableClassIds': sorted(overlap_classes),
                    'interpretation': ('registered_family' if family else
                                       'same_stat_candidate_only; family_not_inferred'),
                })
    return {
        'schemaVersion': 1,
        'registeredEffectFamilies': registered,
        'specializations': specs,
        'sameStatCandidatePairs': pairs,
        'limitations': [
            'A shared stat is not proof of a shared effect family.',
            'This audit finds current authored specializations and offers; it does not certify undocumented future effects.',
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    print(json.dumps(audit(args.root), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
