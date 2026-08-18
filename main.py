from warrior import Warrior
from archer import Archer
from mage import Mage


def main():
    thor = Warrior(name='Thor', health=120, attack_power=25, defense=10)
    merlin = Mage(name='Merlin', health=80, attack_power=35, defense=5)
    robin = Archer(name='Robin', health=100, attack_power=20, defense=8)

    print(" ***Task 1: Characters Created*** ")
    print(thor)
    print(merlin)
    print(robin)

    print("\n ***Task 2: Battle Time** \n")
    thor.attack(merlin)
    print(thor)
    print(merlin)
    print(f" Is {merlin.name} dead? {not merlin.is_alive()}\n")

    merlin.attack(thor)
    print(merlin)
    print(thor)
    print(f" Is {thor.name} dead? {not thor.is_alive()}\n")

    robin.attack(merlin)
    print(robin)
    print(merlin)
    print(f" {merlin.name} dead? {not merlin.is_alive()}\n")

    print("\n ***Task 3: Battle Time**")
    print(f"\n{thor.name} VS {merlin.name}: Fight to the death! ")
    thor = Warrior(name='Thor', health=120, attack_power=25, defense=10)
    merlin = Mage(name='Merlin', health=80, attack_power=35, defense=5)
    while thor.is_alive() and merlin.is_alive():
        thor.attack(merlin)
        if not merlin.is_alive():
            print(f"{merlin.name} died!")
            print(f"{thor.name} wins!")
            break
        merlin.attack(thor)
        if not thor.is_alive():
            print(f"{thor.name} died!")
            print(f"{merlin.name} wins!")
            break


if __name__ == "__main__":
    main()
