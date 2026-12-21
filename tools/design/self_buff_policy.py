"""Design validation and a reference state resolver, not a Unity implementation."""
from pathlib import Path
import json
from collections import Counter
ROOT = Path(__file__).resolve().parents[2]

def load(root=ROOT):
    return json.loads((root/'Shared/self-buff-policy.json').read_text())

def validate(root=ROOT):
    p=load(root)
    source=json.loads((root/'Shared/source-acquisitions.json').read_text())['skills']
    resolved=json.loads((root/'Shared/resolved-source-trees.json').read_text())['classes']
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

# Exact owner-confirmed exclusion pairs, not generic family equivalence.
APPROVED_SUPPRESSION_PAIRS = {(77, 1068), (91, 1040)}

def fallback_state(eligible, active_provider_families, active_provider_ids=()):
    """Resolve automatic effects without inferring suppression from matching stats.

    eligible entries: (source_id, family, strength). The existing family
    argument remains for compatibility but has no authority to suppress.
    Only actual delivered active provider source IDs authorize the two
    owner-confirmed exclusions. This resolver is design-only, not Unity.
    """
    active_ids=set(active_provider_ids)
    result={}
    for sid,family,strength in eligible:
        if any((sid,provider) in APPROVED_SUPPRESSION_PAIRS for provider in active_ids):
            continue
        if family not in result or (strength,-sid)>(result[family][1],-result[family][0]):
            result[family]=(sid,strength)
    return result

if __name__=='__main__':
    p=validate()
    print(json.dumps(p['counts'],sort_keys=True))
