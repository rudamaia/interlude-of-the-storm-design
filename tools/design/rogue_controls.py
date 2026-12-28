"""Shared Rogue-family controls with source-acquisition validation."""
from binding_components import slot_override


def validate_rogue_controls(rogue, source, elf):
    controls = rogue.get('sharedControls') if isinstance(rogue, dict) else None
    if not isinstance(controls, dict) or not isinstance(controls.get('baseBindings'), dict):
        raise ValueError('Rogue shared controls and base bindings are required')
    if controls.get('classIds') != [7, 22, 35]:
        raise ValueError('Rogue control class scope is invalid')
    extension = controls.get('extensions', {}).get('bleedHoldQ')
    if not isinstance(extension, dict) or extension.get('key') != 'Q' or extension.get('mode') != 'hold':
        raise ValueError('Shared Hold Q Bleed extension is malformed')
    eligible = extension.get('eligibleClassIds')
    decisions = extension.get('decisionByClass')
    if eligible != [7, 22, 35] or not isinstance(decisions, dict) or set(decisions) != {'7', '22', '35'}:
        raise ValueError('Bleed Hold Q is approved for Rogue 7, Scout 22 and Assassin 35')
    weapons = controls.get('weapons')
    skill_ids = set()
    for value in controls['baseBindings'].values():
        skill_ids.update(value.values() if isinstance(value, dict) else [value])
    skill_ids.add(extension.get('skillId'))
    if not isinstance(weapons, dict) or any(str(sid) not in weapons for sid in skill_ids):
        raise ValueError('Each shared Rogue control needs a centralized weapon requirement')
    if not isinstance(source, dict):
        raise ValueError('Rogue source validation records are required')
    for cid in controls['classIds']:
        rows = source.get('classes', {}).get(str(cid))
        if not isinstance(rows, list):
            raise ValueError(f'Rogue source acquisitions missing class {cid}')
        acquired = {row[0] for row in rows if isinstance(row, list) and row}
        for sid in sorted(skill_ids):
            if str(sid) not in source.get('skills', {}):
                raise ValueError(f'Rogue control references unknown source skill {sid}')
            if sid not in acquired:
                raise ValueError(f'Class {cid} does not directly acquire Rogue control skill {sid}')
    delta = elf.get('classes', {}).get('22', {}).get('rogueControlDelta')
    if not isinstance(delta, dict) or delta.get('extensionRef') != 'rogue-design.json#sharedControls.extensions.bleedHoldQ':
        raise ValueError('Elf 22 must reference the shared Bleed extension')
    if delta.get('classId') != 22 or not isinstance(delta.get('slotOrder'), list):
        raise ValueError('Elf 22 Rogue delta requires class identity and slot order')


def apply_rogue_controls(klass, class_id, rogue, source, elf):
    """Mutate resolved class slots; preserve non-Rogue slots and apply scoped extensions."""
    validate_rogue_controls(rogue, source, elf)
    cid = str(class_id)
    controls = rogue['sharedControls']
    if int(class_id) not in controls['classIds']:
        raise ValueError(f'Class {class_id} is outside Rogue control scope')
    if not isinstance(klass, dict) or not isinstance(klass.get('slots'), list):
        raise ValueError('Resolved class must contain a slots list')
    for key, base in controls['baseBindings'].items():
        modes = dict(base)
        decision = controls['decision']
        for extension in controls['extensions'].values():
            if extension['key'] != key or int(cid) not in extension['eligibleClassIds']:
                continue
            if extension['mode'] in modes:
                raise ValueError(f'Conflicting Rogue gesture on {key}')
            modes[extension['mode']] = extension['skillId']
            decision = extension['decisionByClass'][cid]
        slot_override(klass['slots'], {key: modes}, decision, controls['weapons'])
    delta = elf['classes'].get(cid, {}).get('rogueControlDelta', {})
    if 'slotOrder' in delta:
        rank = {key: index for index, key in enumerate(delta['slotOrder'])}
        klass['slots'].sort(key=lambda slot: rank.get(slot['key'], len(rank)))
