"""Binding initial Fighter magic balance."""
import math
def magic_stats(wit, *, speed_multiplier=1, crit_multiplier=1):
    b=math.floor(100*1.05**(wit-20)+.5)/100
    return min(1999,int(333*b*speed_multiplier)), min(300,int(5*b*crit_multiplier))/1000

def magic_damage(matk,mdef,power,*,shot=1,vulnerability=1,critical=False):
    if mdef<=0 or matk<0 or power<0 or shot not in (1,2,4):
        raise ValueError("invalid magic damage inputs")
    return 91*math.sqrt(matk*shot)/mdef*power*vulnerability*(3 if critical else 1)

def heal(power,missing_hp,*,shot=1,effectiveness=1,kind="ordinary",max_hp=0):
    if kind=="percent": amount=max_hp*power/100
    elif kind=="static": amount=power
    elif kind=="ordinary": amount=power*{1:1,2:1.3,4:1.5}[shot]*effectiveness
    else: raise ValueError("unknown heal kind")
    return max(0,min(missing_hp,amount))

def drain(damage,target_hp,missing_hp,absorb_part,absorb_abs=0):
    return max(0,min(missing_hp,absorb_abs+absorb_part*min(int(damage),target_hp)))
