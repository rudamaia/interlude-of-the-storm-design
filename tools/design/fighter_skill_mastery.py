"""Skill Mastery probability and canonical MOBA eligibility."""
import math

def mastery_probability(strength, mastery=2):
    bonus=math.floor(100*1.036**(strength-34.845)+.5)/100
    return max(0,min(100,math.ceil(mastery*bonus)))/100

def mastery_result(strength, roll, *, selected=True, ultimate=False,
                   toggle=False, summon=False, resurrection=False,
                   self_buff=False, hard_cc=False):
    if not selected or ultimate or toggle or summon or resurrection:
        return "none"
    if not 0<=roll<100:
        raise ValueError("roll must be in [0,100)")
    if roll>=100*mastery_probability(strength):
        return "none"
    return "double_duration" if self_buff and not hard_cc else "reset_slot"
