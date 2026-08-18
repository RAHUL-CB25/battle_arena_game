from Character import Character
class Warrior(Character):
    def attack(self, other_character):
        boosted_power=self.attack_power+5
        damage=max(boosted_power-other_character.defense,0)
        print(f"{self.name} warrior  swings hard at {other_character.name}"
              f"for damage {damage} damge!")
        other_character.take_damage(damage)
        print(f"{other_character.name} has {other_character.health} HP remaining.")

        