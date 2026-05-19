"""
╔══════════════════════════════════════════════════════════════╗
║        Автоматичні тести для Лабораторної роботи №3          ║
║                   RPG Battle Arena                           ║
╠══════════════════════════════════════════════════════════════╣
║  Як користуватися:                                           ║
║  1. Назвіть свій файл з кодом: lab3.py                       ║
║  2. Покладіть test_lab3.py в ту саму папку                   ║
║  3. У lab3.py на верхньому рівні створіть змінну:            ║
║         N = <ваш номер з таблиці>                            ║
║  4. Запустіть:  python test_lab3.py                          ║
╚══════════════════════════════════════════════════════════════╝
"""

import unittest
import sys
import math
import importlib

# ─────────────────────────────────────────────
#  Довідкові дані (з умови лабораторної)
# ─────────────────────────────────────────────

CLASS_PAIRS_POOL = [
    ("Warrior", "Mage"),
    ("Archer",  "Healer"),
    ("Rogue",   "Paladin"),
    ("Warrior", "Archer"),
    ("Mage",    "Rogue"),
    ("Paladin", "Healer"),
    ("Warrior", "Paladin"),
    ("Mage",    "Archer"),
    ("Healer",  "Rogue"),
    ("Archer",  "Paladin"),
    ("Warrior", "Healer"),
    ("Mage",    "Paladin"),
    ("Archer",  "Rogue"),
    ("Warrior", "Rogue"),
    ("Mage",    "Healer"),
]

CLASS_INFO = {
    "Warrior": {
        "ua": "Воїн",
        "hp_mod": 30, "atk_mod": 0, "def_mod": 3,
        "attr": "weapon_type", "attr_type": str,
        "ability": "war_cry", "ability_takes_target": False,
    },
    "Mage": {
        "ua": "Маг",
        "hp_mod": -20, "atk_mod": 10, "def_mod": 0,
        "attr": "mana", "attr_type": (int, float),
        "ability": "cast_spell", "ability_takes_target": True,
    },
    "Archer": {
        "ua": "Лучник",
        "hp_mod": 0, "atk_mod": 5, "def_mod": -1,
        "attr": "arrows", "attr_type": (int, float),
        "ability": "power_shot", "ability_takes_target": True,
    },
    "Healer": {
        "ua": "Цілитель",
        "hp_mod": 40, "atk_mod": 0, "def_mod": 2,
        "attr": "heal_power", "attr_type": (int, float),
        "ability": "healing", "ability_takes_target": True,
    },
    "Rogue": {
        "ua": "Розбійник",
        "hp_mod": -15, "atk_mod": 7, "def_mod": 0,
        "attr": "crit_chance", "attr_type": (int, float),
        "ability": "sneak_attack", "ability_takes_target": True,
    },
    "Paladin": {
        "ua": "Паладін",
        "hp_mod": 25, "atk_mod": 0, "def_mod": 5,
        "attr": "holy_power", "attr_type": (int, float),
        "ability": "divine_strike", "ability_takes_target": True,
    },
}


def get_pair(n):
    return CLASS_PAIRS_POOL[(n - 1) % 15]


# ─────────────────────────────────────────────
#  Імпорт студентського модуля
# ─────────────────────────────────────────────

try:
    import lab3 as student
except ImportError:
    print("\n❌ Не знайдено файл lab3.py!")
    print("   Переконайтеся, що ваш файл називається lab3.py")
    print("   і лежить в тій самій папці, що й test_lab3.py\n")
    sys.exit(1)

# Зчитуємо N
if not hasattr(student, "N"):
    print("\n❌ У файлі lab3.py не знайдено змінну N!")
    print("   Додайте на верхній рівень файлу: N = <ваш номер>\n")
    sys.exit(1)

N = student.N
if not isinstance(N, int) or not (1 <= N <= 18):
    print(f"\n❌ N = {N} — некоректне значення! Має бути ціле число від 1 до 18.\n")
    sys.exit(1)

# Базові параметри для даного N
BASE_HP  = 100 + N * 5
BASE_ATK = 15  + N * 2
BASE_DEF = 5   + N

# Класи для даного варіанту
PAIR = get_pair(N)
print(f"\n{'='*60}")
print(f"  Тестування варіанту N = {N}")
print(f"  Класи: {PAIR[0]} та {PAIR[1]}")
print(f"  Базові параметри: HP={BASE_HP}, ATK={BASE_ATK}, DEF={BASE_DEF}")
print(f"{'='*60}\n")


# ─────────────────────────────────────────────
#  Допоміжні функції
# ─────────────────────────────────────────────

def find_class(name_en):
    """Шукає клас студента за англійською або українською назвою."""
    info = CLASS_INFO[name_en]
    # Спробуємо різні варіанти назв
    candidates = [name_en, info["ua"], name_en.lower(), info["ua"].lower()]
    for cand in candidates:
        if hasattr(student, cand):
            return getattr(student, cand)
    return None


def make_base_character():
    """Створює базовий GameCharacter з параметрами варіанту."""
    return student.GameCharacter("Тестовий", BASE_HP, BASE_ATK, BASE_DEF, N)


def make_base_character_lvl(level):
    """Створює базовий GameCharacter з заданим рівнем."""
    return student.GameCharacter("Тестовий", BASE_HP, BASE_ATK, BASE_DEF, N, level)


def make_subclass_character(name_en, char_name="Герой", level=1):
    """Створює персонажа підкласу з базовими параметрами."""
    cls = find_class(name_en)
    if cls is None:
        return None
    return cls(char_name, BASE_HP, BASE_ATK, BASE_DEF, N, level)


# ═══════════════════════════════════════════════
#  ТЕСТИ
# ═══════════════════════════════════════════════

class TestA_GameCharacterBase(unittest.TestCase):
    """Етап А: Базовий клас GameCharacter"""

    def test_01_class_exists(self):
        """GameCharacter існує"""
        self.assertTrue(
            hasattr(student, "GameCharacter"),
            "Клас GameCharacter не знайдено в lab3.py"
        )

    def test_02_constructor_attributes(self):
        """Конструктор зберігає всі атрибути"""
        c = make_base_character()
        self.assertEqual(c.name, "Тестовий")
        self.assertEqual(c.health, BASE_HP)
        self.assertEqual(c.attack, BASE_ATK)
        self.assertEqual(c.defense, BASE_DEF)
        self.assertEqual(c.n, N, "Атрибут n не збережено або збережено неправильно")
        self.assertEqual(c.level, 1)
        self.assertEqual(c.max_health, BASE_HP)

    def test_03_constructor_custom_level(self):
        """Конструктор з нестандартним рівнем"""
        c = make_base_character_lvl(5)
        self.assertEqual(c.level, 5)

    def test_04_is_alive_true(self):
        """is_alive() повертає True коли health > 0"""
        c = make_base_character()
        self.assertTrue(c.is_alive())

    def test_05_is_alive_false(self):
        """is_alive() повертає False коли health <= 0"""
        c = make_base_character()
        c.health = 0
        self.assertFalse(c.is_alive())

    def test_06_take_damage_basic(self):
        """take_damage() зменшує health з урахуванням defense"""
        c = make_base_character()
        initial_hp = c.health
        damage_amount = BASE_ATK + 10  # гарантовано більше defense
        c.take_damage(damage_amount)
        expected_hp = initial_hp - max(0, damage_amount - c.defense)
        self.assertEqual(
            c.health, expected_hp,
            f"Після take_damage({damage_amount}) очікується health = {expected_hp}, "
            f"але отримано {c.health}. Формула: health -= max(0, amount - defense)"
        )

    def test_07_take_damage_defense_absorbs(self):
        """take_damage() — defense повністю поглинає шкоду"""
        c = make_base_character()
        initial_hp = c.health
        c.take_damage(1)  # менше за defense
        self.assertEqual(
            c.health, initial_hp,
            "Якщо damage <= defense, health не повинен змінюватися"
        )

    def test_08_take_damage_no_negative_hp(self):
        """take_damage() — health не падає нижче 0"""
        c = make_base_character()
        c.take_damage(99999)
        self.assertEqual(c.health, 0, "health не може бути від'ємним")

    def test_09_heal_basic(self):
        """heal() відновлює здоров'я"""
        c = make_base_character()
        c.health = 50
        c.heal(20)
        self.assertEqual(c.health, 70, "heal(20) має збільшити health на 20")

    def test_10_heal_max_health_cap(self):
        """heal() не перевищує max_health"""
        c = make_base_character()
        c.health = c.max_health - 5
        c.heal(100)
        self.assertEqual(
            c.health, c.max_health,
            f"heal() не повинен підняти health вище max_health ({c.max_health})"
        )

    def test_11_get_power_formula(self):
        """get_power() = (attack + defense) × (1 + level × N / 100)"""
        c = make_base_character_lvl(3)
        expected = (BASE_ATK + BASE_DEF) * (1 + 3 * N / 100)
        result = c.get_power()
        self.assertAlmostEqual(
            result, expected, places=2,
            msg=f"get_power() для level=3, N={N}: очікується {expected:.2f}, отримано {result}"
        )

    def test_12_get_power_uses_n(self):
        """get_power() залежить від N (не захардкоджено)"""
        c1 = make_base_character_lvl(2)
        power = c1.get_power()
        expected = (BASE_ATK + BASE_DEF) * (1 + 2 * N / 100)
        self.assertAlmostEqual(
            power, expected, places=2,
            msg="get_power() має використовувати self.n у формулі"
        )

    def test_13_str(self):
        """__str__() повертає рядок з інформацією"""
        c = make_base_character()
        s = str(c)
        self.assertIsInstance(s, str)
        self.assertTrue(len(s) > 0, "__str__ повертає порожній рядок")

    def test_14_gt_lt_eq(self):
        """Оператори >, <, == порівнюють за get_power()"""
        c1 = make_base_character_lvl(1)
        c2 = make_base_character_lvl(5)
        # c2 має більший power через рівень
        self.assertTrue(c2 > c1, "Персонаж з вищим рівнем має бути сильніший (>)")
        self.assertTrue(c1 < c2, "Персонаж з нижчим рівнем має бути слабший (<)")
        c3 = make_base_character_lvl(1)
        self.assertTrue(c1 == c3, "Два персонажі з однаковими параметрами мають бути рівні (==)")

    def test_15_len(self):
        """__len__() повертає поточне health"""
        c = make_base_character()
        self.assertEqual(len(c), c.health)
        c.health = 42
        self.assertEqual(len(c), 42)

    def test_16_call_attacks_target(self):
        """__call__(target) атакує ціль через take_damage"""
        c1 = make_base_character()
        c2 = make_base_character()
        initial_hp = c2.health
        c1(c2)  # виклик як функція
        expected_dmg = max(0, c1.attack - c2.defense)
        self.assertEqual(
            c2.health, initial_hp - expected_dmg,
            f"Після c1(c2): c2.health має бути {initial_hp - expected_dmg}"
        )


class TestB_Subclasses(unittest.TestCase):
    """Етап Б: Спеціалізовані класи — наслідування"""

    def test_01_both_classes_exist(self):
        """Обидва класи з вашого варіанту існують"""
        for name_en in PAIR:
            cls = find_class(name_en)
            self.assertIsNotNone(
                cls,
                f"Клас {name_en} ({CLASS_INFO[name_en]['ua']}) не знайдено. "
                f"Перевірте назву класу."
            )

    def test_02_inherits_from_game_character(self):
        """Підкласи наслідують GameCharacter"""
        for name_en in PAIR:
            cls = find_class(name_en)
            if cls is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            self.assertTrue(
                issubclass(cls, student.GameCharacter),
                f"{name_en} має наслідувати GameCharacter"
            )

    def test_03_stat_modifiers_hp(self):
        """Модифікатори health застосовані правильно"""
        for name_en in PAIR:
            info = CLASS_INFO[name_en]
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            expected_hp = BASE_HP + info["hp_mod"]
            self.assertEqual(
                char.health, expected_hp,
                f"{name_en}: health має бути {BASE_HP} + ({info['hp_mod']}) = {expected_hp}, "
                f"але отримано {char.health}"
            )

    def test_04_stat_modifiers_attack(self):
        """Модифікатори attack застосовані правильно"""
        for name_en in PAIR:
            info = CLASS_INFO[name_en]
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            expected_atk = BASE_ATK + info["atk_mod"]
            self.assertEqual(
                char.attack, expected_atk,
                f"{name_en}: attack має бути {BASE_ATK} + ({info['atk_mod']}) = {expected_atk}, "
                f"але отримано {char.attack}"
            )

    def test_05_stat_modifiers_defense(self):
        """Модифікатори defense застосовані правильно"""
        for name_en in PAIR:
            info = CLASS_INFO[name_en]
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            expected_def = BASE_DEF + info["def_mod"]
            self.assertEqual(
                char.defense, expected_def,
                f"{name_en}: defense має бути {BASE_DEF} + ({info['def_mod']}) = {expected_def}, "
                f"але отримано {char.defense}"
            )

    def test_06_max_health_updated(self):
        """max_health оновлено після модифікаторів"""
        for name_en in PAIR:
            info = CLASS_INFO[name_en]
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            expected_max = BASE_HP + info["hp_mod"]
            self.assertEqual(
                char.max_health, expected_max,
                f"{name_en}: max_health має дорівнювати health після модифікаторів "
                f"({expected_max}), але отримано {char.max_health}. "
                f"Не забудьте: self.max_health = self.health після зміни health!"
            )

    def test_07_heal_respects_modified_max_health(self):
        """heal() обмежена модифікованим max_health (а не базовим!)"""
        for name_en in PAIR:
            info = CLASS_INFO[name_en]
            if info["hp_mod"] == 0:
                continue
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            expected_max = BASE_HP + info["hp_mod"]
            char.health = 10
            char.heal(9999)
            self.assertEqual(
                char.health, expected_max,
                f"{name_en}: після heal(9999) health має бути max_health = {expected_max}, "
                f"але отримано {char.health}"
            )

    def test_08_unique_attribute_exists(self):
        """Унікальний атрибут присутній"""
        for name_en in PAIR:
            info = CLASS_INFO[name_en]
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            self.assertTrue(
                hasattr(char, info["attr"]),
                f"{name_en}: не знайдено атрибут '{info['attr']}'"
            )

    def test_09_unique_attribute_type(self):
        """Унікальний атрибут має правильний тип"""
        for name_en in PAIR:
            info = CLASS_INFO[name_en]
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            attr_val = getattr(char, info["attr"])
            self.assertIsInstance(
                attr_val, info["attr_type"],
                f"{name_en}: атрибут '{info['attr']}' має тип {type(attr_val).__name__}, "
                f"очікується {info['attr_type']}"
            )

    def test_10_ability_method_exists(self):
        """Метод спеціальної здібності існує"""
        for name_en in PAIR:
            info = CLASS_INFO[name_en]
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            self.assertTrue(
                hasattr(char, info["ability"]) and callable(getattr(char, info["ability"])),
                f"{name_en}: метод '{info['ability']}()' не знайдено"
            )

    def test_11_ability_works(self):
        """Спеціальна здібність виконується без помилок"""
        for name_en in PAIR:
            info = CLASS_INFO[name_en]
            char = make_subclass_character(name_en, "Атакуючий")
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            ability = getattr(char, info["ability"])
            if info["ability_takes_target"]:
                target = make_subclass_character(name_en, "Ціль")
                if target is None:
                    target = make_base_character()
                try:
                    ability(target)
                except Exception as e:
                    self.fail(f"{name_en}.{info['ability']}(target) викликав помилку: {e}")
            else:
                try:
                    ability()
                except Exception as e:
                    self.fail(f"{name_en}.{info['ability']}() викликав помилку: {e}")

    def test_12_str_overridden(self):
        """__str__() перевизначений у підкласі"""
        for name_en in PAIR:
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            base_char = make_base_character()
            sub_str = str(char)
            base_str = str(base_char)
            self.assertNotEqual(
                sub_str, base_str,
                f"{name_en}: __str__() має містити додаткову інформацію порівняно з базовим класом"
            )

    def test_13_inherited_methods_work(self):
        """Успадковані методи працюють у підкласах"""
        for name_en in PAIR:
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            # is_alive
            self.assertTrue(char.is_alive())
            # take_damage
            initial_hp = char.health
            char.take_damage(char.defense + 5)
            self.assertEqual(char.health, initial_hp - 5)
            # heal
            char.heal(5)
            self.assertEqual(char.health, initial_hp)
            # get_power
            power = char.get_power()
            self.assertIsInstance(power, (int, float))
            self.assertGreater(power, 0)


class TestC_OperatorsAndBattle(unittest.TestCase):
    """Етап В: Перевантаження операторів та бойова система"""

    def test_01_battle_function_exists(self):
        """Функція battle() існує"""
        self.assertTrue(
            hasattr(student, "battle") and callable(student.battle),
            "Функцію battle(char1, char2) не знайдено в lab3.py"
        )

    def test_02_battle_returns_winner(self):
        """battle() повертає об'єкт переможця"""
        c1 = make_subclass_character(PAIR[0], "Боєць-1", level=1)
        c2 = make_subclass_character(PAIR[1], "Боєць-2", level=1)
        if c1 is None or c2 is None:
            self.skipTest("Один з класів не знайдено")
        winner = student.battle(c1, c2)
        self.assertIsInstance(
            winner, student.GameCharacter,
            "battle() має повертати об'єкт переможця (GameCharacter або підклас)"
        )

    def test_03_battle_someone_loses(self):
        """Після battle() один з персонажів має health <= 0"""
        c1 = make_subclass_character(PAIR[0], "Боєць-1", level=1)
        c2 = make_subclass_character(PAIR[1], "Боєць-2", level=1)
        if c1 is None or c2 is None:
            self.skipTest("Один з класів не знайдено")
        student.battle(c1, c2)
        loser_dead = (c1.health <= 0) or (c2.health <= 0)
        self.assertTrue(
            loser_dead,
            "Після battle() один з персонажів має мати health <= 0"
        )

    def test_04_battle_winner_is_alive(self):
        """Переможець battle() має health > 0"""
        c1 = make_subclass_character(PAIR[0], "Боєць-1", level=1)
        c2 = make_subclass_character(PAIR[1], "Боєць-2", level=1)
        if c1 is None or c2 is None:
            self.skipTest("Один з класів не знайдено")
        winner = student.battle(c1, c2)
        self.assertTrue(
            winner.is_alive(),
            "Переможець battle() має мати health > 0"
        )

    def test_05_operators_on_subclasses(self):
        """Оператори >, <, == працюють на підкласах"""
        c1 = make_subclass_character(PAIR[0], "Герой-1", level=1)
        c2 = make_subclass_character(PAIR[0], "Герой-2", level=10)
        if c1 is None or c2 is None:
            self.skipTest("Клас не знайдено")
        self.assertTrue(c2 > c1, "Персонаж level=10 має бути сильніший за level=1")
        self.assertTrue(c1 < c2, "Персонаж level=1 має бути слабший за level=10")

    def test_06_len_on_subclasses(self):
        """len() працює на підкласах"""
        for name_en in PAIR:
            char = make_subclass_character(name_en)
            if char is None:
                self.skipTest(f"Клас {name_en} не знайдено")
            self.assertEqual(len(char), char.health)

    def test_07_call_on_subclasses(self):
        """__call__() працює на підкласах"""
        c1 = make_subclass_character(PAIR[0], "Атакуючий")
        c2 = make_subclass_character(PAIR[1], "Захисник")
        if c1 is None or c2 is None:
            self.skipTest("Один з класів не знайдено")
        initial_hp = c2.health
        c1(c2)
        expected_dmg = max(0, c1.attack - c2.defense)
        self.assertEqual(
            c2.health, initial_hp - expected_dmg,
            f"__call__: після атаки health має бути {initial_hp - expected_dmg}"
        )


class TestD_Arena(unittest.TestCase):
    """Етап Г: Арена — клас-контейнер"""

    def test_01_arena_exists(self):
        """Клас Arena існує"""
        self.assertTrue(
            hasattr(student, "Arena"),
            "Клас Arena не знайдено в lab3.py"
        )

    def test_02_arena_constructor(self):
        """Конструктор Arena створює порожню арену"""
        arena = student.Arena("Тестова Арена")
        self.assertEqual(arena.name, "Тестова Арена")
        self.assertIsInstance(arena.characters, list)
        self.assertEqual(len(arena.characters), 0)

    def test_03_add_character(self):
        """add_character() додає персонажа"""
        arena = student.Arena("Тестова Арена")
        c = make_base_character()
        arena.add_character(c)
        self.assertEqual(len(arena.characters), 1)

    def test_04_get_strongest(self):
        """get_strongest() повертає найсильнішого персонажа"""
        arena = student.Arena("Тестова Арена")
        c1 = make_base_character_lvl(1)
        c2 = make_base_character_lvl(5)
        c3 = make_base_character_lvl(3)
        arena.add_character(c1)
        arena.add_character(c2)
        arena.add_character(c3)
        strongest = arena.get_strongest()
        self.assertEqual(
            strongest, c2,
            "get_strongest() має повертати персонажа з найбільшим get_power()"
        )

    def test_05_average_power(self):
        """average_power() рахує середню силу"""
        arena = student.Arena("Тестова Арена")
        c1 = make_base_character_lvl(1)
        c2 = make_base_character_lvl(3)
        arena.add_character(c1)
        arena.add_character(c2)
        expected = (c1.get_power() + c2.get_power()) / 2
        result = arena.average_power()
        self.assertAlmostEqual(
            result, expected, places=2,
            msg=f"average_power() має бути {expected:.2f}, але отримано {result}"
        )

    def test_06_str(self):
        """__str__() повертає рядок з інформацією"""
        arena = student.Arena("Бойова Арена")
        arena.add_character(make_base_character())
        s = str(arena)
        self.assertIsInstance(s, str)
        self.assertTrue(len(s) > 0)

    def test_07_len(self):
        """__len__() повертає кількість персонажів"""
        arena = student.Arena("Тестова Арена")
        self.assertEqual(len(arena), 0)
        arena.add_character(make_base_character())
        self.assertEqual(len(arena), 1)
        arena.add_character(make_base_character())
        self.assertEqual(len(arena), 2)

    def test_08_getitem(self):
        """__getitem__() — доступ за індексом"""
        arena = student.Arena("Тестова Арена")
        c1 = make_base_character()
        c2 = make_base_character_lvl(5)
        arena.add_character(c1)
        arena.add_character(c2)
        self.assertEqual(arena[0], c1)
        self.assertEqual(arena[1], c2)

    def test_09_arena_with_subclasses(self):
        """Arena працює з підкласами"""
        arena = student.Arena("RPG Арена")
        chars = []
        for name_en in PAIR:
            for lvl in [1, 3]:
                c = make_subclass_character(name_en, f"{name_en}_lvl{lvl}", lvl)
                if c is not None:
                    arena.add_character(c)
                    chars.append(c)
        self.assertEqual(len(arena), len(chars), "Arena має містити всі додані персонажі")
        if len(chars) >= 2:
            strongest = arena.get_strongest()
            self.assertIsNotNone(strongest)
            max_power = max(c.get_power() for c in chars)
            self.assertAlmostEqual(strongest.get_power(), max_power, places=2)


# ─────────────────────────────────────────────
#  Запуск
# ─────────────────────────────────────────────

class CustomResult(unittest.TextTestResult):
    """Красивий вивід результатів."""

    def addSuccess(self, test):
        super().addSuccess(test)
        doc = test.shortDescription() or str(test)
        print(f"  ✅ {doc}")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        doc = test.shortDescription() or str(test)
        # Витягуємо повідомлення з AssertionError
        msg = str(err[1]) if err[1] else ""
        print(f"  ❌ {doc}")
        if msg:
            print(f"     ↳ {msg}")

    def addError(self, test, err):
        super().addError(test, err)
        doc = test.shortDescription() or str(test)
        msg = str(err[1]) if err[1] else ""
        print(f"  💥 {doc}")
        if msg:
            print(f"     ↳ {msg}")

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        doc = test.shortDescription() or str(test)
        print(f"  ⏭️  {doc} (пропущено: {reason})")


class CustomRunner(unittest.TextTestRunner):
    resultclass = CustomResult

    def run(self, test):
        print()
        result = super().run(test)
        print(f"\n{'='*60}")
        total = result.testsRun
        failed = len(result.failures)
        errors = len(result.errors)
        skipped = len(result.skipped)
        passed = total - failed - errors - skipped

        print(f"  Всього тестів: {total}")
        print(f"  Пройшло:       {passed} ✅")
        if failed:
            print(f"  Провалено:     {failed} ❌")
        if errors:
            print(f"  Помилки:       {errors} 💥")
        if skipped:
            print(f"  Пропущено:     {skipped} ⏭️")

        if failed == 0 and errors == 0:
            print(f"\n  🎉 Чудова робота! Всі тести пройдено!")
        else:
            print(f"\n  Виправте помилки та запустіть тести знову.")
        print(f"{'='*60}\n")
        return result


if __name__ == "__main__":
    loader = unittest.TestLoader()
    loader.sortTestMethodsUsing = lambda a, b: (a > b) - (a < b)
    suite = unittest.TestSuite()

    test_classes = [
        TestA_GameCharacterBase,
        TestB_Subclasses,
        TestC_OperatorsAndBattle,
        TestD_Arena,
    ]

    for cls in test_classes:
        print(f"\n{'─'*60}")
        print(f"  {cls.__doc__}")
        print(f"{'─'*60}")
        sub_suite = loader.loadTestsFromTestCase(cls)
        runner = CustomRunner(verbosity=0)
        runner.run(sub_suite)
