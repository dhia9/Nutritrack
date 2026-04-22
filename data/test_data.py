"""
NutriTrack — Données de test
Génère des profils, une base alimentaire et un historique de 30 jours réaliste.
"""

import random
from datetime import datetime, timedelta

random.seed(42)

# ══════════════════════════════════════════════════════════
# PROFILS UTILISATEURS
# ══════════════════════════════════════════════════════════
USERS = [
    {
        "id": "alexandre",
        "name": "Alexandre Martin",
        "age": 28,
        "height": 180,
        "weight": 78,
        "sex": "Homme",
        "goal": "Prise de masse",
        "avatar": "💪",
        "target_calories": 2800,
        "target_proteins": 160,
        "target_carbs": 320,
        "target_fats": 80,
        "target_salt": 6.0,
        "target_sugar": 50.0,
    },
    {
        "id": "sophie",
        "name": "Sophie Dubois",
        "age": 32,
        "height": 165,
        "weight": 60,
        "sex": "Femme",
        "goal": "Perte de poids",
        "avatar": "🌱",
        "target_calories": 1800,
        "target_proteins": 120,
        "target_carbs": 180,
        "target_fats": 55,
        "target_salt": 5.0,
        "target_sugar": 35.0,
    },
    {
        "id": "thomas",
        "name": "Thomas Bernard",
        "age": 25,
        "height": 175,
        "weight": 70,
        "sex": "Homme",
        "goal": "Maintien",
        "avatar": "⚖️",
        "target_calories": 2200,
        "target_proteins": 130,
        "target_carbs": 260,
        "target_fats": 65,
        "target_salt": 6.0,
        "target_sugar": 45.0,
    },
]

# ══════════════════════════════════════════════════════════
# BASE ALIMENTAIRE (valeurs pour 100g)
# ══════════════════════════════════════════════════════════
FOOD_DATABASE = [
    {"name": "Poulet grillé",        "calories": 165, "proteins": 31.0, "carbs":  0.0, "fats":  3.6, "salt": 0.30, "sugar": 0.00},
    {"name": "Riz blanc cuit",        "calories": 130, "proteins":  2.7, "carbs": 28.0, "fats":  0.3, "salt": 0.00, "sugar": 0.10},
    {"name": "Brocoli cuit",          "calories":  35, "proteins":  2.4, "carbs":  7.0, "fats":  0.4, "salt": 0.00, "sugar": 1.70},
    {"name": "Œuf entier",            "calories": 155, "proteins": 13.0, "carbs":  1.1, "fats": 11.0, "salt": 0.40, "sugar": 1.10},
    {"name": "Saumon frais",          "calories": 208, "proteins": 20.0, "carbs":  0.0, "fats": 13.0, "salt": 0.10, "sugar": 0.00},
    {"name": "Fromage blanc 0%",      "calories":  45, "proteins":  8.0, "carbs":  4.0, "fats":  0.2, "salt": 0.10, "sugar": 4.00},
    {"name": "Flocons d'avoine",      "calories": 370, "proteins": 13.0, "carbs": 66.0, "fats":  7.0, "salt": 0.00, "sugar": 1.00},
    {"name": "Banane",                "calories":  89, "proteins":  1.1, "carbs": 23.0, "fats":  0.3, "salt": 0.00, "sugar":12.00},
    {"name": "Yaourt grec",           "calories":  97, "proteins":  9.0, "carbs":  3.6, "fats":  5.0, "salt": 0.10, "sugar": 3.60},
    {"name": "Amandes",               "calories": 579, "proteins": 21.0, "carbs": 22.0, "fats": 50.0, "salt": 0.00, "sugar": 4.40},
    {"name": "Pain complet",          "calories": 247, "proteins": 13.0, "carbs": 41.0, "fats":  3.4, "salt": 1.10, "sugar": 5.00},
    {"name": "Lentilles cuites",      "calories": 116, "proteins":  9.0, "carbs": 20.0, "fats":  0.4, "salt": 0.00, "sugar": 1.80},
    {"name": "Thon en boîte",         "calories": 116, "proteins": 26.0, "carbs":  0.0, "fats":  1.0, "salt": 0.80, "sugar": 0.00},
    {"name": "Avocat",                "calories": 160, "proteins":  2.0, "carbs":  9.0, "fats": 15.0, "salt": 0.00, "sugar": 0.70},
    {"name": "Patate douce cuite",    "calories":  90, "proteins":  2.0, "carbs": 21.0, "fats":  0.1, "salt": 0.10, "sugar": 4.20},
    {"name": "Tomate",                "calories":  18, "proteins":  0.9, "carbs":  3.9, "fats":  0.2, "salt": 0.00, "sugar": 2.60},
    {"name": "Mozzarella",            "calories": 280, "proteins": 18.0, "carbs":  2.2, "fats": 22.0, "salt": 0.60, "sugar": 2.20},
    {"name": "Lait demi-écrémé",      "calories":  46, "proteins":  3.2, "carbs":  4.8, "fats":  1.6, "salt": 0.10, "sugar": 4.80},
    {"name": "Whey protéine",         "calories": 370, "proteins": 74.0, "carbs":  8.0, "fats":  5.0, "salt": 0.50, "sugar": 3.00},
    {"name": "Quinoa cuit",           "calories": 120, "proteins":  4.4, "carbs": 21.0, "fats":  2.0, "salt": 0.00, "sugar": 0.90},
    {"name": "Épinards cuits",        "calories":  23, "proteins":  2.9, "carbs":  3.6, "fats":  0.4, "salt": 0.10, "sugar": 0.40},
    {"name": "Dinde rôtie",           "calories": 189, "proteins": 29.0, "carbs":  0.0, "fats":  7.4, "salt": 0.30, "sugar": 0.00},
    {"name": "Pasta cuite",           "calories": 158, "proteins":  5.8, "carbs": 31.0, "fats":  0.9, "salt": 0.00, "sugar": 0.60},
    {"name": "Beurre de cacahuète",   "calories": 588, "proteins": 25.0, "carbs": 20.0, "fats": 50.0, "salt": 0.40, "sugar": 9.00},
    {"name": "Pomme",                 "calories":  52, "proteins":  0.3, "carbs": 14.0, "fats":  0.2, "salt": 0.00, "sugar":10.00},
    {"name": "Orange",                "calories":  47, "proteins":  0.9, "carbs": 12.0, "fats":  0.1, "salt": 0.00, "sugar": 9.40},
    {"name": "Carottes crues",        "calories":  41, "proteins":  0.9, "carbs": 10.0, "fats":  0.2, "salt": 0.07, "sugar": 4.70},
    {"name": "Bœuf haché 5%",         "calories": 137, "proteins": 21.0, "carbs":  0.0, "fats":  5.5, "salt": 0.20, "sugar": 0.00},
    {"name": "Camembert",             "calories": 299, "proteins": 20.0, "carbs":  0.5, "fats": 24.0, "salt": 1.80, "sugar": 0.50},
    {"name": "Céréales granola",      "calories": 450, "proteins":  9.0, "carbs": 62.0, "fats": 18.0, "salt": 0.30, "sugar":22.00},
]

# ══════════════════════════════════════════════════════════
# GÉNÉRATION D'UN HISTORIQUE RÉALISTE SUR 30 JOURS
# ══════════════════════════════════════════════════════════
def generate_history(user: dict, days: int = 30) -> list:
    """Génère un historique nutritionnel avec tendances réalistes."""
    history = []
    target_cal = user["target_calories"]

    for i in range(days, 0, -1):
        date = (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")

        # Tendance hebdomadaire (week-end = écarts plus forts)
        weekday = (datetime.now() - timedelta(days=i)).weekday()
        weekend_bonus = 1.08 if weekday >= 5 else 1.0

        variation = random.gauss(1.0, 0.10) * weekend_bonus
        variation = max(0.65, min(1.30, variation))
        daily_cal = round(target_cal * variation)

        proteins = round(user["target_proteins"] * random.gauss(1.0, 0.12) * variation, 1)
        carbs    = round(user["target_carbs"]    * random.gauss(1.0, 0.12) * variation, 1)
        fats     = round(user["target_fats"]     * random.gauss(1.0, 0.15) * variation, 1)

        # Sel et sucre (quelques dépassements pour rendre réaliste)
        salt  = round(random.gauss(user["target_salt"]  * 0.95, user["target_salt"]  * 0.30), 2)
        sugar = round(random.gauss(user["target_sugar"] * 1.05, user["target_sugar"] * 0.28), 1)
        salt  = max(1.5, min(12.0, salt))
        sugar = max(10.0, min(100.0, sugar))

        # Composition alimentaire simulée
        foods = _generate_foods_for_day(daily_cal)

        history.append({
            "date":     date,
            "calories": daily_cal,
            "proteins": proteins,
            "carbs":    carbs,
            "fats":     fats,
            "salt":     salt,
            "sugar":    sugar,
            "foods":    foods,
        })

    return history


def _generate_foods_for_day(target_cal: float) -> list:
    """Génère une liste d'aliments pour atteindre une cible calorique."""
    foods = []
    remaining = target_cal
    attempts = 0

    while remaining > 80 and attempts < 20:
        attempts += 1
        food = random.choice(FOOD_DATABASE)
        qty  = random.randint(80, 300)
        f    = qty / 100
        cal  = food["calories"] * f

        if cal > remaining * 1.2:
            qty = max(30, int(remaining * 0.8 / food["calories"] * 100))
            f   = qty / 100

        foods.append({
            "name":     food["name"],
            "quantity": qty,
            "calories": round(food["calories"] * f, 1),
            "proteins": round(food["proteins"] * f, 1),
            "carbs":    round(food["carbs"]    * f, 1),
            "fats":     round(food["fats"]     * f, 1),
        })
        remaining -= food["calories"] * f

    return foods


# ══════════════════════════════════════════════════════════
# DONNÉES DE LA JOURNÉE EN COURS (partielles)
# ══════════════════════════════════════════════════════════
TODAY_FOODS = [
    {"name": "Flocons d'avoine",  "quantity": 80,  "calories": 296.0, "proteins": 10.4, "carbs": 52.8, "fats":  5.6},
    {"name": "Lait demi-écrémé",  "quantity": 200, "calories":  92.0, "proteins":  6.4, "carbs":  9.6, "fats":  3.2},
    {"name": "Banane",            "quantity": 120, "calories": 106.8, "proteins":  1.3, "carbs": 27.6, "fats":  0.4},
    {"name": "Poulet grillé",     "quantity": 200, "calories": 330.0, "proteins": 62.0, "carbs":  0.0, "fats":  7.2},
    {"name": "Riz blanc cuit",    "quantity": 150, "calories": 195.0, "proteins":  4.1, "carbs": 42.0, "fats":  0.5},
    {"name": "Brocoli cuit",      "quantity": 150, "calories":  52.5, "proteins":  3.6, "carbs": 10.5, "fats":  0.6},
]
