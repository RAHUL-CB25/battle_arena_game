class Character:
    def __init__(self, name, health, attack_power, defense):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.defense = defense

    def attack(self, other_character):
        damage = max(self.attack_power-other_character.defense, 0)
        print(f"{self.name} attacks {other_character.name} for {damage} damage!")
        other_character.take_damage(damage)

    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0

    def is_alive(self):
        return self.health > 0

    def __str__(self):
        return (f" Name : {self.name}  HEALTH: {self.health}  "
                f"ATK _POWER:{self.attack_power} DEFENSE: {self.defense}")
