"""
NutriTrack — Vue Gestion Nutritionnelle
Saisie des aliments, suivi des macros, alertes de dépassement.
Utilise des composants modulaires pour une meilleure organisation.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import customtkinter as ctk
from datetime import datetime

from components.summary_cards import SummaryCards
from components.add_food_panel import AddFoodPanel
from components.food_list import FoodList
from components.alerts_panel import AlertsPanel
from utils.constants import C_BG, C_GRAY, C_CARD, C_BORDER
from data.test_data import USERS, TODAY_FOODS


class NutritionView(ctk.CTkFrame):
    def __init__(self, parent, app):
        super().__init__(parent, fg_color="transparent")
        self.app  = app
        self.user = app.current_user if app.current_user else USERS[0]
        self.foods: list = list(TODAY_FOODS)
        self._build()

    def _build(self):
        # ── En-tête ──────────────────────────────────────
        self._build_header()

        # ── Cartes résumé ─────────────────────────────────
        self.summary_cards = SummaryCards(self, self.user, self.foods)
        self.summary_cards.pack(fill="x", padx=20, pady=8)

        # ── Corps principal (2 colonnes) ──────────────────
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=20, pady=10)

        # Panneau d'ajout
        self.add_panel = AddFoodPanel(body, on_add_food=self._add_food_entry)
        self.add_panel.pack(side="left", fill="y", padx=(0, 8))

        # Liste des aliments
        self.food_list = FoodList(body, self.foods, on_delete=self._on_food_deleted)
        self.food_list.pack(side="right", fill="both", expand=True)

        # ── Alertes ───────────────────────────────────────
        self.alerts_panel = AlertsPanel(self, self.user, self.foods)
        self.alerts_panel.pack(fill="x", padx=20, pady=(4, 12))

    # ─────────────────────────────────────────────────────
    def _build_header(self):
        from datetime import datetime
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(20, 5))

        left = ctk.CTkFrame(header, fg_color="transparent")
        left.pack(side="left")

        ctk.CTkLabel(
            left,
            text="🍽️  Gestion nutritionnelle",
            font=ctk.CTkFont(size=24, weight="bold"),
        ).pack(anchor="w")
        ctk.CTkLabel(
            left,
            text=f"Profil : {self.user['name']}  ·  {self.user['goal']}",
            font=ctk.CTkFont(size=12),
            text_color=C_GRAY,
        ).pack(anchor="w", pady=(2, 0))

        # Date (navigation)
        date_frame = ctk.CTkFrame(header, fg_color=C_CARD, corner_radius=10)
        date_frame.pack(side="right")

        ctk.CTkButton(date_frame, text="◀", width=30, fg_color="transparent",
                      font=ctk.CTkFont(size=14), hover_color=C_BORDER).pack(side="left", padx=4)
        self.date_label = ctk.CTkLabel(
            date_frame,
            text=datetime.now().strftime("  %A %d %B %Y  ").capitalize(),
            font=ctk.CTkFont(size=13, weight="bold"),
        )
        self.date_label.pack(side="left")
        ctk.CTkButton(date_frame, text="▶", width=30, fg_color="transparent",
                      font=ctk.CTkFont(size=14), hover_color=C_BORDER).pack(side="left", padx=4)

    def _add_food_entry(self, entry: dict) -> bool:
        """Ajoute une entrée alimentaire et met à jour l'interface."""
        self.foods.append(entry)
        self._refresh_all()
        return True

    def _on_food_deleted(self):
        """Callback appelé quand un aliment est supprimé."""
        self._refresh_all()

    def _refresh_all(self):
        """Rafraîchit tous les composants."""
        self.summary_cards.update_data(self.foods)
        self.food_list.update_foods(self.foods)
        self.alerts_panel.update_data(self.foods)
