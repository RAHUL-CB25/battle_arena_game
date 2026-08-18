from character import Character


class Archer(Character):
    def attack(self, other_character):
        boosted_power = self.attack_power+2
        damage = max(boosted_power-other_character.defense, 0)
        print(f"{self.name} (Archer) shoots an arrow at {other_character.name} "
              f"for {damage} damage!")
        other_character.take_damage(damage)
        print(f"{other_character.name} has {other_character.health} HP remaining.")
