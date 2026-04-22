"""
NutriTrack — Composant Alertes
Affiche les alertes de dépassement nutritionnel.
"""

import customtkinter as ctk
from data.test_data import FOOD_DATABASE
from utils.constants import C_RED, C_ORANGE, C_GRAY


class AlertsPanel(ctk.CTkFrame):
    def __init__(self, parent, user: dict, foods: list):
        super().__init__(parent, fg_color="transparent")
        self.user = user
        self.foods = foods
        self._build()

    def _build(self):
        self._refresh()

    def update_data(self, foods: list):
        """Met à jour les données et rafraîchit les alertes."""
        self.foods = foods
        self._refresh()

    def _refresh(self):
        for w in self.winfo_children():
            w.destroy()

        totals = self._compute_totals()
        u = self.user
        alerts = []

        if totals["calories"] > u["target_calories"] * 1.1:
            alerts.append(("🔥 Calories", f"{totals['calories']:.0f} kcal — Objectif dépassé de "
                           f"{totals['calories'] - u['target_calories']:.0f} kcal", C_RED))

        if totals["fats"] > u["target_fats"] * 1.15:
            alerts.append(("🧈 Lipides", f"{totals['fats']:.1f} g — Seuil recommandé dépassé", C_ORANGE))

        # Sel/sucre approximatif
        est_salt = sum(f["quantity"] / 100 * next(
            (x["salt"] for x in FOOD_DATABASE if x["name"] == f["name"]), 0) for f in self.foods)
        est_sugar = sum(f["quantity"] / 100 * next(
            (x["sugar"] for x in FOOD_DATABASE if x["name"] == f["name"]), 0) for f in self.foods)

        if est_salt > u["target_salt"]:
            alerts.append(("🧂 Sel", f"{est_salt:.1f} g — Seuil OMS dépassé ({u['target_salt']} g)", C_RED))
        if est_sugar > u["target_sugar"]:
            alerts.append(("🍬 Sucre", f"{est_sugar:.1f} g — Consommation excessive ({u['target_sugar']} g)", C_ORANGE))

        if not alerts:
            return

        for label, msg, color in alerts:
            banner = ctk.CTkFrame(self, fg_color=color + "22",
                                  corner_radius=8, border_width=1, border_color=color + "44")
            banner.pack(fill="x", pady=2)
            ctk.CTkLabel(banner, text=f"  ⚠  {label} : {msg}",
                         font=ctk.CTkFont(size=11), text_color=color,
                         anchor="w").pack(fill="x", padx=12, pady=6)

    def _compute_totals(self) -> dict:
        return {
            "calories": sum(f["calories"] for f in self.foods),
            "proteins": sum(f["proteins"] for f in self.foods),
            "carbs":    sum(f["carbs"]    for f in self.foods),
            "fats":     sum(f["fats"]     for f in self.foods),
        }