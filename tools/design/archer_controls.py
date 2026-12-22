"""Apply reviewed shared and Human Archer control layouts to resolved classes."""


def _numbers(value):
    if isinstance(value, bool):
        return []
    if isinstance(value, int):
        return [value]
    if isinstance(value, dict):
        return [number for child in value.values() for number in _numbers(child)]
    if isinstance(value, list):
        return [number for child in value for number in _numbers(child)]
    return []



def _record_by_ref(root, reference):
    value = root
    for part in reference.removeprefix('#').split('.'):
        value = value[part]
    return value


def apply_shared_archer_design(nodes, source, archer, slot_override):
    """Resolve shared shot progression and source-eligible resource passives."""
    shared_bow = archer['shared']['bowProgression']
    third_profession_ids = set(shared_bow['thirdProfessionClassIds'])
    dark_hold = shared_bow['darkHoldQ']
    dark_hold_ids = set(dark_hold['classIds'])
    fatal_counter = _record_by_ref(archer, dark_hold['abilityRef'])
    weapon = shared_bow['weaponRequirement']
    weapon_ids = set(shared_bow['weaponGatedActionIds'])

    for class_id in shared_bow['classIds']:
        record = nodes[str(class_id)]
        slots = record['slots']
        excluded = set(shared_bow.get('excludedSourceIds', []))
        excluded.add(shared_bow['evolution']['from'])
        excluded.update(_numbers(shared_bow['bindings']))
        if class_id in dark_hold_ids:
            excluded.update(archer['darkOverrides']['excludedSourceIds'])
            excluded.add(fatal_counter['id'])
        slots[:] = [slot for slot in slots if slot.get('id') not in excluded]

        # Replacing a key removes its legacy slots before the reviewed binding is applied.
        bindings = dict(shared_bow['bindings'])
        if class_id in dark_hold_ids:
            q_binding = bindings['Q']
            bindings['Q'] = {'tap': q_binding, 'hold': fatal_counter['id']}
        if class_id in third_profession_ids:
            e_tap = next((slot.get('id') for slot in slots if slot.get('key') == 'E'), None)
            if e_tap in _numbers(bindings['E']):
                e_tap = None
            if e_tap is not None:
                bindings['E'] = {'tap': e_tap, **bindings['E']}
        else:
            bindings['W'] = bindings['W']['tap']
            bindings.pop('E', None)
        weapons = {str(skill_id): [weapon] for skill_id in _numbers(bindings)
                   if skill_id in weapon_ids}
        slot_override(slots, bindings, shared_bow['decision'], weapons)
        parent_id = record.get('parent')
        evolution = shared_bow['evolution']
        if parent_id is not None:
            parent_slots = nodes[str(parent_id)].get('slots', [])
            if (any(slot.get('id') == evolution['from'] for slot in parent_slots) and
                    any(slot.get('id') == evolution['to'] for slot in slots)):
                record.setdefault('evolutions', []).append({
                    'fromSkillId': evolution['from'], 'toSkillId': evolution['to'],
                    'decision': shared_bow['decision'],
                })

    resource = archer['shared']['resourcePassiveConversion']
    for class_id in resource['classIds']:
        record = nodes[str(class_id)]
        acquired = {row[0] for ancestor in record['ancestry']
                    for row in source['classes'].get(str(ancestor), [])}
        for source_id in resource['sourceIds']:
            if source_id in acquired and str(source_id) not in record['natural']:
                record['natural'].append(str(source_id))
        record['slots'][:] = [slot for slot in record['slots']
                              if slot.get('id') not in resource['sourceIds']]
        record['resourcePassiveRanks'] = {
            str(source_id): [(row[1], row[2], int(ancestor))
                             for ancestor in record['ancestry']
                             for row in source['classes'].get(str(ancestor), [])
                             if row[0] == source_id]
            for source_id in resource['sourceIds'] if source_id in acquired
        }

    hawk_eye = archer['shared']['hawkEyeDecision302']
    for class_id in hawk_eye['classIds']:
        record = nodes[str(class_id)]
        # The talent effect is selection conditioned; its active cast is retired.
        record['slots'][:] = [slot for slot in record['slots'] if slot.get('id') != hawk_eye['sourceId']]
        if str(hawk_eye['talentChoiceId']) in record.get('talents', []):
            record['selectedPassiveTalents'] = [hawk_eye['talentChoiceId']]


def apply_human_bow(slots, class_id, archer, slot_override):
    """Apply the Human Archer #298 auxiliary binding to in-scope legacy classes."""
    bow = archer['humanOverrides']['bowProgression']
    if class_id not in bow['classIds']:
        return
    bindings = bow['sharedBindings']
    bow_progression = archer['shared']['bowProgression']
    weapon = bow_progression['weaponRequirement']
    weapon_ids = set(bow_progression['weaponGatedActionIds'])
    weapons = {str(skill_id): [weapon] for skill_id in _numbers(bindings)
               if skill_id in weapon_ids}
    slot_override(slots, bindings, bow['decision'], weapons)
    for slot in slots:
        if slot.get('id') in bow['selectedActions']:
            slot['talent'] = slot['id']
