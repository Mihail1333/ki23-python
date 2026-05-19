import random


class GameCharacter:
    def __init__(self, name, health, attack, defense, n, level=1):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.n = n
        self.level = level
        self.max_health = health

    def is_alive(self):
        return self.health > 0

    def take_damage(self, amount):
        damage = max(0, amount - self.defense)
        self.health -= damage

        if self.health < 0:
            self.health = 0

        return damage

    def heal(self, amount):
        self.health += amount

        if self.health > self.max_health:
            self.health = self.max_health

    def get_power(self):
        power = (self.attack + self.defense) * (1 + self.level * self.n / 100)
        return round(power, 2)

    def __str__(self):
        return (f"{self.name} | HP: {self.health}/{self.max_health} | "
                f"ATK: {self.attack} | DEF: {self.defense} | "
                f"LVL: {self.level} | POWER: {self.get_power()}")

    def __gt__(self, other):
        return self.get_power() > other.get_power()

    def __lt__(self, other):
        return self.get_power() < other.get_power()

    def __eq__(self, other):
        return self.get_power() == other.get_power()

    def __len__(self):
        return self.health

    def __call__(self, target):
        damage = target.take_damage(self.attack)
        print(f"{self.name} attacks {target.name} for {damage} damage")


class Mage(GameCharacter):
    def __init__(self, name, health, attack, defense, n, level=1):
        super().__init__(name, health, attack, defense, n, level)

        self.health -= 20
        self.attack += 10

        self.max_health = self.health

        self.mana = 100

    def cast_spell(self, target):
        if self.mana >= 25:
            damage = int(self.attack * 1.5)

            target.health -= damage

            if target.health < 0:
                target.health = 0

            self.mana -= 25

            print(f"{self.name} casts spell on {target.name} for {damage} damage")
        else:
            target.take_damage(self.attack)
            print(f"{self.name} has no mana and uses normal attack")

    def __str__(self):
        return super().__str__() + f" | Mana: {self.mana}"


class Archer(GameCharacter):
    def __init__(self, name, health, attack, defense, n, level=1):
        super().__init__(name, health, attack, defense, n, level)

        self.attack += 5
        self.defense -= 1

        self.arrows = 15

    def power_shot(self, target):
        if self.arrows > 0:
            damage = self.attack * 2
            real_damage = target.take_damage(damage)

            self.arrows -= 1

            print(f"{self.name} uses Power Shot on {target.name} for {real_damage} damage")
        else:
            target.take_damage(self.attack)
            print(f"{self.name} has no arrows and uses normal attack")

    def __str__(self):
        return super().__str__() + f" | Arrows: {self.arrows}"


def battle(char1, char2):
    turn = 1

    while char1.is_alive() and char2.is_alive():
        print(f"\n--- Turn {turn} ---")

        char1(char2)

        print(f"{char2.name} HP: {char2.health}")

        if not char2.is_alive():
            print(f"\n{char1.name} wins!")
            return char1

        char2(char1)

        print(f"{char1.name} HP: {char1.health}")

        if not char1.is_alive():
            print(f"\n{char2.name} wins!")
            return char2

        turn += 1


class Arena:
    def __init__(self, name):
        self.name = name
        self.characters = []

    def add_character(self, character):
        self.characters.append(character)

    def get_strongest(self):
        return max(self.characters, key=lambda x: x.get_power())

    def average_power(self):
        total = sum(character.get_power() for character in self.characters)
        return round(total / len(self.characters), 2)

    def __str__(self):
        result = f"\nArena: {self.name}\n"

        for character in self.characters:
            result += str(character) + "\n"

        return result

    def __len__(self):
        return len(self.characters)

    def __getitem__(self, index):
        return self.characters[index]


N = 8

base_hp = 100 + N * 5
base_attack = 15 + N * 2
base_defense = 5 + N


mage = Mage("Gandalf", base_hp, base_attack, base_defense, N, level=3)
archer = Archer("Legolas", base_hp, base_attack, base_defense, N, level=2)

print(mage)
print(archer)

print("\nTesting abilities:\n")

mage.cast_spell(archer)
print(archer)

archer.power_shot(mage)
print(mage)

print("\nComparison:")

print("Mage stronger:", mage > archer)
print("Archer weaker:", archer < mage)

print("\nBattle starts!")

winner = battle(mage, archer)

arena = Arena("Fantasy Arena")

arena.add_character(mage)
arena.add_character(archer)

arena.add_character(
    Mage("Merlin", base_hp, base_attack, base_defense, N, level=5)
)

arena.add_character(
    Archer("Robin", base_hp, base_attack, base_defense, N, level=4)
)

print(arena)

print("Strongest character:")
print(arena.get_strongest())

print("\nAverage power:", arena.average_power())

print("\nCharacter by index:")
print(arena[0])