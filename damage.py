import random

def calculate_damage(attacker, defender, is_attacking):
    attack = (
        attacker.soft_attack * (1 - defender.hardness)
        + attacker.hard_attack * defender.hardness
    )

    if attacker.initiative > defender.initiative:
        attack *= 1.10

    mitigation_stat = defender.defence if is_attacking else defender.breakthrough
    mitigation = mitigation_stat / (mitigation_stat + 150)

    attack *= (1 - mitigation)
    attack *= random.uniform(0.7, 1.3)

    if defender.armor > attacker.piercing:
        attack *= 0.5

    org_loss = attack * 0.03
    hp_loss = attack * 0.01

    return org_loss, hp_loss
