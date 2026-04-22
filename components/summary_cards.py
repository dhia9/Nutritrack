"""
NutriTrack — Composant Cartes Résumé
Affiche les cartes de progression pour calories, protéines, etc.
"""

import customtkinter as ctk
from utils.constants import C_CARD, C_GREEN, C_PURPLE, C_BLUE, C_ORANGE, C_GRAY, C_RED, C_BORDER


class SummaryCards(ctk.CTkFrame):
    def __init__(self, parent, user: dict, foods: list):
        super().__init__(parent, fg_color="transparent")
        self.user = user
        self.foods = foods
        self._build()

    def _build(self):
        self._refresh()

    def update_data(self, foods: list):
        """Met à jour les données et rafraîchit l'affichage."""
        self.foods = foods
        self._refresh()

    def _refresh(self):
        # Supprimer les anciens widgets
        for w in self.winfo_children():
            w.destroy()

        totals = self._compute_totals()
        u = self.user

        items = [
            ("🔥 Calories", totals["calories"], u["target_calories"], "kcal", C_GREEN),
            ("💪 Protéines", totals["proteins"], u["target_proteins"], "g",    C_PURPLE),
            ("🌾 Glucides",  totals["carbs"],    u["target_carbs"],    "g",    C_BLUE),
            ("🧈 Lipides",   totals["fats"],     u["target_fats"],     "g",    C_ORANGE),
        ]

        for label, value, target, unit, color in items:
            pct = min(1.0, value / target) if target else 0
            over = value > target

            card = ctk.CTkFrame(self, fg_color=C_CARD, corner_radius=12)
            card.pack(side="left", fill="both", expand=True, padx=5)

            inner = ctk.CTkFrame(card, fg_color="transparent")
            inner.pack(fill="both", padx=14, pady=12)

            ctk.CTkLabel(inner, text=label, font=ctk.CTkFont(size=11), text_color=C_GRAY).pack(anchor="w")

            val_row = ctk.CTkFrame(inner, fg_color="transparent")
            val_row.pack(fill="x", pady=(4, 6))

            val_color = C_RED if over else color
            ctk.CTkLabel(
                val_row,
                text=f"{value:.0f}",
                font=ctk.CTkFont(size=22, weight="bold"),
                text_color=val_color,
            ).pack(side="left")
            ctk.CTkLabel(
                val_row,
                text=f" / {target} {unit}",
                font=ctk.CTkFont(size=11),
                text_color=C_GRAY,
            ).pack(side="left", pady=(6, 0))

            if over:
                ctk.CTkLabel(
                    val_row,
                    text=" ⚠",
                    font=ctk.CTkFont(size=14),
                    text_color=C_RED,
                ).pack(side="left", pady=(4, 0))

            prog = ctk.CTkProgressBar(
                inner,
                progress_color=C_RED if over else color,
                fg_color=C_BORDER,
                height=8,
                corner_radius=4,
            )
            prog.pack(fill="x")
            prog.set(pct)

            remain = target - value
            remain_txt = (
                f"Dépassement de {-remain:.0f} {unit}"
                if over
                else f"Reste {remain:.0f} {unit}"
            )
            ctk.CTkLabel(
                inner,
                text=remain_txt,
                font=ctk.CTkFont(size=10),
                text_color=C_RED if over else C_GRAY,
            ).pack(anchor="w", pady=(4, 0))

    def _compute_totals(self) -> dict:
        return {
            "calories": sum(f["calories"] for f in self.foods),
            "proteins": sum(f["proteins"] for f in self.foods),
            "carbs":    sum(f["carbs"]    for f in self.foods),
            "fats":     sum(f["fats"]     for f in self.foods),
        }