"""Explicit kit components. No racial overlay imports a different race's resolved class."""
from copy import deepcopy


def with_template(row, templates):
    """Keep legacy inputs as evidence. Shared keys replace their historical counterparts."""
    name = templates['rosterTemplates'].get(str(row['id']))
    if name is None:
        return row
    model = templates['templates'][name]
    current = dict(row)
    for key in ('weapons', 'armor', 'shield'):
        current[key] = model[key]
    if 'natural' in model:
        current['passives'] = model['natural']
    shared = model.get('slots', [])
    owned = {s['key'].removeprefix('Hold ') for s in shared}
    current['skills'] = deepcopy(shared) + [s for s in row['skills'] if s['key'].removeprefix('Hold ') not in owned]
    return current


def lineage_base(overlay, node, nodes, composition):
    """Only a true ancestor may provide a full kit. Cross-lineage sharing is opt-in."""
    if 'cubics' in overlay and 'cubicsFrom' in overlay:
        raise ValueError(f"Class {node['id']}: cubics and cubicsFrom are mutually exclusive")
    for key in ('kitFrom', 'naturalFrom', 'auxFrom', 'cubicsFrom'):
        if key in overlay and str(overlay[key]) not in node['ancestry'][:-1]:
            raise ValueError(f"Class {node['id']}: {key} must name a prior ancestor")
    if 'cubicsFrom' in overlay:
        provider = nodes[str(overlay['cubicsFrom'])]
        if not isinstance(provider.get('cubics'), list) or not provider['cubics']:
            raise ValueError(f"Class {node['id']}: cubicsFrom provider has no approved cubics")
    if 'template' in overlay:
        base = composition['templates'][overlay['template']]
    else:
        base = nodes[str(overlay['kitFrom'])]
    natural = base.get('natural')
    provider = overlay.get('naturalFrom')
    if provider is not None or natural is None:
        natural = nodes[str(provider if provider is not None else node['parent'])]['natural']
    result = list(map(str, natural))
    for name in overlay.get('naturalGroups', []):
        result.extend(map(str, composition['naturalGroups'][name]))
    return base, result


def offer_group(name, composition, globals_, migration, roster, rules):
    group = composition['offerGroups'][name]
    if 'sharedOfferSet' in group:
        return list(map(str, globals_['accuracyViciousStanceTalentPair']['sharedOfferSets'][group['sharedOfferSet']]['sourceIds']))
    if 'reviewClassId' in group:
        review, = [item for item in migration['additionalEffectFamilyReviews']
                   if item['classId'] == group['reviewClassId']]
        return list(map(str, review['approvedOffers']))
    cid = group['reconciledRosterClassId']
    return [str(i) for i in replaced_talents(roster[str(cid)], rules, lambda obj: obj['sourceId'])]


def replaced_talents(row, rules, choice):
    talents = list(row['talents'])
    for entry in rules['approvedIndividualTalentReplacements']:
        if entry['classId'] == row['id'] and entry['legacyVacancyId'] in talents:
            talents[talents.index(entry['legacyVacancyId'])] = choice(entry['choice'])
    return talents


def validate_composition(data, source, hierarchy, rosters, elves):
    """Fail on unresolved references, including components not currently imported."""
    def check_ids(ids, at):
        unknown = {sid for sid in ids if str(sid) not in source['skills']}
        if unknown:
            raise ValueError(f'fighter-composition {at}: unknown source skill {sorted(unknown)}')

    for field in ('excludedNaturalIds', 'singleWeaponActions'):
        check_ids(data[field], field)
    for group in data['naturalByLineage']:
        if str(group['rootClassId']) not in hierarchy:
            raise ValueError(f"Unknown lineage root {group['rootClassId']}")
        check_ids(group['sourceIds'], 'naturalByLineage')
    for key, ids in data['naturalGroups'].items():
        check_ids(ids, key)
    for name, model in data['templates'].items():
        check_ids(model.get('natural', []), name)
        check_ids([s['id'] for s in model.get('slots', [])], name)
    for cid, name in data['rosterTemplates'].items():
        if cid not in rosters or name not in data['templates']:
            raise ValueError(f'Unknown roster or template {cid}/{name}')
    for cid, overlay in elves.items():
        for key, container in [('template', 'templates'), ('offerGroup', 'offerGroups')]:
            if key in overlay and overlay[key] not in data[container]:
                raise ValueError(f'Class {cid}: unknown {key} {overlay[key]}')
        for name in overlay.get('naturalGroups', []):
            if name not in data['naturalGroups']:
                raise ValueError(f'Class {cid}: unknown natural group {name}')
