from damage import calculate_damage

def run_battle(attacker, defender):
    ticks = 0

    while attacker.org > 0 and defender.org > 0:
        ticks += 1

        a_org, a_hp = calculate_damage(attacker, defender, True)
        d_org, d_hp = calculate_damage(defender, attacker, False)

        defender.org -= a_org
        defender.hp -= a_hp

        attacker.org -= d_org
        attacker.hp -= d_hp

    winner = "attacker" if defender.org <= 0 else "defender"
    return winner, ticks
