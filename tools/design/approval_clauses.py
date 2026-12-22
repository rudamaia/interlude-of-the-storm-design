"""Validate the migrated field-scoped approval clause index."""
import argparse
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
CLAUSE_DIR = 'Shared/approval-clauses'
CLAUSE_SCHEMA = 'Shared/approval-clauses/schema.json'


def validate_clause_file(document, schema, source='<memory>'):
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(document),
                    key=lambda error: (tuple(str(part) for part in error.absolute_path), error.message))
    if errors:
        details = '; '.join(
            f"{source}#{'/' + '/'.join(map(str, error.absolute_path)) if error.absolute_path else '/'}: {error.message}"
            for error in errors
        )
        raise ValueError(f'Approval clause schema validation failed: {details}')


def pointer_get(value, pointer):
    if pointer == '':
        return value
    if not pointer.startswith('/'):
        raise ValueError(f'Invalid JSON Pointer: {pointer}')
    current = value
    for raw in pointer[1:].split('/'):
        if re.search(r'~(?![01])', raw):
            raise ValueError(f'Invalid JSON Pointer escape: {pointer}')
        part = raw.replace('~1', '/').replace('~0', '~')
        if isinstance(current, list):
            if not part.isdecimal() or (part.startswith('0') and part != '0'):
                raise KeyError(pointer)
            current = current[int(part)]
        else:
            current = current[part]
    return current


def _scope_ids(root, scope, dimension):
    direct = scope.get(dimension)
    ref = scope.get(dimension + 'Ref')
    if direct is not None and ref is not None:
        raise ValueError(f'Scope cannot define both {dimension} and {dimension}Ref')
    if ref is None:
        return None if direct is None else set(direct)
    referenced = json.loads((root / ref['path']).read_text(encoding='utf-8'))
    values = pointer_get(referenced, ref['pointer'])
    if dimension == 'classIds' and isinstance(values, dict):
        if any(not str(value).isdecimal() for value in values):
            raise ValueError(f'classIds reference has non-numeric keys: {ref}')
        return {int(value) for value in values}
    if not isinstance(values, list) or any(type(value) is not int for value in values):
        raise ValueError(f'{dimension} reference must resolve to an integer list: {ref}')
    return set(values)


def _scopes_overlap(left, right):
    # Any explicit disjoint identity axis proves no semantic overlap.
    for dimension in ('classIds', 'sourceSkillIds', 'designTalentIds'):
        a, b = left.get(dimension), right.get(dimension)
        if a is not None and b is not None and not (a & b):
            return False
    return True


def _fields_overlap(left, right):
    for a in left:
        for b in right:
            if a == b or a.startswith(b.rstrip('/') + '/') or b.startswith(a.rstrip('/') + '/'):
                return True
    return False


def load_clause_index(root=ROOT):
    root = Path(root)
    schema = json.loads((root / CLAUSE_SCHEMA).read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    files = sorted((root / CLAUSE_DIR).glob('*.json'))
    if not files:
        raise ValueError(f'No clause files found under {CLAUSE_DIR}')
    clauses = []
    for path in files:
        if path.name == Path(CLAUSE_SCHEMA).name:
            continue
        document = json.loads(path.read_text(encoding='utf-8'))
        validate_clause_file(document, schema, path.relative_to(root).as_posix())
        for clause in document['clauses']:
            for output in clause['resolvedOutputs']:
                if output.pop('sourceSkillIdsFromScope', False):
                    ids = clause['scope'].get('sourceSkillIds')
                    if not ids:
                        raise ValueError(f"{clause['id']}: output reference needs explicit scope.sourceSkillIds")
                    output['sourceSkillIds'] = list(ids)
            clauses.append(clause)
    return {'schemaVersion': 1, 'clauses': clauses}


def validate_clause_index(root=ROOT, document=None):
    root = Path(root)
    if document is None:
        document = load_clause_index(root)
    errors = []
    if document.get('schemaVersion') != 1:
        errors.append('schemaVersion must be 1')
    clauses = document.get('clauses')
    if not isinstance(clauses, list):
        raise ValueError('clauses must be a list')
    history = (root / 'docs/history/decisions.md').read_text(encoding='utf-8')
    headings = {}
    for line in history.splitlines():
        legacy_numbered = re.match(r'^(\d+)\.\s+(.+)$', line)
        if legacy_numbered:
            headings.setdefault(int(legacy_numbered.group(1)), []).append(line)
            continue
        match = re.match(r'^### Decision (\d+) — (.+)$', line)
        if match:
            headings.setdefault(int(match.group(1)), []).append(line[4:])
            continue
        match = re.match(r'^### Owner correction associated with decision (\d+) — (.+)$', line)
        if match:
            headings.setdefault(int(match.group(1)), []).append(line[4:])
            continue
        match = re.match(r'^## (\d+) — (.+)$', line)
        if match:
            headings.setdefault(int(match.group(1)), []).append(match.group(0)[3:])
    seen = set()
    flattened = []
    for clause in clauses:
        cid = clause.get('id')
        decision = clause.get('decision')
        if not isinstance(cid, str) or not cid or cid in seen:
            errors.append(f'missing or duplicate clause id: {cid}')
            continue
        seen.add(cid)
        if type(decision) is not int or not clause.get('historyHeading'):
            errors.append(f'{cid}: missing decision or history heading')
        elif clause['historyHeading'] not in headings.get(decision, []):
            errors.append(f'{cid}: history heading does not match decision {decision}')
        kind = clause.get('approvalKind')
        if kind not in {'owner_approved', 'owner_correction', 'owner_directed',
                        'owner_directed_delegated', 'owner_delegated'}:
            errors.append(f'{cid}: unsupported approvalKind')
        elif kind == 'owner_correction' and not re.search(r'owner correction', clause.get('historyHeading', ''), re.I):
            errors.append(f'{cid}: owner_correction does not match the history heading')
        elif kind == 'owner_directed' and not re.search(
                re.escape(clause.get('historyHeading', '')) + r'\nOwner directs\b', history):
            errors.append(f'{cid}: owner_directed does not match the decision evidence')
        elif kind == 'owner_directed_delegated' and not re.search(r'owner-directed.*delegated', clause.get('historyHeading', ''), re.I):
            errors.append(f'{cid}: owner_directed_delegated does not match the history heading')
        elif kind == 'owner_approved' and not (
                re.search(r'owner[- ]approved|owner approved', clause.get('historyHeading', ''), re.I)
                or (clause.get('historyHeading', '').startswith(f'{decision}. ')
                    and any(line.startswith('Status: approved unless marked proposed/pending')
                            for line in history.splitlines()[:3])
                    and not re.search(r'\bproposed\b', clause.get('historyHeading', ''), re.I))):
            errors.append(f'{cid}: owner_approved does not match the history heading')
        elif kind == 'owner_delegated' and not (
                re.search(r'owner[- ]delegated|owner delegated', clause.get('historyHeading', ''), re.I)
                or (clause.get('historyHeading', '').startswith(f'{decision}. ')
                    and '(delegated)' in clause.get('historyHeading', '').lower()
                    and any(line.startswith('Status: approved unless marked proposed/pending')
                            for line in history.splitlines()[:3]))):
            errors.append(f'{cid}: owner_delegated does not match the history heading')
        scope = clause.get('scope', {})
        try:
            class_ids = _scope_ids(root, scope, 'classIds')
            skill_ids = _scope_ids(root, scope, 'sourceSkillIds')
            design_talent_ids = _scope_ids(root, scope, 'designTalentIds')
        except (KeyError, ValueError, TypeError) as error:
            errors.append(f'{cid}: invalid scope: {error}')
            class_ids, skill_ids, design_talent_ids = None, None, None
        outputs = clause.get('resolvedOutputs')
        if not isinstance(outputs, list):
            errors.append(f'{cid}: resolvedOutputs must be an explicit list')
            outputs = []
        if not outputs and not isinstance(clause.get('projectionNote'), str):
            errors.append(f'{cid}: an unprojected clause needs a projectionNote')
        allowed_output_patterns = {'/natural/*', '/talents/*', '/talentOffers/*/sourceSkillId', '/selectedPassiveTalents/*', '/armor/*',
                                   '/slots/*/id', '/slots/*/sequenceIds/*',
                                   '/slotInteractions/*/cooldownPolicy',
                                   '/selectionConstraints/*/sourceSkillIds/*',
                                   '/buildEffects/*/sourceSkillIds/*'}
        for output in outputs:
            if not isinstance(output, dict) or output.get('pointerPattern') not in allowed_output_patterns:
                errors.append(f'{cid}: unsupported resolved output mapping: {output}')
                continue
            mapped_ids = output.get('sourceSkillIds')
            mapped_design_ids = output.get('designTalentIds')
            if output.get('entityType') == 'resolved-class-field':
                if mapped_ids not in (None, []) or mapped_design_ids not in (None, []) or class_ids is None:
                    errors.append(f'{cid}: resolved-class-field mapping needs class scope and no sourceSkillIds')
            elif output.get('entityType') == 'design-talent':
                if mapped_ids not in (None, []) or not isinstance(mapped_design_ids, list) or not mapped_design_ids:
                    errors.append(f'{cid}: design-talent mapping needs designTalentIds and no sourceSkillIds')
                elif design_talent_ids is not None and not set(mapped_design_ids).issubset(design_talent_ids):
                    errors.append(f'{cid}: output designTalentIds exceed clause scope')
            elif not isinstance(mapped_ids, list) or not mapped_ids or any(type(x) is not int for x in mapped_ids):
                errors.append(f'{cid}: output mapping needs integer sourceSkillIds')
            elif skill_ids is not None and not set(mapped_ids).issubset(skill_ids):
                errors.append(f'{cid}: output mapping sourceSkillIds exceed clause scope')
        targets = clause.get('targets')
        if not isinstance(targets, list) or not targets:
            errors.append(f'{cid}: at least one target is required')
            continue
        for target in targets:
            try:
                data = json.loads((root / target['path']).read_text(encoding='utf-8'))
                record = pointer_get(data, target['pointer'])
                if not isinstance(record, (dict, list)):
                    raise ValueError('target pointer must resolve to an object or array')
                fields = target['fields']
                if not isinstance(fields, list) or not fields:
                    raise ValueError('target needs a non-empty fields list')
                for field in fields:
                    pointer_get(record, field)
                flattened.append((cid, target['path'], target['pointer'], fields,
                                  {'classIds': class_ids, 'sourceSkillIds': skill_ids,
                                   'designTalentIds': design_talent_ids},
                                  set(clause.get('supersedes', []))))
            except (KeyError, ValueError, TypeError) as error:
                errors.append(f'{cid}: invalid target {target}: {error}')
    for i, left in enumerate(flattened):
        for right in flattened[i + 1:]:
            if left[0] == right[0] or (left[1:3] != right[1:3]):
                continue
            if not _scopes_overlap(left[4], right[4]) or not _fields_overlap(left[3], right[3]):
                continue
            if right[0] not in left[5] and left[0] not in right[5]:
                errors.append(f'conflicting clauses {left[0]} and {right[0]} overlap at {left[1]}#{left[2]}')
    known_ids = {clause.get('id') for clause in clauses}
    for clause in clauses:
        unknown = set(clause.get('supersedes', [])) - known_ids
        if unknown:
            errors.append(f"{clause.get('id')}: unknown superseded clause IDs: {sorted(unknown)}")
    if errors:
        raise ValueError('\n'.join(errors))
    return {'clauses': len(clauses), 'targets': len(flattened), 'validatedDecisions': sorted({c['decision'] for c in clauses})}




def _pointer_pattern_matches(pattern, pointer):
    parts = pattern.strip('/').split('/')
    actual = pointer.strip('/').split('/')
    return len(parts) == len(actual) and all(expected == '*' or expected == value
                                               for expected, value in zip(parts, actual))


def unprojected_clause_refs(root, class_id, design, document=None):
    """List applicable clauses whose authority has no resolved field mapping yet."""
    root = Path(root)
    if document is None:
        document = load_clause_index(root)
        validate_clause_index(root, document)
    cid = str(class_id)
    resolved_class = design['classes'][cid]
    acquired_ids = set()
    acquired_design_ids = set()
    for ancestor_id in resolved_class.get('ancestry', [cid]):
        ancestor = design['classes'].get(str(ancestor_id), {})
        for key in ('natural', 'talents', 'selectedPassiveTalents'):
            acquired_ids.update(int(value) for value in ancestor.get(key, []) if str(value).isdigit())
            acquired_design_ids.update(value for value in ancestor.get(key, [])
                                       if isinstance(value, str) and value.startswith('talent:'))
        for slot in ancestor.get('slots', []):
            for key in ('id', 'talent'):
                if str(slot.get(key, '')).isdigit():
                    acquired_ids.add(int(slot[key]))
    matches = []
    for clause in document['clauses']:
        if clause.get('resolvedOutputs'):
            continue
        scope = clause.get('scope', {})
        class_ids = _scope_ids(root, scope, 'classIds')
        skill_ids = _scope_ids(root, scope, 'sourceSkillIds')
        design_talent_ids = _scope_ids(root, scope, 'designTalentIds')
        if class_ids is None or int(cid) not in class_ids:
            continue
        if skill_ids is not None and not acquired_ids.intersection(skill_ids):
            continue
        if design_talent_ids is not None and not acquired_design_ids.intersection(design_talent_ids):
            continue
        matches.append({
            'id': clause['id'], 'decision': clause['decision'],
            'approvalKind': clause['approvalKind'],
            'sourceSkillIds': sorted(skill_ids or []),
            'designTalentIds': sorted(design_talent_ids or []),
            'targets': [{'path': target['path'], 'pointer': target['pointer'],
                         'fields': target['fields']} for target in clause['targets']],
            'projectionNote': clause['projectionNote'],
        })
    return matches


def matching_clause_refs(root, class_id, source_skill_id, resolved_pointer=None, document=None,
                         resolved_value=None):
    """Return clause references whose declared class and skill scopes match.

    A match is a navigational link, not independent proof that every target
    field authorizes the resolved value.
    """
    root = Path(root)
    if document is None:
        document = load_clause_index(root)
        validate_clause_index(root, document)
    matches = []
    for clause in document['clauses']:
        scope = clause.get('scope', {})
        class_ids = _scope_ids(root, scope, 'classIds')
        skill_ids = _scope_ids(root, scope, 'sourceSkillIds')
        design_talent_ids = _scope_ids(root, scope, 'designTalentIds')
        if class_ids is not None and class_id not in class_ids:
            continue
        # A clause may authorize a namespaced design talent alongside its
        # source skill family. Let the resolved design ID satisfy that scope
        # when the current field has no numeric source skill ID.
        if (skill_ids is not None and source_skill_id not in skill_ids
                and (design_talent_ids is None or resolved_value not in design_talent_ids)):
            continue
        outputs = [output for output in clause.get('resolvedOutputs', [])
                   if (source_skill_id is None and output.get('entityType') == 'resolved-class-field'
                       or source_skill_id in output.get('sourceSkillIds', [])
                       or resolved_value in output.get('designTalentIds', []))
                   and (resolved_pointer is None or _pointer_pattern_matches(output['pointerPattern'], resolved_pointer))]
        if resolved_pointer is not None and not outputs:
            continue
        matches.append({
            'id': clause['id'],
            'decision': clause['decision'],
            'approvalKind': clause['approvalKind'],
            'resolvedOutputs': outputs,
            'targets': [{'path': target['path'], 'pointer': target['pointer'],
                         'fields': target['fields']} for target in clause['targets']],
        })
    return matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='validate clauses and references')
    args = parser.parse_args()
    try:
        result = validate_clause_index()
    except (KeyError, ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
