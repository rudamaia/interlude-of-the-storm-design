"""Generate illustrative on-time grade progression, not legal loadout policy."""
import csv, sys
from fighter_reference_calculator import calculate, effective
routes=(88,89,90,91,92,93,106,107,108,109)
grades=('NG','D','C','B','A','S')
weapons={
'Sword':(68,2499,135,79,2500,6364),
'Pole':(16,297,299,97,8683,6370),
'Dagger':(217,225,228,234,8682,6367),
'Bow':(273,280,286,287,8684,7575),
'Dual':(68,2499,2582,2626,5706,6580)}
heavy=(26,352,356,2381,365,6373)
light=(23,395,400,2392,2395,6379)
shields=(625,2493,2497,110,641,6377)
def generate():
    for route in routes:
        for level in range(1,41):
            g=sum(level>=x for x in (10,20,30,35,40))
            tank=route in (90,91,106)
            family='Dual' if route in (88,107) else 'Pole' if route==89 else 'Dagger' if route in (93,108) else 'Bow' if route in (92,109) else 'Sword'
            if level<10 and family=='Pole': family='Sword'
            if level<20 and family=='Dual': family='Sword'
            w=weapons[family][g]
            a=(heavy if tank or route in (89,107) else light)[g]
            s=shields[g] if tank else None
            yield dict(route=route,level=level,effective_l2=effective(level),grade=grades[g],weapon_id=w,chest_id=a,shield_id=s,**calculate(route,level,w,a,s))
if __name__=='__main__':
    records=list(generate())
    assert len(records)==400
    writer=csv.DictWriter(sys.stdout,fieldnames=list(records[0]))
    writer.writeheader()
    writer.writerows(records)
