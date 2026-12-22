"""Small non-wiki query consumer for resolved design records."""
import argparse
import json
from pathlib import Path

from approval_clauses import (load_clause_index, matching_clause_refs,
                               unprojected_clause_refs, validate_clause_index)
from design_resolver import read, resolve_design
from progression_timeline import progression_timeline


def class_query(root, design, class_id, validated_clauses=None, selected_talent_ids=None, include_timeline=False):
    """Return one resolved class with source locators and authority limits."""
    root = Path(root)
    cid = str(class_id)
    if validated_clauses is None:
        validated_clauses = load_clause_index(root)
        validate_clause_index(root, validated_clauses)
    if cid not in design['classes']:
        raise KeyError(f'Unknown class ID: {class_id}')
    resolved = design['classes'][cid]
    talent_tiers = {}
    offer_decisions = {}
    for ancestor_id in resolved.get('ancestry', [cid]):
        ancestor = design['classes'][str(ancestor_id)]
        tier = ancestor.get('tier')
        for talent in ancestor.get('talents', []):
            talent_tiers.setdefault(str(talent), set()).add(tier)
        for offer in ancestor.get('talentOffers', []):
            offer_decisions[offer['sourceSkillId']] = offer['decision']
            talent_tiers.setdefault(str(offer['sourceSkillId']), set()).add(offer['tier'])
    available_talents = set(talent_tiers)
    if selected_talent_ids is None:
        selected = None
    else:
        selected = [str(value) for value in selected_talent_ids]
        if len(set(selected)) != len(selected):
            raise ValueError('Selected talent IDs must not contain duplicates')
        unknown = set(selected) - available_talents
        if unknown:
            raise ValueError(f'Talent choices are not offered in this class ancestry: {sorted(unknown)}')
        selected_tiers = {}
        for talent_id in selected:
            for tier in talent_tiers[talent_id]:
                selected_tiers.setdefault(tier, []).append(talent_id)
        conflicts = {tier: ids for tier, ids in selected_tiers.items() if len(ids) > 1}
        if conflicts:
            detail = ', '.join(f'tier {tier}: {sorted(ids)}' for tier, ids in
                            sorted(conflicts.items(), key=lambda pair: (pair[0] is None, pair[0] or 0)))
            raise ValueError(f'At most one talent may be selected per selection tier across class ancestry ({detail})')
    build_effects = []
    if selected is not None:
        rogue = read(root, 'Shared/rogue-design.json')
        specialization = rogue['talentSpecializations']['esprit']
        if str(specialization['sourceId']) in selected:
            applicable = offer_decisions.get(specialization['sourceId'], specialization['decisions'][0])
            build_effects.append({
                'kind': 'talent_specialization', 'decision': applicable,
                'sourceSkillIds': [specialization['sourceId']], 'selected': True,
                'specialization': specialization,
            })
        knight = read(root, 'Shared/knight-design.json')
        judgment = knight['humanOverrides']['judgmentComposition']
        if str(judgment['sourceSkillId']) in selected and int(cid) in judgment['classIds']:
            build_effects.append({
                'kind': 'skill_composite', 'decision': judgment['decision'],
                'sourceSkillIds': [judgment['sourceSkillId'], judgment['hostSkillId']],
                'selected': True, 'effect': judgment['effect'],
            })
        archer = read(root, 'Shared/archer-design.json')['shared']
        snipe = archer['snipeRangeReview']
        if str(snipe['sourceId']) in selected and int(cid) in snipe['classIds']:
            range_rule = read(root, 'Shared/global-design-rules.json')['rules']['talentRangeAmplification']
            build_effects.append({
                'kind': 'talent_range_constraint', 'decision': snipe['approvedDecision'],
                'sourceSkillIds': [snipe['sourceId']], 'selected': True,
                'additionalAttackRange': range_rule['snipeAdditionalAttackRange'],
                'additionalSkillCastRange': range_rule['snipeAdditionalSkillCastRange'],
                'preserveNaturalRange': snipe['retainsNaturalArcherRange'],
            })
        archery = archer['archerySpecialization']
        if str(archery['sourceId']) in selected and any(
                entry['classId'] == int(cid) for entry in archery['approvedTalentOffers']):
            build_effects.append({
                'kind': 'talent_range_constraint', 'decision': archery['decision'],
                'sourceSkillIds': [archery['sourceId']], 'selected': True,
                'additionalAttackRange': 0, 'additionalSkillCastRange': 0,
                'naturalRangeContributionMultiplier': archery['naturalRangeContributionMultiplier'],
            })
    reviewed_path = None
    for path in ('HumanFighter/classes.json', 'DarkFighter/classes.json'):
        if any(str(record['id']) == cid for record in read(root, path)):
            reviewed_path = path
            break
    field_clause_refs = {}
    resolved_field_pointers = []

    def add_field_refs(pointer, value):
        resolved_field_pointers.append(pointer)
        try:
            source_id = int(value)
        except (TypeError, ValueError):
            source_id = None
        refs = matching_clause_refs(root, int(cid), source_id, pointer, validated_clauses,
                                    resolved_value=value)
        if refs:
            field_clause_refs[pointer] = refs

    for index, source_id in enumerate(resolved.get('natural', [])):
        add_field_refs(f'/natural/{index}', source_id)
    for index, armor_type in enumerate(resolved.get('armor', [])):
        add_field_refs(f'/armor/{index}', None)
    for index, source_id in enumerate(resolved.get('talents', [])):
        add_field_refs(f'/talents/{index}', source_id)
    for index, offer in enumerate(resolved.get('talentOffers', [])):
        add_field_refs(f'/talentOffers/{index}/sourceSkillId', offer['sourceSkillId'])
    for index, slot in enumerate(resolved.get('slots', [])):
        if slot.get('id') is not None:
            add_field_refs(f'/slots/{index}/id', slot['id'])
        for source_index, source_id in enumerate(slot.get('sequenceIds', [])):
            add_field_refs(f'/slots/{index}/sequenceIds/{source_index}', source_id)
    for index, interaction in enumerate(resolved.get('slotInteractions', [])):
        add_field_refs(f'/slotInteractions/{index}/cooldownPolicy', interaction['cooldownPolicy'])
    for index, source_id in enumerate(resolved.get('selectedPassiveTalents', [])):
        add_field_refs(f'/selectedPassiveTalents/{index}', source_id)
    for index, constraint in enumerate(resolved.get('selectionConstraints', [])):
        for source_index, source_id in enumerate(constraint.get('sourceSkillIds', [])):
            add_field_refs(f'/selectionConstraints/{index}/sourceSkillIds/{source_index}', source_id)
    for index, effect in enumerate(build_effects):
        for source_index, source_id in enumerate(effect.get('sourceSkillIds', [])):
            add_field_refs(f'/buildEffects/{index}/sourceSkillIds/{source_index}', source_id)
    result = {
        'schemaVersion': 1,
        'classId': int(cid),
        'resolved': resolved,
        'build': {
            'selectionStatus': 'not_supplied' if selected is None else 'provided',
            'selectedTalentIds': selected,
            'availableTalentIds': sorted(available_talents),
            'availableTalentTiers': {talent_id: sorted((tier for tier in tiers if tier is not None))
                                     for talent_id, tiers in sorted(talent_tiers.items())},
            'effects': build_effects,
        },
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
            'resolvedFieldClauseRefs': field_clause_refs,
            'fieldCoverage': {
                'status': ('complete_for_query_fields'
                           if len(field_clause_refs) == len(resolved_field_pointers) else 'partial'),
                'resolvedFieldCount': len(resolved_field_pointers),
                'mappedFieldCount': len(field_clause_refs),
                'unmappedFieldPointers': sorted(set(resolved_field_pointers) - set(field_clause_refs)),
                'meaning': ('Unmapped fields have no migrated approval-clause projection. This does not infer approval, rejection or pending status.'),
            },
            'unprojectedApprovalClauses': unprojected_clause_refs(root, int(cid), design, validated_clauses),
            'limits': ('Clause refs are matched by class, source skill and declared resolved-output pointer. They remain navigational '
                       'evidence; mappings are explicit projections, not proof that every target field authorizes each value; '
                       'build effects are conditional on supplied talent selections; this query does not certify implementation readiness.'),
        },
    }
    if include_timeline:
        result['progressionTimeline'] = (progression_timeline(design, cid)
                                        if resolved.get('reviewed') else None)
    return result


def compact_class_query(result):
    """Project a smaller CLI view with the same field locators and clause IDs."""
    resolved = {key: value for key, value in result['resolved'].items()
                if key not in ('sourceRows', 'bar')}
    provenance = dict(result['provenance'])
    provenance['sourceAcquisition'] = {
        **provenance['sourceAcquisition'],
        'directRowCount': len(result['resolved'].get('sourceRows', [])),
    }
    provenance['resolvedFieldClauseRefs'] = {
        pointer: [clause['id'] for clause in clauses]
        for pointer, clauses in provenance['resolvedFieldClauseRefs'].items()
    }
    compact = {**result, 'view': 'compact', 'resolved': resolved, 'provenance': provenance}
    timeline = result.get('progressionTimeline')
    if timeline:
        stages = []
        for stage in timeline['stages']:
            item = {key: value for key, value in stage.items() if key != 'sourceAcquisitions'}
            item['sourceAcquisitionRef'] = f"Shared/source-acquisitions.json#/classes/{stage['classId']}"
            stages.append(item)
        compact['progressionTimeline'] = {**timeline, 'stages': stages}
    return compact


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--class-id', type=int, required=True)
    parser.add_argument('--selected-talent', type=str, action='append', default=None)
    parser.add_argument('--include-timeline', action='store_true')
    parser.add_argument('--compact', action='store_true', help='omit expanded source rows and clause bodies')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    design = resolve_design(args.root)
    try:
        result = class_query(args.root, design, args.class_id, selected_talent_ids=args.selected_talent,
                             include_timeline=args.include_timeline)
    except (KeyError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(compact_class_query(result) if args.compact else result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
