"""Shared, deterministic design composition for wiki and future consumers.

This module resolves design records only; it does not certify runtime readiness.
"""
import csv
import json
from pathlib import Path
from source_records import validate_core_source_records
from binding_components import slot_override, apply_knight_controls, validate_slots
from offer_sets import resolve_offer_sets
from fighter_templates import with_template, lineage_base, offer_group, replaced_talents
from self_buff_policy import load as load_buff_policy
from rogue_controls import apply_rogue_controls
from archer_controls import apply_shared_archer_design, apply_human_bow

MAIN_KEYS = ('Q', 'W', 'E', 'D', 'R')
AUX_KEYS = ('1', '2', '3', '4')

def group_slots(slots):
    groups = {key: {'key': key, 'tap': [], 'hold': []} for key in MAIN_KEYS + AUX_KEYS}
    for slot in slots:
        hold = slot['key'].startswith('Hold ')
        key = slot['key'].removeprefix('Hold ')
        groups[key]['hold' if hold else 'tap'].append(slot)
    return list(groups.values())

def read(root, path):
    return json.loads((root / path).read_text())

def source_skill_stats(root):
    """Expose original numeric evidence, not approved MOBA damage or cooldowns."""
    base=root/'Reference/fighter'
    stats={}
    def row(sid,rank):
        return stats.setdefault(str(sid),{}).setdefault(str(rank),{})
    def number(v):
        if v is None or v=='': return None
        try:
            n=float(v)
            return int(n) if n.is_integer() else n
        except (ValueError,TypeError): return None
    def fields(target, raw, mapping):
        for src,dst in mapping.items():
            v=number(raw.get(src))
            if v is not None: target.setdefault(dst,v)
    physical={'power':'power','mpConsume':'mp','reuseDelay':'reuseMs','hitTime':'hitMs','castRange':'range'}
    magic={'power':'power','mp_initial':'mpInitial','mp_consume':'mp','hp_consume':'hp','reuse_ms':'reuseMs','hit_ms':'hitMs','cast_range':'range'}
    for file,mapping in [('fighter-physical-skill-source.csv',physical),('fighter-magic-heal-source.csv',magic)]:
        with (base/file).open() as f:
            for r in csv.DictReader(f):
                fields(row(r['id'],r['rank']),r,mapping)
    for skill in json.loads((base/'fighter-active-effects-source.json').read_text()):
        for rank in range(1,skill['ranks']+1):
            raw={}
            for key,value in skill['sets'].items():
                if value.startswith('#'):
                    values=skill['tables'].get(value,[])
                    value=values[rank-1] if len(values)>=rank else None
                raw[key]=value
            fields(row(skill['id'],rank),raw,{**physical,'mpInitialConsume':'mpInitial','hpConsume':'hp'})
    for file in ('fighter-passive-talent-operations.json','fighter-mastery-effects.json'):
        for r in json.loads((base/file).read_text()):
            target=row(r.get('id',r.get('skill_id')),r['rank'])
            op={k:r[k] for k in ('operation','stat','value','condition_xml')}
            effects=target.setdefault('effects',[])
            if op not in effects: effects.append(op)
    return {sid:{rank:r for rank,r in ranks.items() if r} for sid,ranks in stats.items()}

def apply_approved_deflect_arrow(nodes, design):
    rule = design['humanOverrides']['deflectArrowActiveBuff']
    eligible = {str(class_id) for class_id in rule['classIds']}
    elf = rule['elfExtension']
    for cid, class_record in nodes.items():
        slots = class_record.get('slots')
        if slots is None:
            continue
        slots[:] = [slot for slot in slots if slot.get('id') != rule['sourceId']]
        if cid in eligible:
            slots.append({
                'key': rule['binding'], 'id': rule['sourceId'], 'talent': rule['sourceId'],
                'decision': rule['decision'], 'requiresSelectedAncestorTalent': True,
                'talentSelectionLineageClassId': rule['sourceTalentClassId'],
            })
        if int(cid) in elf['classIds']:
            slots.append({'key': elf['bindings'][cid], 'id': rule['sourceId'],
                          'talent': rule['sourceId'], 'decision': elf['decision'],
                          'requiresSelectedAncestorTalent': True,
                          'talentSelectionLineageClassId': elf['sourceTalentClassId'],
                          'sourceRankCap': elf['rankCaps'][cid]})
        class_record['bar'] = group_slots(slots)


def apply_tap_hold_cooldown_policy(nodes, rule):
    """Materialize global decision 254 for actual paired tap/hold bindings."""
    for class_record in nodes.values():
        slots = class_record.get('slots', [])
        tap_keys = []
        for slot in slots:
            key = slot['key']
            if not key.startswith('Hold ') and any(held['key'] == 'Hold ' + key for held in slots):
                if key not in tap_keys:
                    tap_keys.append(key)
        interactions = []
        for key in tap_keys:
            tap = next(slot for slot in slots if slot['key'] == key)
            hold = next(slot for slot in slots if slot['key'] == 'Hold ' + key)
            interactions.append({
                'key': key,
                'tapSkillId': tap.get('id'),
                'holdSkillId': hold.get('id'),
                **({'tapSequenceIds': tap['sequenceIds']} if 'sequenceIds' in tap else {}),
                **({'holdSequenceIds': hold['sequenceIds']} if 'sequenceIds' in hold else {}),
                'cooldownPolicy': 'independent',
                'decision': rule['decision'],
            })
        class_record['slotInteractions'] = interactions


def resolve_design(root):
    root = Path(root)
    validate_core_source_records(root)
    hierarchy = read(root, 'Shared/class-hierarchy.json')['classes']
    source = read(root, 'Shared/source-acquisitions.json')
    rules = read(root, 'Shared/fighter-reconciliation-rules.json')
    policy = load_buff_policy(root)
    globals_ = read(root, 'Shared/global-design-rules.json')['rules']
    rogue = read(root, 'Shared/rogue-design.json')
    knight = read(root, 'Shared/knight-design.json')
    archer = read(root, 'Shared/archer-design.json')
    migration_plan = resolve_offer_sets(rules['approvedTierMigrationPlan'], globals_)
    warlord = read(root, 'Shared/warrior-design.json')['human']['warlord']['auxiliary']
    restored = policy['rules']['explicitOwnerOperationRestoration']
    war_cry = restored['warCry']
    reflect = restored['reflectDamage']
    trigger = policy['classOverrides']['gladiatorLionheart']
    guard = knight['shared']['guardStance']
    fortress = knight['shared']['shieldFortress']
    guards = (guard['id'], fortress['id'])
    composition = read(root, 'Shared/fighter-composition.json')
    dancer = read(root, 'Shared/dancer-singer-design.json')['approvedDarkElf']
    elf_design = read(root, 'Shared/elven-fighter-design.json')
    roster = {}
    descriptions = {}
    for directory in ['HumanFighter','DarkFighter']:
        for r in read(root, directory + '/classes.json'):
            roster[str(r['id'])] = r
        with (root / directory / 'skills.tsv').open() as f:
            for r in csv.DictReader(f, delimiter='\t'):
                descriptions.setdefault(r['id'], {})[directory] = r['description']
    skills = {k: {'name': v['names'][0], 'aliases': v['names'][1:], 'description': descriptions.get(k, {})} for k,v in source['skills'].items()}
    def choice(value):
        if isinstance(value, int):
            return str(value)
        key = str(value.get('sourceId', value.get('designKey')))
        if key not in skills:
            skills[key] = {'name':value['name'], 'design':value}
        return key
    def chain(cid):
        out = []
        while cid is not None:
            out.insert(0,cid)
            parent = hierarchy[cid]['parent']
            cid = str(parent) if parent is not None else None
        return out
    nodes = {}
    # Resolve ancestors first, regardless of object order in the input file.
    for cid, h in sorted(hierarchy.items(), key=lambda item: len(chain(item[0]))):
        c = {**h, 'name':h['name'].replace('_',' ').title(), 'ancestry':chain(cid), 'sourceRows':source['classes'].get(cid, []), 'reviewed':cid in roster}
        if cid in roster:
            r = with_template(roster[cid], composition)
            c.update({k:r[k] for k in ['name','level','weapons','armor','shield']})
            armor_rule=globals_['armorEligibility']
            if {'Light','Heavy'} <= set(c['armor']) and r['id'] not in armor_rule['dualArmorExceptionClassIds']:
                c['armor']=[a for a in c['armor'] if a!='Heavy']
            talents = [str(i) for i in replaced_talents(r, rules, choice)] if r['level']>1 else []
            if cid in rules['approvedTalentSets']:
                talents = [choice(i) for i in rules['approvedTalentSets'][cid]['choices']]
            for migration in migration_plan['approvedReviews'] + migration_plan['additionalEffectFamilyReviews']:
                if migration['classId']==r['id']:
                    talents=[choice(i) for i in migration['approvedOffers']]
            c['talents']=talents
            specialization=armor_rule['adaptiveArmorTalent']
            if specialization['designKey'] in talents:
                c['talentArmorVariants']={specialization['designKey']:specialization['variantsByClass'][cid]}

            c['tier']=r['level']+5 if r['level']>1 else 5
            excluded = set(composition['excludedNaturalIds']) | set(globals_['restingRecoveryExclusion']['ids'])
            c['natural'] = [str(sid) for sid in r['passives'] if sid not in excluded]
            for addition in composition['naturalByLineage']:
                if str(addition['rootClassId']) in c['ancestry']:
                    c['natural'] = list(dict.fromkeys(c['natural'] + list(map(str, addition['sourceIds']))))
            incompatible={str(i) for a,ids in armor_rule['incompatibleNaturalMasteries'].items() if a not in c['armor'] for i in ids}
            c['natural']=[i for i in c['natural'] if i not in incompatible]
            # No new grants from source-only matching. Selected fallbacks are represented in talents.
            c['fallbacks']=[k for k,v in policy['fallbacks'].items() if r['id'] in v.get('reviewedClassIds',[])]
            c['natural']=[i for i in c['natural'] if i not in policy['fallbacks']]
            c['natural'] += [i for i in c['fallbacks'] if policy['fallbacks'][i]['gate']=='natural']
            slots = [dict(s) for s in r['skills']]
            exclude = set(globals_['passiveConversions']['sourceIds']) | {int(x) for x in c['fallbacks']}
            exclude |= {a['skillId'] for a in rules['excludedActiveSlots'] if a['classId']==r['id']}
            # Also remove globally excluded source IDs even in legacy slots.
            slots=[s for s in slots if s['id'] not in exclude]
            apply_knight_controls(c, slots, knight, nodes, skills)
            if r['id'] in rogue['sharedControls']['classIds']:
                apply_rogue_controls({'slots': slots}, cid, rogue, source, elf_design)
            if r['id'] in warlord['classIds']:
                for index, decision in enumerate(warlord['decisions'], 1):
                    action = warlord[str(index)]
                    item = {'key': str(index), 'id': action['id'], 'decision': decision}
                    if action['type'].startswith('selected'):
                        item['talent'] = action['id']
                    slots.append(item)
            apply_human_bow(slots, r['id'], archer, slot_override)
            if r['id'] in policy['classOverrides']['dancerAuraSlots']['classIds']:
                layout = dict(dancer['layout'])
                if r['id'] not in dancer['shadows']['scope']:
                    layout.pop('R', None)
                slot_override(slots, layout, globals_['tapHold']['decision'])
                for slot in slots:
                    if slot['key'].removeprefix('Hold ') in layout:
                        sid = str(slot['id'])
                        slot['label'] = dancer['displayLabels'].get(sid, skills[sid]['name'])
                source_levels = {sid: level for ancestor in c['ancestry']
                                 for sid, _, level, *_ in source['classes'].get(ancestor, [])}
                for key, label in dancer['auraEvolution']['auxiliary'].items():
                    members = dancer['groups'][dancer['groupKeys'][key]]
                    eligible = sorted((sid for sid in members if sid in source_levels), key=source_levels.__getitem__)
                    if eligible:
                        slots.append({'key': key, 'label': label.removesuffix(' when learned'),
                                      'sequenceIds': eligible, 'sequenceName': 'dances',
                                      'decision': dancer['sequence']['decision'],
                                      'sequenceDecisions': sorted(set(dancer['sequence']['decisions'] + [
                                          dancer['auraEvolution']['historicalDecision'],
                                          dancer['auraEvolution']['decision'],
                                          dancer['sequence']['insufficientMPHandling']['decision']]))})
            if r['id'] in war_cry['activeClassIds']:
                slot_override(slots, {trigger['binding']: war_cry['sourceId']}, war_cry['ownerDecision'])
                if r['id'] == trigger['classId']:
                    if trigger['triggerSourceId'] != war_cry['sourceId']:
                        raise ValueError('Selected trigger does not match its host action')
                    c['triggeredTalents'] = {str(trigger['sourceId']): {
                        'sourceId': trigger['sourceId'], 'triggerSourceId': trigger['triggerSourceId'],
                        'durationSeconds': trigger['durationSeconds'], 'internalReuseSeconds': trigger['reuseSeconds'],
                        'decision': war_cry['ownerDecision']}}
            if r['id'] in reflect['activeClassIds']:
                sid = reflect['sourceId']
                slots[:] = [slot for slot in slots if slot.get('id') != sid]
                slots.append({'key': reflect['auxiliaryKey'], 'id': sid, 'talent': sid,
                              'decision': reflect['ownerDecision'],
                              'requiresSelectedAncestorTalent': reflect['selectedTalent']})
            evolution = policy['classOverrides']['duelistWarCry']
            if r['id'] == evolution['classId'] and not evolution['inheritedWarCryAction']:
                slots[:] = [slot for slot in slots if slot.get('id') != war_cry['sourceId']]
            for b in rogue['approvedAuxiliaryBindings']['classSpecificBuffs']:
                if r['id'] in b['classIds'] and b.get('auxiliary') is not None:
                    slots.append({'key':str(b['auxiliary']),'id':b['sourceId'],'talent':b['sourceId'],'decision':rogue['approvedAuxiliaryBindings']['decision']})
            eligible = {sid for ancestor in c['ancestry']
                        for sid, *_ in source['classes'].get(ancestor, []) if sid in guards}
            for entry in guard['acquisition']:
                if 'mobaLevel' in entry and str(entry['root']) in c['ancestry'] and c['level'] >= entry['mobaLevel']:
                    eligible.add(guard['id'])
            c['natural'] = [sid for sid in c['natural'] if sid not in set(map(str, guards))]
            if eligible:
                c['natural'].append(str(fortress['id'] if fortress['id'] in eligible else guard['id']))
            c['slots']=slots
            c['bar']=group_slots(slots)
        nodes[cid]=c
    elf_classes = elf_design['classes']
    for cid, design in sorted(elf_classes.items(), key=lambda item: item[1]['level']):
        c = nodes[cid]
        baseline, natural = lineage_base(design, c, nodes, composition)
        decision = elf_design['decision']
        c.update({key: design.get(key, baseline[key]) for key in ('weapons', 'armor', 'shield')})
        level = design['level']
        cubic_provider = design.get('cubicsFrom')
        cubics = (nodes[str(cubic_provider)].get('cubics', []) if cubic_provider is not None
                  else design.get('cubics', []))
        c.update(reviewed=True, level=level, tier=level+5 if level > 1 else 5,
                 name=design.get('name', c['name']), cubics=cubics)
        removed = set(map(str, design.get('removeNatural', [])))
        c['natural'] = list(dict.fromkeys([sid for sid in natural if sid not in removed]
                                         + list(map(str, design.get('addNatural', [])))))
        for sid in ('230', '123'):
            if c['id'] in policy['fallbacks'][sid]['reviewedClassIds'] and sid not in c['natural']:
                c['natural'].append(sid)
        c['fallbacks'] = [sid for sid in c['natural'] if sid in policy['fallbacks']]
        c['talents'] = [value if isinstance(value, str) else choice(value) for value in design.get('talents', [])]
        if 'offerGroup' in design:
            c['talents'] = offer_group(design['offerGroup'], composition, globals_, migration_plan, roster, rules)
        slots = [dict(slot) for slot in baseline.get('slots', []) if 'sequenceIds' not in slot]
        if 'auxFrom' in design:
            slots.extend(dict(slot) for slot in nodes[str(design['auxFrom'])]['slots'] if slot['key'] in AUX_KEYS)
        weapon_gate = {str(value): c['weapons'] for value in composition['singleWeaponActions']
                       if len(c['weapons']) == 1}
        weapon_gate.update(design.get('weaponsBySkill', {}))
        slot_override(slots, design['bindings'], decision, weapon_gate)
        for slot in slots:
            if slot.get('id') in design.get('selectedActions', []):
                slot['talent'] = slot['id']
        if c['id'] in rogue['sharedControls']['classIds']:
            apply_rogue_controls({'slots': slots}, cid, rogue, source, elf_design)
        groups = elf_design['songGroups']
        if c['id'] in groups['classIds']:
            source_levels = {sid: source_level for ancestor in c['ancestry']
                             for sid, _, source_level, *_ in source['classes'].get(ancestor, [])}
            for key, group in groups['bindings'].items():
                members = [sid for sid in group['members'] if sid in source_levels]
                if members:
                    slots.append({'key': key, 'label': group['label'], 'sequenceName': 'songs',
                                  'sequenceIds': sorted(members, key=source_levels.__getitem__), 'decision': groups.get('decision', decision)})
        c['slots'] = slots
        c['bar'] = group_slots(slots)
    apply_shared_archer_design(nodes, source, archer, slot_override)
    apply_approved_deflect_arrow(nodes, knight)
    # Approved shared third-tank correction. Keep the original source ancestry gate.
    vengeance = knight['shared']['vengeanceReview']
    for cid, bindings in vengeance['newBindings'].items():
        slot_override(nodes[cid]['slots'], bindings, vengeance['decision'])
        nodes[cid]['bar'] = group_slots(nodes[cid]['slots'])
    fortitude = globals_['passiveConversions']['scopedNaturalConversions']['335']
    for cid in map(str, fortitude['classIds']):
        c = nodes[cid]
        if not any(row[0] == fortitude['sourceId'] for row in c['sourceRows']):
            raise ValueError(f'Fortitude source eligibility missing for {cid}')
        c['natural'] = list(dict.fromkeys(c['natural'] + [str(fortitude['sourceId'])]))
        c['talents'] = [sid for sid in c['talents'] if sid != str(fortitude['sourceId'])]
        c['slots'] = [s for s in c['slots'] if s.get('id') != fortitude['sourceId']]
        c['bar'] = group_slots(c['slots'])
    # Explicitly approved cross-lineage corrections, with original acquisition gates.
    review = elf_design['ownerReview']
    def source_eligible(cid, sid):
        return any(row[0] == sid for ancestor in nodes[cid]['ancestry']
                   for row in source['classes'].get(ancestor, []))
    for key, field in [('acrobaticMove', 'naturalAdditions'), ('focusSkillMastery', 'restoreNatural')]:
        rule = review[key]
        for cid in map(str, rule['classIds']):
            for sid in rule[field]:
                if not source_eligible(cid, sid):
                    raise ValueError(f'Class {cid} missing source acquisition {sid}')
                if str(sid) not in nodes[cid]['natural']:
                    nodes[cid]['natural'].append(str(sid))
    bleed = review['bleed']
    for cid in map(str, bleed['classIds']):
        if not source_eligible(cid, bleed['skillId']):
            raise ValueError(f'Class {cid} missing Bleed acquisition')
        slots = nodes[cid]['slots']
        existing = [x for x in slots if x['key'] == bleed['binding']]
        if existing:
            if any(x.get('id') != bleed['skillId'] for x in existing):
                raise ValueError(f'Class {cid} conflicts with approved Bleed gesture')
            for x in existing:
                x.update(weapons=bleed['weapons'], decision=bleed['decision'])
        else:
            slots.append({'key': bleed['binding'], 'id': bleed['skillId'], 'weapons': bleed['weapons'],
                          'decision': bleed['decision']})
    mortal = review['mortalStrikeEvolution']
    for cid in map(str, mortal['secondClassIds']):
        if not source_eligible(cid, mortal['fromSkillId']):
            raise ValueError(f'Class {cid} missing Mortal Strike acquisition')
        slot_override(nodes[cid]['slots'], {mortal['binding']: mortal['fromSkillId']},
                      mortal['decision'], {str(mortal['fromSkillId']): mortal['weapons']})
    focus = review['daggerFocusPairs']
    for cid, bindings in focus['bindings'].items():
        slot_override(nodes[cid]['slots'], bindings, focus['decision'],
                      {str(sid): focus['weapons'] for sid in (355, 356, 357)})
        for slot in nodes[cid]['slots']:
            if slot.get('id') in (355, 356, 357):
                slot['exclusiveBuffGroup'] = focus['mutuallyExclusiveSourceStackType']
        if int(cid) in mortal['thirdClassIds']:
            nodes[cid].setdefault('evolutions', []).append({
                'fromSkillId': 410, 'toSkillId': 355, 'decision': mortal['decision']})
    entangle = review['plainsEntangle']
    for cid in map(str, entangle['classIds']):
        slot_override(nodes[cid]['slots'], entangle['bindings'], entangle['decision'],
                      {'30': ['Dagger']})
    sym = review['symphonyEvolution']
    nodes[str(sym['classId'])].setdefault('evolutions', []).append({
        'fromSkillId': sym['fromSkillId'], 'toSkillId': sym['toSkillId'],
        'decision': sym['decision'], 'component': 'physical damage and speed debuffs'})
    for key, class_ids in [('holyBladeExclusion', [21,100]), ('scoutCharmExclusion',[22,23,24,101,102]),
                           ('daggerUtilityExclusion',[22,23,101]), ('focusSkillMastery', review['focusSkillMastery']['classIds'])]:
        excluded = set(review[key]['excluded'])
        for cid in map(str,class_ids):
            nodes[cid]['slots'] = [s for s in nodes[cid]['slots'] if s.get('id') not in excluded]
            nodes[cid]['natural'] = [s for s in nodes[cid]['natural'] if int(s) not in excluded]
            nodes[cid]['talents'] = [s for s in nodes[cid]['talents'] if not s.isdigit() or int(s) not in excluded]
    for c in nodes.values():
        if 'slots' in c:
            c['bar'] = group_slots(c['slots'])
    excluded_symbols = set(globals_['symbolExclusion']['sourceIds'])
    uniqueness = globals_['talentUniqueness']
    family_source_ids = {int(source_id)
                         for members in uniqueness['selectedEffectFamilies'].values()
                         for source_id in members}
    for cid, c in nodes.items():
        lineage_offers = {}
        for ancestor_id in c.get('ancestry', [cid]):
            for source_id in nodes[ancestor_id].get('talents', []):
                if source_id.isdigit():
                    lineage_offers.setdefault(source_id, []).append(ancestor_id)
        repeated_identities = {source_id: offer_classes for source_id, offer_classes in lineage_offers.items()
                               if len(offer_classes) > 1}
        if repeated_identities:
            raise ValueError(f'class {cid} repeats talent identities across its ancestry: '
                             f'{repeated_identities}')
        offered = {source_id for ancestor_id in c.get('ancestry', [cid])
                   for source_id in nodes[ancestor_id].get('talents', [])
                   if source_id.isdigit() and int(source_id) in family_source_ids}
        for family, members in uniqueness['selectedEffectFamilies'].items():
            duplicate_offers = offered.intersection(map(str, members))
            if len(duplicate_offers) > 1:
                raise ValueError(f'class {cid} offers repeated {family} talent specializations: '
                                 f'{sorted(duplicate_offers)}')
    natural_only = globals_['naturalOnlyTalents']
    power_break = globals_['powerBreakExclusion']
    symbols = globals_['symbolExclusion']
    range_rule = globals_['talentRangeAmplification']
    for c in nodes.values():
        c['selectionConstraints'] = [{
            'kind': 'excluded_talents',
            'decision': natural_only['decision'],
            'sourceSkillIds': list(natural_only['sourceIds']),
            'preserveNatural': natural_only['preserveNatural'],
        }, {
            'kind': 'unique_talent_effect_family',
            'decision': uniqueness['decision'],
            'sourceSkillIds': sorted(family_source_ids),
            'effectFamilies': uniqueness['selectedEffectFamilies'],
            'naturalRanksExempt': uniqueness['naturalRanksExempt'],
        }, {
            'kind': 'excluded_active_skills',
            'decision': power_break['decision'],
            'sourceSkillIds': [power_break['sourceId']],
            'ownerCorrection': power_break['ownerCorrection'],
            'preserveSourceEvidence': power_break['preserveSourceEvidence'],
        }, {
            'kind': 'excluded_active_skills',
            'decision': symbols['decision'],
            'sourceSkillIds': list(symbols['sourceIds']),
            'rule': symbols['rule'],
        }, {
            'kind': 'no_talent_range_amplification',
            'decision': range_rule['decision'],
            'sourceSkillIds': list(range_rule['reviewedTalentSourceIds']),
            'preserveNaturalRange': range_rule['preserveNaturalRange'],
            'extraAttackRangeFromTalentSpecialization': range_rule['extraAttackRangeFromTalentSpecialization'],
            'extraSkillCastRangeFromTalentSpecialization': range_rule['extraSkillCastRangeFromTalentSpecialization'],
        }]
        if c['reviewed']:
            c['slots'] = [slot for slot in c['slots'] if slot.get('id') not in excluded_symbols]
            c['bar'] = group_slots(c['slots'])
    forbidden_talent_ids = {str(source_id) for source_id in globals_['naturalOnlyTalents']['sourceIds']}
    for cid, c in nodes.items():
        conflicting = forbidden_talent_ids.intersection(c.get('talents', []))
        if conflicting:
            raise ValueError(f'class {cid} selects natural-only talents: {sorted(conflicting)}')
        if any(slot.get('id') == power_break['sourceId'] for slot in c.get('slots', [])):
            raise ValueError(f'class {cid} binds globally excluded active skill {power_break["sourceId"]}')
        symbol_slots = {slot.get('id') for slot in c.get('slots', [])}.intersection(symbols['sourceIds'])
        if symbol_slots:
            raise ValueError(f'class {cid} binds globally excluded Symbols: {sorted(symbol_slots)}')
    for c in nodes.values():
        validate_slots(c, skills)
    apply_tap_hold_cooldown_policy(nodes, globals_['tapHold'])
    esprit = rogue['talentSpecializations']['esprit']
    decisions = {review['classId']: review['decision']
                 for review in migration_plan['additionalEffectFamilyReviews']
                 if review['canonicalSpecializationRef'] == 'rogue-design.json#talentSpecializations.esprit'
                 and esprit['sourceId'] in review['approvedOffers']}
    for class_key, class_record in nodes.items():
        class_record['talentOffers'] = []
        for offer in esprit['approvedTalentOffers']:
            if offer['classId'] != int(class_key):
                continue
            offer_decision = offer.get('decision', decisions.get(int(class_key), esprit['decisions'][0]))
            resolved_offer = {
                'sourceSkillId': esprit['sourceId'],
                'tier': offer['tier'],
                'decision': offer_decision,
            }
            if 'inheritedFromClassId' in offer:
                resolved_offer['inheritedFromClassId'] = offer['inheritedFromClassId']
            class_record['talentOffers'].append(resolved_offer)
    with (root/'fighter-gear.tsv').open() as f:
        gear=list(csv.DictReader(f,delimiter='\t'))
    return {'tattoos':read(root, 'Shared/tattoo-catalog.json'),'sourceStats':source_skill_stats(root),'gear':gear,'classes':nodes,'skills':skills,'policy':policy,'performanceCast':dancer['sequence'],'elfReview':elf_design['ownerReview'],'passiveConversions':globals_['passiveConversions'],'counts':{'classes':len(nodes),'reviewed':sum(c['reviewed'] for c in nodes.values()),'sourceSkills':len(source['skills'])},'decision':globals_['symbolExclusion']['decision']}

