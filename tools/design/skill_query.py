"""Query source evidence beside one resolved class projection."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from design_query import class_query
from design_resolver import resolve_design
from skill_source import SkillSourceCatalog
from self_buff_policy import load as load_buff_policy


def _matching_rows(rows, skill_id):
    found = []
    for skill, rank, source_level, sp, *rest in rows:
        if int(skill) == skill_id:
            row = {'rank': rank, 'sourceLevel': source_level, 'sp': sp}
            if rest:
                row['additionalSourceFields'] = rest
            found.append(row)
    return found


def _source_requirements(xml_text, rank):
    if not xml_text:
        return {'status': 'unavailable'}
    try:
        node = ET.fromstring(xml_text)
    except ET.ParseError:
        return {'status': 'invalid_xml'}
    sets = {}
    for entry in node.findall('set'):
        name, value = entry.attrib.get('name'), entry.attrib.get('val')
        if name is not None and value is not None:
            sets.setdefault(name, []).append(value)
    using = []
    for entry in node.iter('using'):
        if entry.attrib:
            using.append(dict(entry.attrib))
    selected = {key: value for key, value in sets.items()
                if key in ('weaponsAllowed', 'armorType', 'target', 'operateType')}
    if rank and rank.get('inSkillLevelRange'):
        # Keep original XML names and units. Do not infer absent defaults.
        resolved = {}
        for key in ('mpConsume', 'mpInitialConsume', 'hpConsume', 'reuseDelay',
                    'hitTime', 'coolTime', 'power', 'castRange', 'effectRange'):
            raw = sets.get(key, [])
            if len(raw) == 1:
                value = raw[0]
                resolved[key] = rank['values'].get(value) if value.startswith('#') else value
        rank['sourceSets'] = resolved
    return {'status': 'available', 'sets': selected, 'using': using}


def _clause_ids(projection, pointers):
    refs = projection.get('provenance', {}).get('resolvedFieldClauseRefs', {})
    ids = set()
    for pointer in pointers:
        for ref in refs.get(pointer, []):
            if isinstance(ref, dict) and isinstance(ref.get('id'), str):
                ids.add(ref['id'])
    return sorted(ids)


def skill_query(root, skill_id, class_id=None, rank=None, *, design=None, projection=None):
    """Return pinned source evidence and, optionally, one actual class view.

    ``design`` and ``projection`` permit controlled callers and tests to reuse
    already-resolved state. The command-line path always uses the shared
    resolver and the standard class query.
    """
    root = Path(root)
    try:
        skill_id = int(skill_id)
    except (TypeError, ValueError) as exc:
        raise ValueError(f'Invalid source skill ID: {skill_id!r}') from exc
    if rank is not None:
        try:
            rank = int(rank)
        except (TypeError, ValueError) as exc:
            raise ValueError(f'Invalid source rank: {rank!r}') from exc
        if rank < 1:
            raise ValueError('Source rank must be positive')

    catalog = SkillSourceCatalog(root)
    source_record = catalog.get(skill_id, rank)
    xml_record = catalog.get_xml(skill_id)
    source = {
        'status': source_record['status'],
        'skillId': skill_id,
        'name': source_record.get('name'),
        'levels': source_record.get('levels'),
        'locator': source_record.get('source'),
    }
    if rank is not None and source_record.get('rank') is not None:
        source['requestedRank'] = source_record['rank']
    if source_record.get('reason'):
        source['reason'] = source_record['reason']
    if source_record.get('locators'):
        source['locators'] = source_record['locators']
    source['equipmentRequirements'] = _source_requirements(xml_record.get('xml'), source.get('requestedRank'))

    output = {
        'schemaVersion': 1,
        'query': {'skillId': skill_id, 'classId': None if class_id is None else int(class_id), 'rank': rank},
        'source': source,
        'sourceAcquisitions': {'status': 'class_not_requested', 'ancestry': [], 'rows': []},
        'resolvedClass': {'status': 'class_not_requested'},
        'policy': {'status': 'no_fallback_record'},
        'limits': [
            'Pinned source identity and acquisition evidence do not authorize a MOBA grant.',
            'Approval clause IDs are navigational references, not proof of authority for every value.',
        ],
    }
    policy = design.get('policy') if design is not None else None
    if policy is None:
        policy = load_buff_policy(root)
    fallback = policy.get('fallbacks', {}).get(str(skill_id))
    if fallback is not None:
        output['policy'] = {
            'status': 'fallback_record',
            'operation': fallback.get('operation'),
            'gate': fallback.get('gate'),
            'magnitude': fallback.get('magnitude'),
            'decision': fallback.get('decision'),
            'sourceOnlyOrUnreviewed': fallback.get('designScope') == 'source_policy_only',
            'meaning': 'Policy record is separate from class resolved presence and does not itself grant this skill.',
        }
    if class_id is None:
        return output

    if design is None:
        design = resolve_design(root)
    cid = str(int(class_id))
    if cid not in design.get('classes', {}):
        raise KeyError(f'Unknown class ID: {class_id}')
    resolved = design['classes'][cid]
    ancestry = [int(value) for value in resolved.get('ancestry', [cid])]
    acquisitions = catalog.acquisitions
    rows = []
    for ancestor_id in ancestry:
        found = _matching_rows(acquisitions.get('classes', {}).get(str(ancestor_id), []), skill_id)
        for row in found:
            rows.append({'acquiringClassId': ancestor_id, **row})
    output['sourceAcquisitions'] = {
        'status': 'found' if rows else 'no_direct_acquisition_in_ancestry',
        'ancestry': ancestry,
        'columns': acquisitions.get('columns'),
        'rows': rows,
        'meaning': 'Direct original acquisition rows on this ancestry; they are not resolved MOBA eligibility.',
    }

    if projection is None:
        projection = class_query(root, design, int(class_id))
    slots = resolved.get('slots', [])
    actions = []
    action_pointers = []
    unmapped = set(projection.get('provenance', {}).get('fieldCoverage', {}).get('unmappedFieldPointers', []))
    for index, slot in enumerate(slots):
        direct = slot.get('id') is not None and str(slot['id']) == str(skill_id)
        sequence_index = next((i for i, value in enumerate(slot.get('sequenceIds', []))
                               if str(value) == str(skill_id)), None)
        if not direct and sequence_index is None:
            continue
        pointer = (f'/slots/{index}/id' if direct else f'/slots/{index}/sequenceIds/{sequence_index}')
        item = ({'id': skill_id, 'bindingStatus': 'unresolved', 'fieldPointer': pointer}
                if pointer in unmapped else dict(slot))
        item['matchKind'] = 'direct_action' if direct else 'sequence_member'
        actions.append(item)
        if direct:
            action_pointers.append(f'/slots/{index}/id')
        if sequence_index is not None:
            action_pointers.append(f'/slots/{index}/sequenceIds/{sequence_index}')

    natural_ids = {str(value) for value in resolved.get('natural', [])}
    talent_ids = {str(value) for value in resolved.get('talents', [])}
    offer_ids = {str(value.get('sourceSkillId')) for value in resolved.get('talentOffers', [])}
    selected_passives = {str(value) for value in resolved.get('selectedPassiveTalents', [])}
    natural = str(skill_id) in natural_ids
    talent = str(skill_id) in talent_ids or str(skill_id) in selected_passives
    offered = str(skill_id) in offer_ids | talent_ids
    natural_pointer = next((f'/natural/{index}' for index, value in enumerate(resolved.get('natural', []))
                            if str(value) == str(skill_id)), None)
    talent_pointer = next((f'/talents/{index}' for index, value in enumerate(resolved.get('talents', []))
                           if str(value) == str(skill_id)), None)
    offer_pointers = [f'/talentOffers/{index}/sourceSkillId'
                      for index, value in enumerate(resolved.get('talentOffers', []))
                      if str(value.get('sourceSkillId')) == str(skill_id)]
    selected_pointers = [f'/selectedPassiveTalents/{index}'
                         for index, value in enumerate(resolved.get('selectedPassiveTalents', []))
                         if str(value) == str(skill_id)]
    clause_ids = _clause_ids(projection, action_pointers +
                             ([natural_pointer] if natural_pointer else []) +
                             ([talent_pointer] if talent_pointer else []) +
                             offer_pointers + selected_pointers)

    conditional_effects = []
    available = {str(value) for value in projection.get('build', {}).get('availableTalentIds', [])}
    if str(skill_id) in available:
        # This is an explicitly labeled preview of the queried talent selected;
        # it does not change or describe the class's unselected actual state.
        selected_projection = class_query(root, design, int(class_id),
                                          selected_talent_ids=[skill_id])
        conditional_effects = [effect for effect in selected_projection.get('build', {}).get('effects', [])
                               if str(skill_id) in {str(value) for value in effect.get('sourceSkillIds', [])}]
        for effect in conditional_effects:
            clause_ids.extend(ref['id'] for pointer, refs in selected_projection.get('provenance', {}).get(
                'resolvedFieldClauseRefs', {}).items() if pointer.startswith('/buildEffects/')
                for ref in refs if isinstance(ref, dict) and isinstance(ref.get('id'), str))

    class_status = 'reviewed' if resolved.get('reviewed') else 'unreviewed'
    result = {
        'status': class_status,
        'classId': int(class_id),
        'className': resolved.get('name'),
        'reviewed': bool(resolved.get('reviewed')),
        'presence': {'natural': natural, 'talent': talent, 'talentOffer': offered,
                     'selectedPassiveTalent': str(skill_id) in selected_passives},
        'equipment': {
            'classWeapons': resolved.get('weapons'),
            'classArmor': resolved.get('armor'),
            'shield': resolved.get('shield'),
            'actionRequirements': [slot.get('weapons') for slot in actions if slot.get('weapons')],
        },
        'actions': actions,
        'compoundEffects': [item for item in resolved.get('evolutions', [])
                            if any(str(item.get(key)) == str(skill_id)
                                   for key in ('fromSkillId', 'toSkillId', 'sourceSkillId'))],
        'conditionalEffectsIfTalentSelected': conditional_effects,
        'approvalClauseIds': sorted(set(clause_ids)),
    }
    # Keep source eligibility and resolved class presence side by side. These
    # are factual deltas only; they do not interpret absence as rejection.
    source_acquired = bool(rows)
    resolved_presence = natural or talent or offered or bool(actions)
    result['sourceDelta'] = {
        'sourceAcquiredInAncestry': source_acquired,
        'resolvedNatural': natural,
        'resolvedTalent': talent,
        'resolvedTalentOffer': offered,
        'resolvedAction': bool(actions),
        'sourceAcquisitionWithoutResolvedPresence': source_acquired and not resolved_presence,
        'meaning': 'Presence differences are descriptive; source acquisition does not authorize a grant and absence does not establish rejection.',
    }
    if not resolved.get('reviewed'):
        result['limits'] = 'Class record is unreviewed; its resolved fields are shown for navigation and are not a playable grant.'
    output['resolvedClass'] = result
    return output


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skill-id', type=int, required=True)
    parser.add_argument('--class-id', type=int)
    parser.add_argument('--rank', type=int)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args(argv)
    try:
        result = skill_query(args.root, args.skill_id, args.class_id, args.rank)
    except (KeyError, ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
