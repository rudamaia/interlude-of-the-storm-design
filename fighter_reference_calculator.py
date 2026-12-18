#!/usr/bin/env python3
"""Reference equipment/mastery calculator; not runtime eligibility or combat engine."""
import csv, json, math
from pathlib import Path
ROOT = Path(__file__).resolve().parent
def rows(name, sep=','):
    with (ROOT/name).open() as f: return list(csv.DictReader(f, delimiter=sep))
def load(name): return json.loads((ROOT/name).read_text())
def bonus(a,b,x): return math.floor(100*a**(x-b)+.5)/100
def effective(l):
    for a,b,c,d in [(1,10,1,20),(10,20,20,40),(20,30,40,68),(30,40,68,80)]:
        if a<=l<=b: return c+(l-a)*(d-c)/(b-a)
    raise ValueError('level outside 1..40')
def calculate(route, level, weapon_id, chest_id, shield_id=None):
    import xml.etree.ElementTree as ET
    weapons=rows('fighter-weapon-shield-baseline.tsv','\t')
    w=next(r for r in weapons if int(r['id'])==weapon_id)
    armor=next(r for r in rows('fighter-armor-complete-source.tsv','\t') if int(r['component_ids'].split('+')[0])==chest_id)
    if w['grade']!=armor['grade']: raise ValueError('reference scenario requires same grade')
    if shield_id:
        sh=next(r for r in weapons if int(r['id'])==shield_id)
        if sh['family']!='Shield' or sh['grade']!=w['grade'] or w['bodypart']!='rhand': raise ValueError('incompatible shield')
    kinds={armor['family'], {'Sword':'Sword','Blunt':'Blunt','Greatsword':'Big Sword','Polearm':'Pole','Dagger':'Dagger','Bow':'Bow','Dual':'Dual Sword'}[w['family']]}
    if shield_id: kinds.add('Shield')
    def pred(n):
        if n.tag=='using': return bool(kinds.intersection(n.attrib['kind'].split(',')))
        if n.tag=='and': return all(pred(c) for c in n)
        if n.tag=='not': return not any(pred(c) for c in n)
        raise ValueError('unknown predicate '+n.tag)
    def eligible(e): return not e['condition_xml'] or pred(ET.fromstring(e['condition_xml']))
    ranks={(int(r['skill_id']),int(r['rank'])) for r in rows('fighter-inherited-mastery-ranks.csv') if int(r['route_class_id'])==route and int(r['moba_level'])==level}
    if route not in (88,89,90,91,92,93,106,107,108,109): raise ValueError('unknown route')
    es=[e for e in load('fighter-mastery-effects.json') if (e['skill_id'],e['rank']) in ranks]
    es += [e for e in load('fighter-armor-set-effects.json') if e['chest_id']==chest_id and (not e['required_shield_id'] or e['required_shield_id']==shield_id)]
    es=[e for e in es if eligible(e)]
    def calc(stat,v):
        for e in sorted((e for e in es if e['stat']==stat),key=lambda e:int(e['order'],16)):
            x=float(e['value']); op=e['operation']
            if op=='mul': v*=x
            elif op=='add': v+=x
            elif op=='sub': v-=x
            else: raise ValueError('unknown operation '+op)
        return v
    base=(40,30,43,21,11,25) if route<100 else (41,34,32,25,12,26)
    p={k:calc(k,v) for k,v in zip(('STR','DEX','CON','INT','WIT','MEN'),base)}
    f=(89+effective(level))/100
    j=next(int(r['total_mdef']) for r in rows('fighter-jewelry-baseline.csv') if r['grade']==w['grade'])
    return dict(p, p_atk=calc('pAtk',float(w['p_atk'])*bonus(1.036,34.845,p['STR'])*f), m_atk=calc('mAtk',float(w['m_atk'])*(bonus(1.02,31.375,p['INT'])*f)**2), p_def=calc('pDef',(4+int(armor['p_def_sum']))*f), m_def=calc('mDef',j*bonus(1.01,-.06,p['MEN'])*f), shield_rate_raw=calc('rShld',float(sh['shield_rate'])) if shield_id else None)
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('route','level','weapon','chest'): p.add_argument(k,type=int)
    p.add_argument('--shield',type=int)
    a=p.parse_args()
    print(json.dumps(calculate(a.route,a.level,a.weapon,a.chest,a.shield),indent=2))
