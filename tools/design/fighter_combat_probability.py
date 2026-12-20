"""C6 source probability reference; geometry and MOBA policy remain external."""
from math import sqrt,ceil
from fighter_cadence import dex_bonus

def accuracy_evasion(dex,level,accuracy_delta=0,evasion_delta=0):
    base=6*sqrt(dex)+level+max(0,level-69)+max(0,level-77)
    return int(base+accuracy_delta),int(base+evasion_delta)

def condition_multiplier(position='front',height_delta=0,night=False):
    return max(0,(100+{'front':0,'side':5,'back':10}[position]+(3 if height_delta>50 else -3 if height_delta< -50 else 0)-(10 if night else 0))/100)

def hit_probability(accuracy,evasion,multiplier=1):
    threshold=max(200,min(980,int((80+2*(accuracy-evasion))*10*multiplier)))
    return (threshold+1)/1000

def critical_rate(weapon_critical,dex,multiplier=1,flat=0,cap=500):
    return min(cap,int(int((weapon_critical*dex_bonus(dex)*10*multiplier+flat)*10+0.5)/10))

def shield_probability(modified_rate,dex,*,bow=False,facing_eligible=True,aegis=False):
    if not facing_eligible and not aegis:return 0
    return max(0,min(100,ceil(modified_rate*dex_bonus(dex)*(1.3 if bow else 1))))/100
