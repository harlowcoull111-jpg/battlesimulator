class CombatStats:
    def __init__(self, soft_attack, hard_attack, defence, breakthrough,
                 armor, piercing, hardness, initiative,
                 org, hp):
        self.soft_attack = soft_attack
        self.hard_attack = hard_attack
        self.defence = defence
        self.breakthrough = breakthrough
        self.armor = armor
        self.piercing = piercing
        self.hardness = hardness
        self.initiative = initiative
        self.org = org
        self.hp = hp

    def copy(self):
        return CombatStats(
            self.soft_attack,
            self.hard_attack,
            self.defence,
            self.breakthrough,
            self.armor,
            self.piercing,
            self.hardness,
            self.initiative,
            self.org,
            self.hp
        )
