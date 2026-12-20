"""Pinned C6 ordinary skill timing reference; not runtime policy."""
def skill_timing(hit_ms,cool_ms,reuse_ms,speed,*,reuse_modifier=1,magic=False,spiritshot=False,static_hit=False,static_reuse=False,effect_while_casting=False,force_buff=False,potion=False,mastery_reset=False):
    if speed<=0 or min(hit_ms,cool_ms,reuse_ms,reuse_modifier)<0:
        raise ValueError("invalid timing inputs")
    hit,cool=int(hit_ms),int(cool_ms)
    if not (static_hit or effect_while_casting or force_buff):
        hit=int(hit*333/speed)
        cool=int(cool*333/speed)
    if magic and spiritshot and not static_hit and not potion:
        hit=int(.70*hit)
        cool=int(.70*cool)
    reuse=int(reuse_ms)
    if mastery_reset:
        reuse=0
    elif not (static_reuse or potion):
        reuse=int(reuse*reuse_modifier)
        reuse=int(reuse*(333.0/speed))
    return dict(hit_ms=hit,recovery_ms=cool,reuse_ms=reuse,execution_ms=hit+cool)
