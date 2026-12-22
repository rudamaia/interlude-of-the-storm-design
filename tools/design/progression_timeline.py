"""Build a compact, evidence-linked progression timeline for a resolved class."""


import json


def _slot_key(slot):
    # Changes in weapon, charge or selection predicates change the action.
    return json.dumps({k: v for k, v in slot.items()
                       if k not in ('label', 'decision', 'sequenceDecisions')}, sort_keys=True)


def _acquisitions(record, skill_ids):
    """Keep each rank paired with its original source level and row."""
    wanted = set(map(str, skill_ids))
    grouped = {}
    for index, row in enumerate(record.get('sourceRows', [])):
        skill, rank, level = row[:3]
        if str(skill) not in wanted:
            continue
        item = grouped.setdefault((level, skill), {
            'skillId': str(skill), 'sourceLevel': level, 'ranks': [], 'sourceRowRefs': []})
        item['ranks'].append(rank)
        item['sourceRowRefs'].append(f"Shared/source-acquisitions.json#/classes/{record['id']}/{index}")
    return [grouped[key] for key in sorted(grouped)]


def progression_timeline(design, class_id):
    """Return reviewed class ancestry progression without claiming MOBA unlocks.

    Source acquisition ranks and levels point to sourceRows. They are evidence
    about the original game and do not establish MOBA timing.
    """
    cid = str(class_id)
    if cid not in design.get('classes', {}):
        raise KeyError(f'Unknown class ID: {class_id}')
    target = design['classes'][cid]
    if not target.get('reviewed'):
        raise ValueError(f'Class {class_id} has no reviewed progression timeline')

    stages = []
    previous_slots = []
    previous_natural = []
    for ancestor_id in target.get('ancestry', [cid]):
        current = design['classes'][str(ancestor_id)]
        if not current.get('reviewed'):
            continue
        slots = current.get('slots', [])
        natural = [str(value) for value in current.get('natural', [])]
        old_slot_keys = {_slot_key(slot) for slot in previous_slots}
        new_slot_keys = {_slot_key(slot) for slot in slots}
        added_slots = [slot for slot in slots if _slot_key(slot) not in old_slot_keys]
        removed_slots = [slot for slot in previous_slots if _slot_key(slot) not in new_slot_keys]
        added_natural = [value for value in natural if value not in previous_natural]
        removed_natural = [value for value in previous_natural if value not in natural]
        active_ids = list(natural)
        for slot in slots:
            active_ids.extend(slot.get('sequenceIds') or ([slot['id']] if slot.get('id') is not None else []))
        offer_by_tier = {}
        for talent_id in current.get('talents', []):
            offer_by_tier.setdefault(current.get('tier'), []).append(str(talent_id))
        for offer in current.get('talentOffers', []):
            if 'inheritedFromClassId' in offer:
                continue
            offer_by_tier.setdefault(offer['tier'], []).append(str(offer['sourceSkillId']))
        offers = [{'tier': tier, 'choices': sorted(set(ids))}
                  for tier, ids in sorted(offer_by_tier.items(), key=lambda pair: pair[0] or 0)]
        stages.append({
            'classId': int(ancestor_id),
            'className': current['name'],
            'reviewedClassMilestone': current.get('level'),
            'selectionTier': current.get('tier') if offers else None,
            'slotsAdded': added_slots,
            'slotsRemoved': removed_slots,
            'naturalAdded': added_natural,
            'naturalRemoved': removed_natural,
            'talentOffers': offers,
            'conditions': [condition for slot in added_slots
                           for condition in (slot.get('conditions', []) +
                                             ([slot['condition']] if slot.get('condition') else []) +
                                             ([{'requiresSelectedAncestorTalent': slot['requiresSelectedAncestorTalent']}]
                                              if slot.get('requiresSelectedAncestorTalent') else []))],
            'sourceAcquisitions': _acquisitions(current, active_ids),
            'evolutions': current.get('evolutions', []),
        })
        previous_slots = slots
        previous_natural = natural
    return {
        'schemaVersion': 1,
        'classId': int(cid),
        'meaning': 'Reviewed class milestones and observed resolved changes. Source acquisition rows are original-game evidence, not MOBA unlock levels. Evolutions appear only when explicitly represented in resolved data.',
        'stages': stages,
    }
