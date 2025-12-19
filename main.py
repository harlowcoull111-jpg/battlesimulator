from stats import CombatStats
from battle import run_battle

attacker_template = CombatStats(
    soft_attack=80,
    hard_attack=10,
    defence=100,
    breakthrough=100,
    armor=0,
    piercing=10,
    hardness=0,
    initiative=1,
    org=40,
    hp=250
)

defender_template = CombatStats(
    soft_attack=80,
    hard_attack=10,
    defence=100,
    breakthrough=90,
    armor=0,
    piercing=10,
    hardness=0,
    initiative=1,
    org=40,
    hp=250
)

wins = {"attacker": 0, "defender": 0}

for _ in range(1000):
    attacker = attacker_template.copy()
    defender = defender_template.copy()

    winner, _ = run_battle(attacker, defender)
    wins[winner] += 1

print(f"Attacker {wins['attacker'] / 10}% win chance")
print(f"Defender {wins['defender'] / 10}% win chance")
