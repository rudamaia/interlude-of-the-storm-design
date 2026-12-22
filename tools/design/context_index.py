"""Deterministic navigation for design agents; never a grant/approval resolver.

The cache points to evidence, policy references and history. Matching an ID is
not evidence that a rule is current, approved, or applicable to a class.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = 'docs/maintenance/agent-index.json'
VERSION = 1
WARNING = ('Navigation only: source eligibility and references are not playable '
           'grants or approval. Check the linked rule, scope and decision evidence; '
           'decision numbers do not establish precedence.')
GENERATED_SHARED = {
    'resolved-source-trees.json', 'resolved-archetype-matrices.json',
    'registry-audit.json', 'fighter-reconciliation-audit.json',
    'fighter-review-docket.json', 'fighter-source-matrices.json',
    'mystic-specialist-source-matrices.json', 'rogue-source-matrix.json',
}
SKILL_SINGLE = {'skillId', 'sourceId', 'sourceSkillId', 'linkedActiveSourceId',
                'triggerSourceId', 'passive', 'provider'}
SKILL_LIST = {'skillIds', 'sourceIds', 'componentSourceIds', 'retireOfferIds',
              'retireLegacyIds', 'naturalIds', 'selectedTalentIds',
              'approvedConversionIds', 'unchangedIds', 'excludedSourceIds',
              'stacksWithProviderIds', 'thirdClassOnly', 'excludedNaturalIds', 'singleWeaponActions', 'sourceSkillIds'}
CLASS_SINGLE = {'classId', 'earlierClassId', 'retainedClassId', 'rootClassId',
                'sourceAcquiringClassId', 'classExcluded'}
CLASS_LIST = {'classIds', 'eligible', 'sourceEligibleClassIds', 'approvedClasses',
              'acquiringClassIds', 'reviewedClassIds', 'excludedClassIds',
              'eligibleRootClassIds', 'activeClassIds', 'sourceClassIds',
              'sourceAcquiringClassIds', 'approvedTalentClasses',
              'retireAtClassIds', 'dualArmorExceptionClassIds', 'eligibleClassIds'}
SKILL_MAPS = {'fallbacks', 'overrides', 'naturalDarkFighter'}
EXPLICIT_PATH = re.compile(
    r'(?:Shared|Reference|tools|docs|HumanFighter|DarkFighter|wiki|\.github)/'
    r'[A-Za-z0-9_./-]+\.(?:json|md|py|js|tsv|csv|xml|yml|html|css)')


def read_json(root, path):
    return json.loads((root / path).read_text(encoding='utf-8'))


def pointer_part(value):
    return str(value).replace('~', '~0').replace('/', '~1')


def is_id(value):
    return type(value) is int and value >= 0


def role(path):
    if path.startswith('Reference/') or path in (
            'Shared/source-acquisitions.json', 'Shared/class-hierarchy.json'):
        return 'source_evidence'
    if path in ('PROGRESSION-TABLE.md', 'docs/implementation/design-contract.json'):
        return 'generated_design_view'
    if path.startswith(('HumanFighter/', 'DarkFighter/')):
        return 'legacy_design_input'
    if path.startswith('Shared/'):
        return 'derived_audit' if Path(path).name in GENERATED_SHARED else 'design_reference'
    if path == 'docs/history/decisions.md':
        return 'decision_history'
    if path.startswith(('tools/', '.github/')):
        return 'tooling'
    if path.startswith('wiki/'):
        return 'presentation'
    return 'documentation'


def input_files(root):
    """Only repository design inputs; ignored builds/assets are not dependencies."""
    patterns = ('*.md', '*.tsv', 'Shared/*.json', 'Shared/**/*.json', 'HumanFighter/*', 'DarkFighter/*',
                'Reference/**/*.json', 'Reference/**/*.md', 'Reference/**/*.csv',
                'Reference/**/*.tsv', 'Reference/**/*.xml', 'docs/**/*.md',
                'docs/**/*.json', 'tools/design/*.py', 'tools/design/*.js',
                'tools/design/*.md', 'wiki/*.js', 'wiki/*.md', 'wiki/*.html',
                'wiki/*.css', '.github/workflows/*.yml')
    found = {p.relative_to(root).as_posix() for pattern in patterns
             for p in root.glob(pattern) if p.is_file()}
    return sorted(found - {OUTPUT})


def fingerprints(root):
    return {p: hashlib.sha256((root / p).read_bytes()).hexdigest()
            for p in input_files(root)}


def typed_references(data, prefix=''):
    """Conservative typed field adapters, not an arbitrary integer/name search.

    Unknown schemas are intentionally not guessed. A yielded reference says
    only that a typed field mentions that entity. SourceSkill rows, for example,
    can describe eligibility with no design approval at all.
    """
    if isinstance(data, dict):
        for key, value in data.items():
            p = prefix + '/' + pointer_part(key)
            if key in SKILL_SINGLE and is_id(value):
                yield 'skill', str(value), p
            elif key in CLASS_SINGLE and is_id(value):
                yield 'class', str(value), p
            elif key in SKILL_LIST and isinstance(value, list):
                for i, v in enumerate(value):
                    if is_id(v):
                        yield 'skill', str(v), p + '/' + str(i)
            elif key in CLASS_LIST and isinstance(value, list):
                for i, v in enumerate(value):
                    if is_id(v):
                        yield 'class', str(v), p + '/' + str(i)
            elif (key == 'decision' or key.endswith('Decision')) and is_id(value):
                yield 'decision', str(value), p
            elif (key == 'decisions' or key.endswith('Decisions')) and isinstance(value, list):
                for i, v in enumerate(value):
                    if is_id(v):
                        yield 'decision', str(v), p + '/' + str(i)
            # An unqualified id is accepted only in a declared skill collection.
            elif key == 'id' and is_id(value) and re.search(r'/(?:sourceSkills|skills)/\d+$', prefix):
                yield 'skill', str(value), p
            if key in SKILL_MAPS and isinstance(value, dict):
                for sid in value:
                    if sid.isdecimal():
                        yield 'skill', sid, p + '/' + pointer_part(sid)
            yield from typed_references(value, p)
    elif isinstance(data, list):
        for i, value in enumerate(data):
            yield from typed_references(value, prefix + '/' + str(i))


def decision_locations(text):
    """Locate historical entries, including ranges/addenda, without resolving them."""
    lines = text.splitlines()
    found = []
    for i, line in enumerate(lines, 1):
        match = re.match(r'^(\d+)\.\s', line)
        ids = [int(match.group(1))] if match else []
        kind = 'numbered_history_entry'
        if line.startswith('#'):
            kind = 'history_heading'
            match = re.search(r'\b[Dd]ecisions?\s+(\d+)(?:[–-](\d+))?', line)
            if match:
                first, last = int(match.group(1)), int(match.group(2) or match.group(1))
                if last < first or last - first > 1000:
                    raise ValueError('Invalid decision range at history line ' + str(i))
                ids = list(range(first, last + 1))
            else:
                match = re.match(r'^#+\s+(\d+)\s+[—–-]', line)
                if match:
                    ids = [int(match.group(1))]
                else:
                    match = re.search(r'\bPost-(\d+)\b', line)
                    if match:
                        ids = [int(match.group(1))]
                        kind = 'related_history_addendum'
        if ids:
            found.append((i, ids, line.lstrip('# ').strip()[:180], kind))
    for n, (line, ids, title, kind) in enumerate(found):
        end = found[n + 1][0] - 1 if n + 1 < len(found) else len(lines)
        for decision in ids:
            yield str(decision), {'line': line, 'endLine': end,
                                 'title': title, 'kind': kind}


def make_index(root=ROOT):
    digests = fingerprints(root)
    paths = list(digests)
    path_ids = {p: i for i, p in enumerate(paths)}
    skills, classes, decisions = {}, {}, {}
    index = {'schemaVersion': VERSION, 'purpose': 'navigation_cache_only',
             'warning': WARNING, 'referenceCoverage': 'Typed adapters only; unknown fields and prose may contain additional references.',
             'dependencyCoverage': 'Exact repository path literals only; dynamic and semantic dependencies require review.',
             'files': [[p, digests[p], role(p)] for p in paths],
             'skills': skills, 'classes': classes, 'decisions': decisions,
             'dependencies': []}

    def skill(sid):
        return skills.setdefault(str(sid), {'names': [], 'source': [], 'refs': []})

    def add_name(record, name):
        if name and name not in record['names']:
            record['names'].append(name)

    manifest = read_json(root, 'Reference/interlude-c6/index.json')
    manifest_files = {entry['path']: entry for entry in manifest['files']}
    if len(manifest_files) != len(manifest['files']):
        raise ValueError('Duplicate source shard in C6 manifest')
    extracted, seen_shards = 0, set()
    for path in paths:
        if path.startswith('Reference/interlude-c6/skills/') and path.endswith('.json'):
            payload = read_json(root, path)
            expected = manifest_files.get(path)
            if (expected is None or payload['sourceRevision'] != manifest['revision']
                    or payload['sourcePath'] != expected['source']
                    or len(payload['skills']) != expected['skillCount']):
                raise ValueError('C6 source shard provenance/count mismatch: ' + path)
            seen_shards.add(path)
            for i, row in enumerate(payload['skills']):
                rec = skill(row['id'])
                add_name(rec, row['name'])
                rec['source'].append([path_ids[path], '/skills/' + str(i)])
                extracted += 1
    if (extracted != manifest['skillRecords'] or seen_shards != set(manifest_files)
            or len(seen_shards) != manifest['sourceFiles']):
        raise ValueError('C6 extraction record count disagrees with source manifest')
    index['sourcePin'] = {'repository': manifest['sourceRepository'],
                          'revision': manifest['revision']}
    acquisitions = read_json(root, 'Shared/source-acquisitions.json')
    acq_id = path_ids['Shared/source-acquisitions.json']
    for sid, row in acquisitions['skills'].items():
        rec = skill(sid)
        for name in row['names']:
            add_name(rec, name)
        rec['acquisition'] = [acq_id, '/skills/' + pointer_part(sid)]
    hierarchy = read_json(root, 'Shared/class-hierarchy.json')['classes']
    hierarchy_id = path_ids['Shared/class-hierarchy.json']
    for cid, row in hierarchy.items():
        ancestry, current, seen = [], cid, set()
        while current is not None:
            if current in seen or current not in hierarchy:
                raise ValueError('Invalid source class ancestry for ' + cid)
            seen.add(current)
            ancestry.insert(0, int(current))
            parent = hierarchy[current]['parent']
            current = None if parent is None else str(parent)
        classes[cid] = {'name': row['name'], 'ancestry': ancestry,
                        'source': [hierarchy_id, '/classes/' + pointer_part(cid)],
                        'acquisition': [acq_id, '/classes/' + pointer_part(cid)],
                        'refs': []}
    for path in ('HumanFighter/classes.json', 'DarkFighter/classes.json'):
        for i, row in enumerate(read_json(root, path)):
            classes[str(row['id'])]['refs'].append([path_ids[path], '/' + str(i)])
    for path in paths:
        if not path.startswith('Shared/') or Path(path).name in GENERATED_SHARED:
            continue
        if path in ('Shared/source-acquisitions.json', 'Shared/class-hierarchy.json', 'Shared/tattoo-catalog.json'):
            continue
        data = read_json(root, path)
        # Elf classes use typed dictionary keys rather than classId fields.
        if path == 'Shared/elven-fighter-design.json':
            for cid in data['classes']:
                classes[cid]['refs'].append([path_ids[path], '/classes/' + pointer_part(cid)])
        if path == 'Shared/fighter-composition.json':
            for cid in data['rosterTemplates']:
                classes[cid]['refs'].append([path_ids[path], '/rosterTemplates/' + cid])
            for name, model in data['templates'].items():
                base = '/templates/' + pointer_part(name)
                for i, slot in enumerate(model.get('slots', [])):
                    skill(slot['id'])['refs'].append([path_ids[path], f'{base}/slots/{i}/id'])
                for i, sid in enumerate(model.get('natural', [])):
                    skill(sid)['refs'].append([path_ids[path], f'{base}/natural/{i}'])
            for name, ids in data['naturalGroups'].items():
                for i, sid in enumerate(ids):
                    skill(sid)['refs'].append([path_ids[path], f'/naturalGroups/{pointer_part(name)}/{i}'])
        class_paths = set()
        for namespace, entity_id, pointer in typed_references(data):
            if namespace == 'skill':
                if entity_id in skills:
                    skills[entity_id]['refs'].append([path_ids[path], pointer])
            elif namespace == 'class':
                # One discovery entry per class/file avoids thousands of repeated
                # source-eligibility rows. Query expands all typed matches there.
                if entity_id in classes and entity_id not in class_paths:
                    classes[entity_id]['refs'].append([path_ids[path], pointer])
                    class_paths.add(entity_id)
            else:
                decisions.setdefault(entity_id, {'history': [], 'refs': []})['refs'].append([path_ids[path], pointer])
    history = 'docs/history/decisions.md'
    for did, location in decision_locations((root / history).read_text(encoding='utf-8')):
        decisions.setdefault(did, {'history': [], 'refs': []})['history'].append(location)
    primary_history_ids = {did for did, rec in decisions.items() if rec['history']}
    # Some historical decision sections exist only in class/principle documents.
    # Preserve those exact locations without inventing a missing primary entry.
    for path in paths:
        if path.startswith('docs/design/') and path.endswith('.md'):
            for did, location in decision_locations((root / path).read_text(encoding='utf-8')):
                if did not in primary_history_ids and location['kind'] == 'history_heading':
                    decisions.setdefault(did, {'history': [], 'refs': []})['history'].append(
                        {**location, 'path': path, 'kind': 'supplementary_history_heading'})
    for path in paths:
        text = (root / path).read_text(encoding='utf-8')
        for target in sorted(set(EXPLICIT_PATH.findall(text))):
            if target in path_ids and target != path:
                index['dependencies'].append([path_ids[path], path_ids[target]])
    for rec in skills.values():
        rec['names'].sort()
        rec['refs'] = sorted(set(map(tuple, rec['refs'])))
    for bucket in (classes, decisions):
        for rec in bucket.values():
            rec['refs'] = sorted(set(map(tuple, rec['refs'])))
    index['counts'] = {'sourceSkillRecords': extracted, 'skillIdentities': len(skills),
                       'classes': len(classes), 'primaryHistoryDecisionIds': len(primary_history_ids),
                       'historyDecisionIds': sum(bool(d['history']) for d in decisions.values()),
                       'inputFiles': len(paths)}
    return index


def render(index):
    """One compact entity per line keeps generated diffs reviewable and small."""
    dump = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    lines = ['{']
    for pos, key in enumerate(sorted(index)):
        value = index[key]
        tail = ',' if pos < len(index) - 1 else ''
        if key in ('skills', 'classes', 'decisions'):
            lines.append('  ' + dump(key) + ':{')
            keys = sorted(value, key=lambda n: int(n))
            for i, entity_id in enumerate(keys):
                lines.append('    ' + dump(entity_id) + ':' + dump(value[entity_id]) + (',' if i < len(keys) - 1 else ''))
            lines.append('  }' + tail)
        elif key == 'files':
            lines.append('  "files":[')
            lines.extend('    ' + dump(v) + (',' if i < len(value) - 1 else '') for i, v in enumerate(value))
            lines.append('  ]' + tail)
        else:
            lines.append('  ' + dump(key) + ':' + dump(value) + tail)
    lines.append('}')
    return '\n'.join(lines) + '\n'


def load_fresh(root=ROOT):
    path = root / OUTPUT
    if not path.exists():
        raise ValueError('Agent index is missing; run python3 tools/design/context_index.py --write')
    index = read_json(root, OUTPUT)
    expected = {p: digest for p, digest, _ in index['files']}
    actual = fingerprints(root)
    changed = sorted(p for p in set(expected) | set(actual) if expected.get(p) != actual.get(p))
    if index.get('schemaVersion') != VERSION or changed:
        raise ValueError('Agent index is stale; regenerate with --write. Changed inputs: ' + ', '.join(changed[:12]))
    return index


def expand(index, loc):
    path, _, category = index['files'][loc[0]]
    return {'path': path, 'pointer': loc[1], 'role': category}


def bounded(items, limit):
    return {'items': items[:limit], 'total': len(items), 'omitted': max(0, len(items) - limit)}


def context(index, namespace, entity_id, limit=16):
    bucket = {'skill': 'skills', 'class': 'classes', 'decision': 'decisions'}[namespace]
    key = str(int(entity_id))
    if key not in index[bucket]:
        raise ValueError('No indexed ' + namespace + ' ID: ' + key + '; inspect source/history coverage before inferring absence')
    rec = index[bucket][key]
    out = {'entity': namespace + ':' + key, 'warning': WARNING,
           'referenceCoverage': index['referenceCoverage'],
           'references': bounded([expand(index, loc) for loc in rec['refs']], limit)}
    if namespace == 'skill':
        consumer_paths = sorted({expand(index, loc)['path'] for loc in rec['refs']})
        out.update(names=rec['names'], sourceEvidence=[expand(index, loc) for loc in rec['source']],
                   consumers=bounded(consumer_paths, limit),
                   sourcePin=index['sourcePin'], playableGrant='not_resolved_by_navigation')
        if 'acquisition' in rec:
            out['sourceAcquisitionIdentity'] = expand(index, rec['acquisition'])
        out['aliasWarning'] = 'Aliases are labels only; equal names do not merge distinct source IDs.'
    elif namespace == 'class':
        out.update(name=rec['name'], sourceAncestry=rec['ancestry'],
                   sourceEvidence=expand(index, rec['source']),
                   directSourceAcquisitions=expand(index, rec['acquisition']),
                   playableKit='not_resolved_by_navigation')
    else:
        out['history'] = bounded([{'path': 'docs/history/decisions.md', **loc}
                                   for loc in rec['history']], limit)
        out['approvalStatus'] = 'not_inferred_from_history_heading'
    return out


def impact(index, path, limit=16):
    paths = [item[0] for item in index['files']]
    if path not in paths:
        raise ValueError('Path is outside indexed design inputs: ' + path)
    target = paths.index(path)
    reverse = {}
    for consumer, dependency in index['dependencies']:
        reverse.setdefault(dependency, set()).add(consumer)
    direct = reverse.get(target, set())
    seen, queue = {target}, [target]
    while queue:
        for consumer in sorted(reverse.get(queue.pop(0), set())):
            if consumer not in seen:
                seen.add(consumer)
                queue.append(consumer)
    entities = []
    for namespace, bucket in (('skill', 'skills'), ('class', 'classes'), ('decision', 'decisions')):
        for entity_id, rec in index[bucket].items():
            locs = rec['refs'][:]
            if namespace == 'skill':
                locs += rec['source']
            elif namespace == 'class':
                locs += [rec['source']]
            if 'acquisition' in rec:
                locs += [rec['acquisition']]
            if any(loc[0] == target for loc in locs):
                entities.append(namespace + ':' + entity_id)
    return {'path': path, 'warning': WARNING, 'dependencyCoverage': index['dependencyCoverage'],
            'directConsumers': bounded(sorted(paths[i] for i in direct), limit),
            'transitiveConsumers': bounded(sorted(paths[i] for i in seen - {target}), limit),
            'mentionedEntities': bounded(entities, limit),
            'semanticImpact': 'not_proven_by_path_or_entity_matches',
            'requiredFollowup': 'Inspect matched consumers and applicable tests; this graph does not justify skipping the full design validation gate.'}


def main(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--write', action='store_true')
    action.add_argument('--check', action='store_true')
    action.add_argument('--skill', type=int)
    action.add_argument('--class', dest='class_id', type=int)
    action.add_argument('--decision', type=int)
    action.add_argument('--impact')
    parser.add_argument('--limit', type=int, default=16)
    args = parser.parse_args(argv)
    if not 1 <= args.limit <= 100:
        parser.error('--limit must be between 1 and 100')
    try:
        if args.write or args.check:
            index = make_index(root)
            content = render(index)
            json.loads(content)
            if args.write:
                destination = root / OUTPUT
                destination.parent.mkdir(parents=True, exist_ok=True)
                temporary = destination.with_suffix('.json.tmp')
                temporary.write_text(content, encoding='utf-8')
                temporary.replace(destination)
                print('Wrote ' + OUTPUT + ' (' + str(len(content.encode('utf-8'))) + ' bytes)')
            else:
                if not (root / OUTPUT).exists() or (root / OUTPUT).read_text(encoding='utf-8') != content:
                    raise ValueError('Agent index differs from current inputs; run python3 tools/design/context_index.py --write')
                print('Agent index is current: ' + json.dumps(index['counts'], sort_keys=True))
            return 0
        index = load_fresh(root)
        if args.impact:
            result = impact(index, args.impact, args.limit)
        else:
            namespace, entity_id = next((n, v) for n, v in (
                ('skill', args.skill), ('class', args.class_id), ('decision', args.decision)) if v is not None)
            result = context(index, namespace, entity_id, args.limit)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (ValueError, KeyError, OSError) as exc:
        print('context-index: ' + str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
