"""Design validation and a reference state resolver, not a Unity implementation."""
from pathlib import Path
import json
from collections import Counter
ROOT = Path(__file__).resolve().parents[2]

def load(root=ROOT):
    return json.loads((root/'Shared/self-buff-policy.json').read_text())

def suppression_pairs(policy, source_skill_ids):
    """Validate and read exact exclusions from the canonical policy data.

    Matching an effect family never establishes exclusion. Explicit stacking
    and suppression records must be disjoint and use known source identities.
    """
    pair_policy=policy['rules']['suppressionPairPolicy']
    if pair_policy.get('requiresExactProviderId') is not True:
        raise ValueError('suppression requires exact provider identity')
    known={str(sid) for sid in source_skill_ids}
    groups={}
    for field in ('approvedExactPairs','stackedPairs'):
        rows=pair_policy.get(field)
        if not isinstance(rows,list):
            raise ValueError(f'invalid suppression pair list: {field}')
        pairs=set()
        for row in rows:
            if not isinstance(row,dict):
                raise ValueError(f'invalid suppression pair record: {field}')
            passive,provider=row.get('passive'),row.get('provider')
            if any(type(sid) is not int or str(sid) not in known
                   for sid in (passive,provider)):
                raise ValueError(f'unknown or invalid suppression pair source ID: {field}')
            pair=(passive,provider)
            if pair in pairs:
                raise ValueError(f'duplicate suppression pair: {field}: {pair}')
            pairs.add(pair)
        groups[field]=pairs
    if groups['approvedExactPairs'] & groups['stackedPairs']:
        raise ValueError('pair cannot be both suppressed and stacked')
    return groups['approvedExactPairs']

def validate(root=ROOT, *, policy=None):
    p=load(root) if policy is None else policy
    source=json.loads((root/'Shared/source-acquisitions.json').read_text())['skills']
    resolved=json.loads((root/'Shared/resolved-source-trees.json').read_text())['classes']
    suppression_pairs(p,source)
    def require(ok,msg):
        if not ok: raise ValueError(msg)
    require(p['sourceEvidence']['coverageComplete'] and
            p['sourceEvidence']['sourceSkillIdsScanned']==len(source)==p['sourceEvidence']['sourceSkillIdsExpected'], 'source coverage drift')
    inv={str(r['sourceId']):r for r in p['sourceInventory']}
    require(len(inv)==len(p['sourceInventory']), 'duplicate candidate identity')
    require(set(inv)<=set(source), 'unknown candidate identity')
    for sid,f in p['fallbacks'].items():
        require(inv[sid]['disposition']=='fallback', 'fallback not an audited candidate')
        require(f['sourceId']==int(sid) and f['operation'] in ('fallback_passive','natural_passive') and f['activationMp']==f['recurringMp']==0 and f['binding'] is None,
                'fallback operation/cost/input mismatch')
        families=f['family'] if isinstance(f['family'],list) else [f['family']]
        require(len(families)==len(set(families)) and set(families)<=set(p['families']), 'unknown family')
        expected={int(cid) for cid,node in resolved.items() if any(k.startswith(sid+':') for k in node['skills'])}
        require(set(f['sourceEligibleClassIds'])==expected, 'source eligibility drift')
        require(set(f.get('reviewedClassIds',[]))<=expected, 'reviewed class outside ancestry')
        require(f['designScope']!='source_policy_only' or not f.get('reviewedClassIds'), 'source only implicitly granted')
        for family in families:
            require(p['families'][family]['providers'], 'family with no provider')
    for k,f in p['families'].items():
        providerids=[r['sourceId'] for r in f['providers']]
        require(len(providerids)==len(set(providerids)) and all(str(i) in source for i in providerids),'unknown or duplicate provider')
        require(all(r['sourceTarget']!='TARGET_SELF' and r['sourceStats'] and
                    all(stat[1] in f['stats'] for stat in r['sourceStats']) for r in f['providers']), 'non-equivalent or self-only provider')
    require({str(r['sourceId']) for r in inv.values() if r['disposition']=='fallback'}==set(p['fallbacks']), 'unclassified candidate')
    counts=Counter(r['disposition'] for r in inv.values())
    require(p['counts']['selfAndTargetableCandidates']==len(inv) and p['counts']['uniqueRetained']==counts['retain_unique'], 'count drift')
    return p

def fallback_state(eligible, active_provider_families=(), active_provider_ids=(), *, policy=None):
    """Source-aware design reference, not a Unity buff-stack implementation.

    Eligible: (source_id, family, contribution). Preserve separate source
    effects even if they modify the same attribute. Only exact source-provider
    pairs in the canonical policy can suppress. Family arguments remain
    accepted for compatibility and cannot establish a suppression.

    Optional policy injection supports isolated validation tests; it does not
    approve a policy change or modify repository data.
    """
    p=load() if policy is None else policy
    source=json.loads((ROOT/'Shared/source-acquisitions.json').read_text())['skills']
    approved_pairs=suppression_pairs(p,source)
    active_ids=set(active_provider_ids)
    result={}
    for sid,family,strength in eligible:
        if any((sid,pid) in approved_pairs for pid in active_ids):
            continue
        result[sid]={'family':family,'strength':strength}
    return result

if __name__=='__main__':
    p=validate()
    print(json.dumps(p['counts'],sort_keys=True))
