# Battle Arena — OOP Practice Project

A simple turn-based battle game to practice **Inheritance, Polymorphism, Encapsulation, and Single Responsibility Principle (SRP)**.

## File Structure

```text
battle_arena/
├── character.py   # Base Character class
├── warrior.py     # Warrior class
├── mage.py        # Mage class
├── archer.py      # Archer class
├── main.py        # Runs tasks and battle loop
└── README.md      # Project documentation
```

## File Explanation

* `character.py` — Base class with name, health, attack, defense, damage, and alive status.
* `warrior.py` — Inherits `Character` and adds **+5 attack power**.
* `mage.py` — Inherits `Character` and multiplies attack power by **1.5**.
* `archer.py` — Inherits `Character` and adds **+2 attack power**.
* `main.py` — Creates characters, performs attacks, and runs the battle loop.

## Damage Formula

```text
damage = attacker_attack_power - defender_defense_power
```

## Tasks

* **Task 1:** Create Thor, Merlin, and Robin.
* **Task 2:** Perform attacks and display character status.
* **Task 3:** Thor and Merlin fight until one character dies.

## Commands

Clone the project
```
git clone https://gitlab.com/mountblue/38_3/rahul/battle-arena.git
```


Run the project:

```bash
cd battle_arena
python main.py
```

Check Python version:

```bash
python --version
```
## OOP Concepts

* **Inheritance** — Child classes inherit from `Character`.
* **Polymorphism** — Each character has a different `attack()` behavior.
* **Encapsulation** — Data and methods are grouped inside classes.
* **SRP** — Each class has a specific responsibility.
