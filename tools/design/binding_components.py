"""Reusable composition of controls. IDs select mechanics; labels are presentation."""
from copy import deepcopy
from itertools import combinations


def slot_override(slots, bindings, decision, weapons=None):
    """Replace a physical key and both gestures; null explicitly clears the key."""
    for key, value in bindings.items():
        slots[:] = [s for s in slots if s['key'] not in (key, 'Hold ' + key)]
        modes = value.items() if isinstance(value, dict) else [('tap', value)]
        for mode, skill in modes:
            if mode not in ('tap', 'hold'):
                raise ValueError(f'Invalid gesture {mode!r} on {key}')
            if skill is None:
                continue
            slot = {'key': ('Hold ' if mode == 'hold' else '') + key, 'decision': decision}
            if type(skill) is not int:
                raise ValueError(f'Expected a numeric skill reference for {key}: {skill!r}')
            slot['id'] = skill
            if weapons and str(skill) in weapons:
                allowed = weapons[str(skill)]
                slot['weapons'] = [allowed] if isinstance(allowed, str) else list(allowed)
            slots.append(slot)


def validate_slots(record, skills):
    """Contextual alternatives may share a key only under disjoint predicates."""
    slots = record.get('slots', [])
    for slot in slots:
        ids = slot.get('sequenceIds', [slot.get('id')])
        if not ids or any(str(sid) not in skills for sid in ids):
            raise ValueError(f"Class {record['id']}: unresolved skill in {slot}")
        if slot.get('minCharges', 0) > slot.get('maxCharges', float('inf')):
            raise ValueError(f"Class {record['id']}: invalid charge range in {slot}")
    for a, b in combinations(slots, 2):
        if a['key'] != b['key']:
            continue
        if a.get('weapons') and b.get('weapons') and set(a['weapons']).isdisjoint(b['weapons']):
            continue
        if max(s.get('minCharges', 0) for s in (a, b)) > min(
                s.get('maxCharges', float('inf')) for s in (a, b)):
            continue
        raise ValueError(f"Class {record['id']}: overlapping bindings on {a['key']}")


def apply_knight_controls(record, slots, knight, nodes, skills):
    """Use only explicitly selected controls from an earlier, actual lineage stage."""
    cid = str(record['id'])
    continuity = knight['humanOverrides']['powerStrikeContinuity']
    if cid in continuity['classOverrides']:
        bindings = {**continuity['bindings'], **continuity['classOverrides'][cid]}
        slot_override(slots, bindings, continuity['decision'], continuity['weaponRequirement'])
    family = knight['darkOverrides']
    for rule in family.values():
        if rule['classId'] != record['id']:
            continue
        if 'inheritFrom' in rule:
            previous = family[rule['inheritFrom']]
            parent_id = str(previous['classId'])
            if parent_id not in record['ancestry'][:-1] or parent_id not in nodes:
                raise ValueError(f'Class {cid}: invalid binding ancestor {parent_id}')
            parent = nodes[parent_id]
            # A hold-only extension keeps the preceding tap. No new attack is inferred.
            if rule['E']['tapFrom'] != rule['inheritFrom']:
                raise ValueError(f'Class {cid}: conflicting primary binding source')
            tap, = [s for s in parent['slots'] if s['key'] == 'E']
            slot_override(slots, {'E': {'tap': tap['id'], 'hold': rule['E']['hold']}}, rule['decision'])
            for slot in slots:
                if slot['key'] in ('E', 'Hold E'):
                    slot['label'] = skills[str(slot['id'])]['name']
            for key in rule['inheritKeys']:
                inherited = [deepcopy(s) for s in parent['slots'] if s['key'] in (key, 'Hold ' + key)]
                if not inherited or key == 'E':
                    raise ValueError(f'Class {cid}: invalid inherited key {key}')
                slots[:] = [s for s in slots if s['key'] not in (key, 'Hold ' + key)]
                for slot in inherited:
                    slot.pop('label', None)
                    origin = family[rule['primaryDecisionRef']]
                    if key == slot['key'] and origin['bindings'].get(key) == slot['id']:
                        slot['decision'] = origin['decision']
                slots.extend(inherited)
            continue
        for key, value in rule['bindings'].items():
            decision = rule['bindingDecisions'][key] if 'bindingDecisions' in rule else rule['decision']
            slot_override(slots, {key: value}, decision)
            for slot in slots:
                if slot['key'] in (key, 'Hold ' + key):
                    slot['label'] = skills[str(slot['id'])]['name']
        for evolution in rule.get('evolutions', []):
            key = ('Hold ' if evolution['mode'] == 'hold' else '') + evolution['binding']
            action, = [s for s in slots if s['key'] == key]
            prior = evolution['fromSkillId']
            parent = nodes[str(record['parent'])]
            if not any(s.get('id') == prior for s in parent['slots']):
                raise ValueError(f'Class {cid}: cannot evolve absent action {prior}')
            record.setdefault('evolutions', []).append({
                'fromSkillId': prior, 'toSkillId': action['id'], 'decision': action['decision'],
                **{k: v for k, v in evolution.items() if k in ('component', 'directDamageEvents')},
            })
