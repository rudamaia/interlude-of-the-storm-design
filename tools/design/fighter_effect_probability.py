"""Binding C6 typed debuff probability, with effective C2 level inputs."""
import math

def effect_probability(power, *, save_bonus=1, vulnerability=1, magic=False,
                       matk=0, mdef=1, shot=1, level_dependent=False,
                       skill_level=0, attacker_level=1, target_level=1,
                       minimum=1, maximum=99, immune=False, blocked=False,
                       chance_multiplier=1):
    if immune or blocked:
        return 0.0
    if save_bonus<=0 or mdef<=0 or matk<0 or shot not in (1,2,4):
        raise ValueError("invalid effect inputs")
    rate=int(int(power)/save_bonus)
    if magic:
        rate=int(rate*14*math.sqrt(shot*matk)/mdef)
    if vulnerability!=0:
        if vulnerability<0:
            mod=1/(1-.075*vulnerability)
        else:
            mod=vulnerability*1.3
            if mod>1:
                mod=vulnerability
        rate=int(rate*max(.5,min(.9,mod)))
    if level_dependent:
        delta=(skill_level if skill_level>0 else attacker_level)-target_level
        rate+=int(math.copysign(5*math.ceil(abs(delta)/5),delta))
    rate=int(max(minimum,min(maximum,rate))*chance_multiplier)
    return max(0,min(100,rate))/100
