"""Physical damage reference with explicit resolved modifiers, not runtime policy."""
def physical_damage(patk,pdef,*,power=0,soulshot=False,ssboost=0,critical=False,crit_multiplier=1,crit_vulnerability=1,crit_flat=0,shield_def=0,blocked=False,perfect=False,random_roll=0.5,weapon_vulnerability=1,armor_divisor=1,pvp_multiplier=1):
    if pdef<=0 or armor_divisor<=0 or not 0<=random_roll<1: raise ValueError('invalid damage inputs')
    damage=patk*(2 if soulshot else 1)+power*(ssboost if soulshot and ssboost>0 else 1)
    if critical: damage=damage*(1+crit_multiplier)*crit_vulnerability+crit_flat
    damage=70*damage/(pdef+(shield_def if blocked else 0))
    damage*=weapon_vulnerability*(1+random_roll/10)/armor_divisor
    if blocked and perfect: damage=1
    return (max(1,damage) if damage>0 else 0)*pvp_multiplier
