"""
NutriTrack — Composant Ajout Aliment
Panneau d'ajout d'aliments avec recherche, quantité et validation.
"""

import customtkinter as ctk
from components.food_search import FoodSearch
from utils.constants import C_CARD, C_GREEN, C_ORANGE, C_GRAY, C_BORDER


class AddFoodPanel(ctk.CTkFrame):
    def __init__(self, parent, on_add_food=None):
        super().__init__(parent, fg_color=C_CARD, corner_radius=14, width=340)
        self.on_add_food = on_add_food
        self.selected_food = None
        self.pack_propagate(False)
        self._build()

    def _build(self):
        inner = ctk.CTkFrame(self, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=18, pady=16)

        ctk.CTkLabel(inner, text="➕  Ajouter un aliment",
                     font=ctk.CTkFont(size=15, weight="bold")).pack(anchor="w", pady=(0, 14))

        # Composant de recherche
        self.food_search = FoodSearch(inner, on_food_selected=self._on_food_selected)
        self.food_search.pack(fill="x", pady=(0, 8))

        # Quantité
        ctk.CTkFrame(inner, height=1, fg_color=C_BORDER).pack(fill="x", pady=14)

        ctk.CTkLabel(inner, text="Quantité", font=ctk.CTkFont(size=11),
                     text_color=C_GRAY).pack(anchor="w")

        qty_row = ctk.CTkFrame(inner, fg_color="transparent")
        qty_row.pack(fill="x", pady=4)

        self.qty_entry = ctk.CTkEntry(
            qty_row,
            placeholder_text="100",
            width=100,
            font=ctk.CTkFont(size=13),
            corner_radius=8,
            border_width=1,
            border_color=C_BORDER,
        )
        self.qty_entry.pack(side="left")
        ctk.CTkLabel(qty_row, text=" grammes", font=ctk.CTkFont(size=12),
                     text_color=C_GRAY).pack(side="left")

        # Aperçu kcal
        self.preview_label = ctk.CTkLabel(inner, text="", font=ctk.CTkFont(size=11),
                                          text_color=C_GREEN)
        self.preview_label.pack(anchor="w", pady=(4, 0))
        self.qty_entry.bind("<KeyRelease>", self._update_preview)

        # Bouton Ajouter
        self.add_button = ctk.CTkButton(
            inner,
            text="✚  Ajouter à la journée",
            fg_color=C_GREEN,
            hover_color="#388E3C",
            font=ctk.CTkFont(size=13, weight="bold"),
            height=40,
            corner_radius=10,
            command=self._add_food,
        )
        self.add_button.pack(fill="x", pady=(16, 0))

        # Message retour
        self.add_msg = ctk.CTkLabel(inner, text="", font=ctk.CTkFont(size=11))
        self.add_msg.pack(pady=(8, 0))

        # Raccourcis rapides
        ctk.CTkFrame(inner, height=1, fg_color=C_BORDER).pack(fill="x", pady=14)
        ctk.CTkLabel(inner, text="Ajouts rapides", font=ctk.CTkFont(size=11),
                     text_color=C_GRAY).pack(anchor="w", pady=(0, 8))

        quick = [("🥚 Œuf (60g)", "Œuf entier", 60),
                 ("🍌 Banane (120g)", "Banane", 120),
                 ("🍗 Poulet (150g)", "Poulet grillé", 150)]

        for label, fname, qty in quick:
            ctk.CTkButton(
                inner,
                text=label,
                fg_color="#1a2744",
                hover_color=C_BORDER,
                font=ctk.CTkFont(size=11),
                height=30,
                corner_radius=8,
                command=lambda f=fname, q=qty: self._quick_add(f, q),
            ).pack(fill="x", pady=2)

    def _on_food_selected(self, food):
        self.selected_food = food
        self._update_preview()

    def _update_preview(self, *_):
        if not self.selected_food:
            return
        try:
            qty = float(self.qty_entry.get() or 100)
            kcal = self.selected_food["calories"] * qty / 100
            self.preview_label.configure(text=f"≈ {kcal:.0f} kcal pour {qty:.0f} g")
        except ValueError:
            self.preview_label.configure(text="")

    def _quick_add(self, fname: str, qty: int):
        from data.test_data import FOOD_DATABASE
        food = next((f for f in FOOD_DATABASE if f["name"] == fname), None)
        if food:
            self.food_search._select_food(food)
            self.qty_entry.delete(0, "end")
            self.qty_entry.insert(0, str(qty))
            self._update_preview()

    def _add_food(self):
        if not self.selected_food:
            self.add_msg.configure(text="⚠️  Sélectionnez un aliment.", text_color=C_ORANGE)
            return
        try:
            qty = float(self.qty_entry.get() or 100)
            if qty <= 0:
                raise ValueError
        except ValueError:
            self.add_msg.configure(text="⚠️  Quantité invalide.", text_color=C_ORANGE)
            return

        f = qty / 100
        entry = {
            "name":     self.selected_food["name"],
            "quantity": qty,
            "calories": round(self.selected_food["calories"] * f, 1),
            "proteins": round(self.selected_food["proteins"] * f, 1),
            "carbs":    round(self.selected_food["carbs"]    * f, 1),
            "fats":     round(self.selected_food["fats"]     * f, 1),
        }

        if self.on_add_food:
            success = self.on_add_food(entry)
            if success:
                self.add_msg.configure(
                    text=f"✅  {self.selected_food['name']} ajouté ({entry['calories']:.0f} kcal)",
                    text_color=C_GREEN,
                )
                self.selected_food = None
                self.food_search.clear_selection()
                self.qty_entry.delete(0, "end")
            else:
                self.add_msg.configure(text="⚠️  Erreur lors de l'ajout.", text_color=C_ORANGE)

    def clear_message(self):
        self.add_msg.configure(text="")