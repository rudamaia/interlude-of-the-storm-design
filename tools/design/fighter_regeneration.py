"""Conditional regeneration bonuses, separate from natural equipment-adjusted rates."""
from fighter_reference_calculator import rows

def regeneration(route, level, natural_hp, natural_mp, *, in_combat=False, running=False, talents=(), in_base=False, max_hp=None, max_mp=None):
    if route not in (88,89,90,91,92,93,106,107,108,109) or not 1<=level<=40:
        raise ValueError('invalid route or level')
    allowed={'Fast HP Recovery': (88,89), 'Focus Mind': (90,91), 'Esprit': (93,)}
    for t in talents:
        if t not in allowed or route not in allowed[t] or level < (25 if t=='Esprit' else 15):
            raise ValueError('ineligible regeneration talent: '+t)
    if in_base:
        if max_hp is None or max_mp is None: raise ValueError('base requires maxima')
        return max_hp/10,max_mp/10
    active=set(talents)
    if route<100 and not in_combat: active.add('Relax')
    if not running: active.discard('Esprit')
    ranks={}
    for r in rows('fighter-regeneration-passives.csv'):
        if r['skill'] in active and int(r['effective_min_moba_level'])<=level:
            if int(r['rank'])>int(ranks.get(r['skill'],{'rank':0})['rank']): ranks[r['skill']]=r
    return (natural_hp+sum(float(r['hp_per_second']) for r in ranks.values()),
            natural_mp+sum(float(r['mp_per_second']) for r in ranks.values()))
