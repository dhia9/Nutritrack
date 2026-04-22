"""
NutriTrack — Composant Liste Aliments
Affiche la liste des aliments consommés avec possibilité de suppression.
"""

import customtkinter as ctk
from utils.constants import C_CARD, C_GREEN, C_PURPLE, C_BLUE, C_ORANGE, C_GRAY, C_RED, C_BORDER


class FoodList(ctk.CTkFrame):
    def __init__(self, parent, foods: list, on_delete=None):
        super().__init__(parent, fg_color=C_CARD, corner_radius=14)
        self.foods = foods
        self.on_delete = on_delete
        self._build()

    def _build(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=16, pady=(14, 6))

        ctk.CTkLabel(header, text="📋  Aliments du jour",
                     font=ctk.CTkFont(size=15, weight="bold")).pack(side="left")

        self.total_cal_label = ctk.CTkLabel(header, text="",
                                             font=ctk.CTkFont(size=12), text_color=C_GRAY)
        self.total_cal_label.pack(side="right")

        # En-tête colonnes
        col_header = ctk.CTkFrame(self, fg_color="#1a2744", corner_radius=0)
        col_header.pack(fill="x", padx=0)

        for text, w in [("Aliment", 200), ("Qté (g)", 70), ("kcal", 65),
                        ("Prot.", 60), ("Gluc.", 60), ("Lip.", 60), ("", 60)]:
            ctk.CTkLabel(col_header, text=text, font=ctk.CTkFont(size=10, weight="bold"),
                         text_color=C_GRAY, width=w, anchor="w").pack(side="left", padx=(10, 0), pady=6)

        # Liste scrollable
        self.list_scroll = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color=C_BORDER,
        )
        self.list_scroll.pack(fill="both", expand=True, padx=0, pady=0)

        self._refresh_list()

    def update_foods(self, foods: list):
        """Met à jour la liste des aliments."""
        self.foods = foods
        self._refresh_list()

    def _refresh_list(self):
        for w in self.list_scroll.winfo_children():
            w.destroy()

        total_cal = sum(f["calories"] for f in self.foods)
        self.total_cal_label.configure(text=f"Total : {total_cal:.0f} kcal")

        for idx, food in enumerate(self.foods):
            bg = "#161e35" if idx % 2 == 0 else "#111929"
            row = ctk.CTkFrame(self.list_scroll, fg_color=bg, corner_radius=0, height=38)
            row.pack(fill="x")
            row.pack_propagate(False)

            values = [
                (food["name"],         200, "white"),
                (f"{food['quantity']:.0f}", 70,  C_GRAY),
                (f"{food['calories']:.0f}", 65,  C_GREEN),
                (f"{food['proteins']:.1f}", 60,  C_PURPLE),
                (f"{food['carbs']:.1f}",    60,  C_BLUE),
                (f"{food['fats']:.1f}",     60,  C_ORANGE),
            ]

            for val, w, color in values:
                ctk.CTkLabel(row, text=val, font=ctk.CTkFont(size=11),
                             text_color=color, width=w, anchor="w").pack(
                    side="left", padx=(10, 0))

            # Bouton supprimer
            ctk.CTkButton(
                row,
                text="✕",
                width=36,
                height=26,
                fg_color="#2a1a1a",
                hover_color=C_RED,
                font=ctk.CTkFont(size=11),
                corner_radius=6,
                command=lambda i=idx: self._delete_food(i),
            ).pack(side="left", padx=8)

        # Ligne total
        if self.foods:
            totals = self._compute_totals()
            total_row = ctk.CTkFrame(self.list_scroll, fg_color="#1a2744", corner_radius=0, height=36)
            total_row.pack(fill="x")
            total_row.pack_propagate(False)

            for val, w, color in [
                ("TOTAL",                         200, C_GRAY),
                (f"{sum(f['quantity'] for f in self.foods):.0f}", 70, C_GRAY),
                (f"{totals['calories']:.0f}",    65, C_GREEN),
                (f"{totals['proteins']:.1f}",    60, C_PURPLE),
                (f"{totals['carbs']:.1f}",       60, C_BLUE),
                (f"{totals['fats']:.1f}",        60, C_ORANGE),
            ]:
                ctk.CTkLabel(total_row, text=val, font=ctk.CTkFont(size=11, weight="bold"),
                             text_color=color, width=w, anchor="w").pack(side="left", padx=(10, 0))

    def _delete_food(self, idx: int):
        if 0 <= idx < len(self.foods):
            self.foods.pop(idx)
            self._refresh_list()
            if self.on_delete:
                self.on_delete()

    def _compute_totals(self) -> dict:
        return {
            "calories": sum(f["calories"] for f in self.foods),
            "proteins": sum(f["proteins"] for f in self.foods),
            "carbs":    sum(f["carbs"]    for f in self.foods),
            "fats":     sum(f["fats"]     for f in self.foods),
        }