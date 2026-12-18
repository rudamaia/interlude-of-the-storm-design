"""C6 dagger blow arithmetic with resolved modifiers; not MOBA policy."""
from math import ceil,trunc
from fighter_cadence import dex_bonus

def blow_probability(base_chance,dex,multiplier=1):
    # Java integer division truncates toward zero.
    return min(100,max(0,ceil(base_chance*(1+trunc((dex-20)/100))*multiplier)))/100

def skill_critical_probability(base_rate,dex):
    return min(1000,max(0,ceil(base_rate*10*dex_bonus(dex))))/1000

def blow_damage(patk,pdef,power,*,soulshot=False,ssboost=0,critical=True,crit_vulnerability=1,crit_flat=0,vicious_flat=0,crit_multiplier=1,skill_critical=False,shield_def=0,blocked=False,weapon_vulnerability=1,random_percent=0,armor_divisor=1):
    if pdef<=0 or armor_divisor<=0: raise ValueError('invalid defence')
    damage=patk*(2 if soulshot else 1)
    if critical:
        damage=damage*crit_vulnerability+crit_flat
        if damage>1: damage+=vicious_flat
    damage+=power*(ssboost if soulshot and ssboost>0 else 1)
    if skill_critical: damage*=2
    damage*=70/(pdef+(shield_def if blocked else 0))
    if critical: damage*=crit_multiplier
    return max(1,damage*weapon_vulnerability*(1+random_percent/100)/armor_divisor)
