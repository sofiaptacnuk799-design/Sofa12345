import random

LOCATIONS = [
    "Забуті катакомби Ешборну",
    "Кришталева безодня",
    "Кузня тіней",
]

CLASSES = {
    "Воїн": {"hp": 120, "attack": 18, "item": "Сталевий щит"},
    "Маг": {"hp": 80, "attack": 26, "item": "Рунічний посох"},
    "Слідопит": {"hp": 100, "attack": 22, "item": "Ельфійський лук"},
}


def create_hero(name, hero_class):
    if hero_class not in CLASSES:
        hero_class = "Воїн"  # клас за замовчуванням
    base = CLASSES[hero_class]
    return {
        "name": name,
        "class": hero_class,
        "hp": base["hp"],
        "attack": base["attack"],
        "inventory": [base["item"], "Зілля лікування"],
        "start_location": random.choice(LOCATIONS),
    }


def show_stats(hero):
    print(f"\n--- {hero['name']} ({hero['class']}) ---")
    print(f"HP: {hero['hp']} | Атака: {hero['attack']}")
    print("Інвентар:", ", ".join(hero["inventory"]))
    print("Стартова локація:", hero["start_location"])