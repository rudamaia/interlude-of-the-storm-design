"""Shared, deterministic design composition for wiki and future consumers.

This module resolves design records only; it does not certify runtime readiness.
"""
import csv
import json
from pathlib import Path
from source_records import validate_core_source_records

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

def slot_override(slots, bindings, decision, weapons=None):
    for key,val in bindings.items():
        slots[:] = [s for s in slots if s['key'] not in (key,'Hold '+key)]
        for mode,name in (val.items() if isinstance(val,dict) else [('tap',val)]):
            if name is None: continue
            slot = {'key': ('Hold ' if mode=='hold' else '')+key, 'decision':decision}
            if isinstance(name,int): slot['id']=name
            else: slot['label']=name
            if weapons and str(name) in weapons:
                allowed = weapons[str(name)]
                slot['weapons'] = [allowed] if isinstance(allowed, str) else list(allowed)
            slots.append(slot)

def apply_shared_archer_design(nodes, source, archer, slot_override):
    # Resolve shared Archer controls after racial inheritance and legacy overlays.
    shared_bow = archer['shared']['bowProgression']
    for class_id in shared_bow['classIds']:
        cid = str(class_id)
        c = nodes[cid]
        slots = c['slots']
        excluded = {56, 19, 101, 343, 354, *shared_bow['excludedSourceIds']}
        if class_id in (37, 109):
            excluded.update(archer['darkOverrides']['excludedSourceIds'])
            excluded.add(314)
        slots[:] = [slot for slot in slots if slot.get('id') not in excluded]
        third = class_id in (92, 102, 109)
        bindings = {'Q': shared_bow['bindings']['Q'],
                    'W': shared_bow['bindings']['W'] if third else shared_bow['bindings']['W']['tap']}
        if class_id in (37, 109):
            bindings['Q'] = {'tap': bindings['Q'], 'hold': 314}
        if third:
            tap_e = next((slot.get('id') for slot in slots if slot['key'] == 'E'), None)
            bindings['E'] = {'tap': tap_e, **shared_bow['bindings']['E']}
        slot_override(slots, bindings, 299, {str(sid): ['Bow'] for sid in (19, 101, 314, 343, 354)})
        if class_id in (9, 92):
            # Selected talent 131 has no repeatable auxiliary cast after #302.
            slots[:] = [slot for slot in slots if slot.get('id') != 131]
        # Decisions 300 and 301: original source rank eligibility, never a free grant to a
        # source-ineligible class. Inherited acquisition is checked across ancestry.
        resource = archer['shared']['resourcePassiveConversion']
        assert class_id in resource['classIds']
        acquired = {row[0] for ancestor in c['ancestry']
                    for row in source['classes'].get(ancestor, [])}
        for sid in resource['sourceIds']:
            if sid in acquired and str(sid) not in c['natural']:
                c['natural'].append(str(sid))
        # Original active buttons are retired, not their source XML evidence.
        # Leave Pain (417) and Rapid Fire (413) untouched, including unique slots.
        # Blessing (416) is source-eligible only on Human/Elf Archer ancestry.
        slots[:] = [slot for slot in slots if slot.get('id') not in resource['sourceIds']]
        c['resourcePassiveRanks'] = {
            str(sid): [(row[1], row[2], int(ancestor))
                       for ancestor in c['ancestry']
                       for row in source['classes'].get(ancestor, []) if row[0] == sid]
            for sid in resource['sourceIds'] if sid in acquired
        }
        c['bar'] = group_slots(slots)

def apply_approved_deflect_arrow(nodes, design):
    rule = design['humanOverrides']['deflectArrowActiveBuff']
    eligible = {str(class_id) for class_id in rule['classIds']}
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
        class_record['bar'] = group_slots(slots)


def apply_tap_hold_cooldown_policy(nodes):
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
                'cooldownPolicy': 'independent',
                'decision': 254,
            })
        class_record['slotInteractions'] = interactions


def resolve_design(root):
    root = Path(root)
    validate_core_source_records(root)
    hierarchy = read(root, 'Shared/class-hierarchy.json')['classes']
    source = read(root, 'Shared/source-acquisitions.json')
    rules = read(root, 'Shared/fighter-reconciliation-rules.json')
    policy = read(root, 'Shared/self-buff-policy.json')
    globals_ = read(root, 'Shared/global-design-rules.json')['rules']
    rogue = read(root, 'Shared/rogue-design.json')
    knight = read(root, 'Shared/knight-design.json')
    archer = read(root, 'Shared/archer-design.json')
    human_bow = archer['humanOverrides']['bowProgression']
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
    dance_id_by_name = {skill['name']: int(sid) for sid, skill in skills.items() if skill['name'].startswith('Dance of ')}
    dance_group_keys = {'1': 'fighter', '2': 'sustain', '3': 'mage', '4': 'defense'}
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
    for cid, h in hierarchy.items():
        c = {**h, 'name':h['name'].replace('_',' ').title(), 'ancestry':chain(cid), 'sourceRows':source['classes'].get(cid, []), 'reviewed':cid in roster}
        if cid in roster:
            r=roster[cid]
            c.update({k:r[k] for k in ['name','level','weapons','armor','shield']})
            armor_rule=globals_['armorEligibility']
            if {'Light','Heavy'} <= set(c['armor']) and r['id'] not in armor_rule['dualArmorExceptionClassIds']:
                c['armor']=[a for a in c['armor'] if a!='Heavy']
            talents = [choice(i) for i in r['talents']] if r['level']>1 else []
            if cid in rules['approvedTalentSets']:
                talents = [choice(i) for i in rules['approvedTalentSets'][cid]['choices']]
            for replacement in rules['approvedIndividualTalentReplacements']:
                if replacement['classId']==r['id'] and str(replacement['legacyVacancyId']) in talents:
                    talents[talents.index(str(replacement['legacyVacancyId']))]=choice(replacement['choice'])
            for migration in rules['approvedTierMigrationPlan']['approvedReviews']+rules['approvedTierMigrationPlan']['additionalEffectFamilyReviews']:
                if migration['classId']==r['id']:
                    talents=[choice(i) for i in migration['approvedOffers']]
            c['talents']=talents
            specialization=armor_rule['adaptiveArmorTalent']
            if specialization['designKey'] in talents:
                c['talentArmorVariants']={specialization['designKey']:specialization['variantsByClass'][cid]}

            c['tier']=r['level']+5 if r['level']>1 else 5
            c['natural']=[str(x) for x in r['passives'] if x not in {194,173,195,418,239,1320,1405,*globals_['restingRecoveryExclusion']['ids']}]
            if cid in ('31','32','33','34','35','36','37','106','107','108','109'):
                c['natural']=list(dict.fromkeys(c['natural']+['294']))
            if cid in ('35','36','37','108','109'):
                c['natural']=list(dict.fromkeys(c['natural']+['193','113']))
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
            continuity=knight['humanOverrides']['powerStrikeContinuity']
            if cid in continuity['bindings']:
                slot_override(slots,continuity['bindings'][cid],continuity['decision'])
                for slot in slots:
                    if slot.get('id')==3:
                        slot['weapons']=continuity['weaponRequirement']['3']
            if cid in ('7','35'):
                slot_override(slots,rogue['approvedMainBarBindings']['bindings'][cid],277,rogue['approvedMainBarBindings']['weapons'])
            if cid in ('32','33','106'):
                for key in ['palus','shillien','templar']:
                    item=knight['darkOverrides'][key]
                    if item['classId']==r['id']:
                        slot_override(slots,item.get('bindings',{'E':item.get('E')}),item.get('decision',251))
            if cid=='33':
                for s in slots:
                    if s['key'] in ('W','Hold W'): s['decision']=244
                    elif s['key']=='E': s.update(decision=245,id=401,label='Judgment (evolui Sting)')
                    elif s['key'] in ('D','Hold D'): s['decision']=242
                    elif s['key'] in ('R','Hold R'): s['decision']=246
            if cid=='106':
                # W/D inherit approved SK evolutions; R explicitly applies to both (#246).
                slot_override(slots,{'Q':{'tap':28,'hold':18},'W':{'tap':122,'hold':129},
                                     'D':{'tap':105,'hold':289},'R':{'tap':402,'hold':279}},246)
                # Cite the specific decisions instead of attributing all inherited slots to #246.
                for s in slots:
                    if s['key']=='Q': s['decision']=240
                    elif s['key']=='Hold Q': s.pop('decision',None)
                    elif s['key'] in ('W','Hold W'): s['decision']=244
                    elif s['key'] in ('D','Hold D'): s['decision']=242
            if cid in ('3','89'):
                # Approved auxiliary inputs; not retired or auto-compacted by #280.
                slots.extend([{'key':'1','id':317,'decision':182},
                              {'key':'2','id':130,'talent':130,'decision':187}])
            if cid in ('9','92'):
                bindings = {**human_bow['sharedBindings'], **human_bow['overrides'][cid]}
                bow_attacks = {str(sid): ['Bow'] for sid in (19,24,101,313,343,354)}
                slot_override(slots, bindings, human_bow['decision'], bow_attacks)
                for slot in slots:
                    if slot.get('id') in human_bow['selectedActions']:
                        slot['talent'] = slot['id']
            if cid in ('34','107'):
                layout=dict(dancer['layout'])
                if cid=='34':
                    layout.pop('R',None)
                slot_override(slots,layout,254)
                source_levels = {sid: level for ancestor in c['ancestry']
                                 for sid, _, level, *_ in source['classes'].get(ancestor, [])}
                for key, label in dancer['auraEvolution']['auxiliary'].items():
                    members = [dance_id_by_name[name] for name in dancer['groups'][dance_group_keys[key]]]
                    eligible = sorted((sid for sid in members if sid in source_levels), key=source_levels.__getitem__)
                    if eligible:
                        slots.append({'key': key, 'label': label.removesuffix(' when learned'),
                                      'sequenceIds': eligible, 'sequenceName': 'dances',
                                      'decision': dancer['sequence']['decision'],
                                      'sequenceDecisions': sorted(set(dancer['sequence']['decisions'] + [
                                          dancer['auraEvolution']['historicalDecision'],
                                          dancer['auraEvolution']['decision'],
                                          dancer['sequence']['insufficientMPHandling']['decision']]))})
            # Reconcile individually approved owner designs superseded accidentally
            # by the delegated blanket fallback policy #292.
            if cid in ('1','2'):
                # #24: War Cry remains E as an active 60s/180s power window.
                slot_override(slots, {'E':78}, 24)
                if cid=='2':
                    # Gladiator Lionheart remains a chosen talent and triggers
                    # from War Cry; no duplicate E action or extra P.Atk.
                    c['triggeredTalents']={'287':{'sourceId':287,'triggerSourceId':78,
                        'durationSeconds':60,'internalReuseSeconds':900,'decision':24}}
            if cid in ('6','91'):
                # #190: selected Reflect Damage is a 60s/90s active buff,
                # original 10/15/20% strength; no inherited extra talent offer.
                slots[:] = [slot for slot in slots if slot.get('id') != 86]
                slots.append({'key':'1','id':86,'talent':86,'decision':190,
                              'requiresSelectedAncestorTalent':True})
            if cid=='88':
                # #14: Duelist retains Master of Combat instead of an extra E cast.
                slots[:] = [slot for slot in slots if slot.get('id') != 78]
            for b in rogue['approvedAuxiliaryBindings']['classSpecificBuffs']:
                if r['id'] in b['classIds'] and b.get('auxiliary') is not None:
                    slots.append({'key':str(b['auxiliary']),'id':b['sourceId'],'talent':b['sourceId'],'decision':275})
            # Decision 302: Hawk Eye remains a level-25 talent choice; it is a
            # passive only *when selected*. Never add 131 to unconditional natural.
            if cid in ('9','92') and '131' in c['talents']:
                c['selectedPassiveTalents'] = [131]
            # Only previously present natural defense conversions, plus inherited approved guard.
            eligible_guard = {sid for a in c['ancestry'] for sid, *_ in source['classes'].get(a, []) if sid in (288,322)}
            if 4 in [int(a) for a in c['ancestry']]:
                eligible_guard.add(288)  # approved Human Knight ancestry exception
            c['natural']=[i for i in c['natural'] if i not in ('288','322')]
            if eligible_guard:
                c['natural'].append(str(max(eligible_guard)))
            # Links resolve to the shared identity where the approved label is exact.
            # Composite abilities retain a descriptive label instead of inventing source IDs.
            ids_by_name = {}
            for sid, skill in skills.items():
                ids_by_name.setdefault(skill['name'].casefold(), []).append(sid)
            for slot in slots:
                if 'label' in slot:
                    matches=ids_by_name.get(slot['label'].casefold(), [])
                    if len(matches)==1 and matches[0].isdigit():
                        slot['id']=int(matches[0])
            for slot in slots:
                if slot.get('label')=='Demonic Blade Dance + Poison': slot['id']=408
                if slot.get('label')=='Dance of Shadows': slot['id']=366
            c['slots']=slots
            c['bar']=group_slots(slots)
        nodes[cid]=c
    elf_classes = elf_design['classes']
    for cid, design in sorted(elf_classes.items(), key=lambda item: item[1]['level']):
        c = nodes[cid]
        baseline = nodes[str(design['kitFrom'])]
        natural = nodes[str(design['naturalFrom'])] if 'naturalFrom' in design else nodes[str(c['parent'])]
        decision = elf_design['decision']
        c.update({key: design.get(key, baseline[key]) for key in ('weapons', 'armor', 'shield')})
        level = design['level']
        c.update(reviewed=True, level=level, tier=level+5 if level > 1 else 5,
                 name=design.get('name', c['name']), cubics=design.get('cubics', []))
        removed = set(map(str, design.get('removeNatural', [])))
        c['natural'] = list(dict.fromkeys([sid for sid in natural['natural'] if sid not in removed]
                                         + list(map(str, design.get('addNatural', [])))))
        c['fallbacks'] = [sid for sid in c['natural'] if sid in policy['fallbacks']]
        c['talents'] = [value if isinstance(value, str) else choice(value) for value in design.get('talents', [])]
        if 'talentsFrom' in design:
            c['talents'] = nodes[str(design['talentsFrom'])]['talents'].copy()
        slots = [dict(slot) for slot in baseline['slots'] if 'sequenceIds' not in slot]
        if 'auxFrom' in design:
            slots.extend(dict(slot) for slot in nodes[str(design['auxFrom'])]['slots'] if slot['key'] in AUX_KEYS)
        weapon_gate = {str(value): c['weapons'] for value in (12, 19, 24, 30, 263, 321, 343, 344, 354, 355, 369, 413, 446)
                       if len(c['weapons']) == 1}
        weapon_gate.update(design.get('weaponsBySkill', {}))
        slot_override(slots, design['bindings'], decision, weapon_gate)
        for slot in slots:
            if slot.get('id') in design.get('selectedActions', []):
                slot['talent'] = slot['id']
        groups = elf_design['songGroups']
        if c['id'] in groups['classIds']:
            source_levels = {sid: source_level for ancestor in c['ancestry']
                             for sid, _, source_level, *_ in source['classes'].get(ancestor, [])}
            for key, group in groups['bindings'].items():
                members = [sid for sid in group['members'] if sid in source_levels]
                if members:
                    slots.append({'key': key, 'label': group['label'], 'sequenceName': 'songs',
                                  'sequenceIds': sorted(members, key=source_levels.__getitem__), 'decision': decision})
        c['slots'] = slots
        c['bar'] = group_slots(slots)
    apply_shared_archer_design(nodes, source, archer, slot_override)
    apply_approved_deflect_arrow(nodes, knight)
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
    apply_tap_hold_cooldown_policy(nodes)
    esprit = read(root, 'Shared/rogue-design.json')['talentSpecializations']['esprit']
    for class_key, class_record in nodes.items():
        class_record['talentOffers'] = []
        for offer in esprit['approvedTalentOffers']:
            if offer['classId'] != int(class_key):
                continue
            offer_decision = offer.get('decision', 291 if int(class_key) in (36, 37) else 195)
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
    return {'tattoos':read(root, 'Shared/tattoo-catalog.json'),'sourceStats':source_skill_stats(root),'gear':gear,'classes':nodes,'skills':skills,'policy':policy,'performanceCast':dancer['sequence'],'passiveConversions':globals_['passiveConversions'],'counts':{'classes':len(nodes),'reviewed':sum(c['reviewed'] for c in nodes.values()),'sourceSkills':len(source['skills'])},'decision':globals_['symbolExclusion']['decision']}

