"""Small non-wiki query consumer for resolved design records."""
import argparse
import json
from pathlib import Path

from approval_clauses import (load_clause_index, matching_clause_refs,
                               unprojected_clause_refs, validate_clause_index)
from design_resolver import read, resolve_design


def class_query(root, design, class_id, validated_clauses=None, selected_talent_ids=None):
    """Return one resolved class with source locators and authority limits."""
    root = Path(root)
    cid = str(class_id)
    if validated_clauses is None:
        validated_clauses = load_clause_index(root)
        validate_clause_index(root, validated_clauses)
    if cid not in design['classes']:
        raise KeyError(f'Unknown class ID: {class_id}')
    resolved = design['classes'][cid]
    available_talents = {talent for ancestor_id in resolved.get('ancestry', [cid])
                         for talent in design['classes'][str(ancestor_id)].get('talents', [])}
    if selected_talent_ids is None:
        selected = None
    else:
        selected = [str(value) for value in selected_talent_ids]
        if len(set(selected)) != len(selected):
            raise ValueError('Selected talent IDs must not contain duplicates')
        unknown = set(selected) - available_talents
        if unknown:
            raise ValueError(f'Talent choices are not offered in this class ancestry: {sorted(unknown)}')
    build_effects = []
    if selected is not None:
        rogue = read(root, 'Shared/rogue-design.json')
        if '171' in selected:
            specialization = rogue['talentSpecializations']['esprit']
            applicable = 291 if int(cid) in (36, 37) else 195
            build_effects.append({
                'kind': 'talent_specialization', 'decision': applicable,
                'sourceSkillIds': [171], 'selected': True,
                'specialization': specialization,
            })
        knight = read(root, 'Shared/knight-design.json')
        judgment = knight['humanOverrides']['judgmentComposition']
        if '401' in selected and int(cid) in judgment['classIds']:
            build_effects.append({
                'kind': 'skill_composite', 'decision': judgment['decision'],
                'sourceSkillIds': [judgment['sourceSkillId'], judgment['hostSkillId']],
                'selected': True, 'effect': judgment['effect'],
            })
        if '313' in selected and int(cid) in (9, 92):
            archer = read(root, 'Shared/archer-design.json')
            snipe = archer['shared']['snipeRangeReview']
            range_rule = read(root, 'Shared/global-design-rules.json')['rules']['talentRangeAmplification']
            build_effects.append({
                'kind': 'talent_range_constraint', 'decision': 273,
                'sourceSkillIds': [313], 'selected': True,
                'additionalAttackRange': range_rule['snipeAdditionalAttackRange'],
                'additionalSkillCastRange': range_rule['snipeAdditionalSkillCastRange'],
                'preserveNaturalRange': snipe['retainsNaturalArcherRange'],
            })
        if '431' in selected and int(cid) == 92:
            archery = read(root, 'Shared/archer-design.json')['shared']['archerySpecialization']
            build_effects.append({
                'kind': 'talent_range_constraint', 'decision': 267,
                'sourceSkillIds': [431], 'selected': True,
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
    return {
        'schemaVersion': 1,
        'classId': int(cid),
        'resolved': resolved,
        'build': {
            'selectionStatus': 'not_supplied' if selected is None else 'provided',
            'selectedTalentIds': selected,
            'availableTalentIds': sorted(available_talents),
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--class-id', type=int, required=True)
    parser.add_argument('--selected-talent', type=str, action='append', default=None)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    design = resolve_design(args.root)
    try:
        result = class_query(args.root, design, args.class_id, selected_talent_ids=args.selected_talent)
    except KeyError as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
