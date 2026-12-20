"""C6 reference cadence; caps are source defaults, not MOBA policy."""
import math

def cadence(weapon_speed, dex_bonus, *, speed_multiplier=1, bow=False, dual=False, reuse_base=1500, reuse_modifier=1, cap=1500):
    if min(weapon_speed,dex_bonus,speed_multiplier)<=0 or reuse_base<0 or reuse_modifier<0 or (bow and dual):
        raise ValueError('invalid cadence input')
    speed=int(min(cap,weapon_speed*dex_bonus*speed_multiplier))
    attack=2700 if speed<2 else 470000//speed
    reuse=int(int(reuse_base*reuse_modifier)*345/speed) if bow else 0
    hits=(attack//2//2,attack//2) if dual else (attack if bow else attack//2,)
    return dict(attack_speed=speed,attack_ms=attack,reuse_ms=reuse,cycle_ms=attack+reuse,hit_times_ms=hits)

def dex_bonus(dex):
    return math.floor(100*1.009**(dex-19.360)+0.5)/100
