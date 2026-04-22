"""
NutriTrack — Composant Recherche Aliment
Recherche avec autocomplétion et sélection d'aliments.
"""

import customtkinter as ctk
from data.test_data import FOOD_DATABASE
from utils.constants import C_CARD, C_GREEN, C_GRAY, C_BORDER


class FoodSearch(ctk.CTkFrame):
    def __init__(self, parent, on_food_selected=None):
        super().__init__(parent, fg_color="transparent")
        self.on_food_selected = on_food_selected
        self.selected_food = None
        self.dropdown_visible = False
        self._build()

    def _build(self):
        # Recherche avec autocomplétion
        ctk.CTkLabel(self, text="Rechercher un aliment", font=ctk.CTkFont(size=11),
                     text_color=C_GRAY).pack(anchor="w")

        search_container = ctk.CTkFrame(self, fg_color="transparent")
        search_container.pack(fill="x", pady=(4, 0))

        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", self._on_search_change)

        self.search_entry = ctk.CTkEntry(
            search_container,
            textvariable=self.search_var,
            placeholder_text="ex : poulet, riz, avocat…",
            font=ctk.CTkFont(size=12),
            corner_radius=8,
            border_width=1,
            border_color=C_BORDER,
        )
        self.search_entry.pack(fill="x")

        # Dropdown résultats
        self.dropdown = ctk.CTkScrollableFrame(
            self,
            fg_color="#0f1628",
            corner_radius=8,
            height=160,
            scrollbar_button_color=C_BORDER,
        )
        # Ne pas packer tout de suite — apparaît au premier résultat

        # Aliment sélectionné
        self.selected_label = ctk.CTkLabel(
            self,
            text="Aucun aliment sélectionné",
            font=ctk.CTkFont(size=11),
            text_color=C_GRAY,
        )
        self.selected_label.pack(anchor="w", pady=(12, 2))

        self.food_info_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.food_info_frame.pack(fill="x")

    def _on_search_change(self, *_):
        query = self.search_var.get().strip().lower()

        for w in self.dropdown.winfo_children():
            w.destroy()

        if not query:
            self.dropdown.pack_forget()
            self.dropdown_visible = False
            return

        matches = [f for f in FOOD_DATABASE if query in f["name"].lower()][:8]

        if not matches:
            self.dropdown.pack_forget()
            self.dropdown_visible = False
            return

        if not self.dropdown_visible:
            self.dropdown.pack(fill="x", pady=(2, 0))
            self.dropdown_visible = True

        for food in matches:
            row = ctk.CTkFrame(self.dropdown, fg_color="transparent", corner_radius=6)
            row.pack(fill="x", pady=1)

            btn = ctk.CTkButton(
                row,
                text=f"  {food['name']}",
                anchor="w",
                fg_color="transparent",
                hover_color=C_BORDER,
                font=ctk.CTkFont(size=12),
                height=32,
                command=lambda f=food: self._select_food(f),
            )
            btn.pack(side="left", fill="x", expand=True)

            ctk.CTkLabel(
                row,
                text=f"{food['calories']} kcal/100g",
                font=ctk.CTkFont(size=10),
                text_color=C_GRAY,
            ).pack(side="right", padx=8)

    def _select_food(self, food: dict):
        self.selected_food = food
        self.search_var.set(food["name"])
        self.dropdown.pack_forget()
        self.dropdown_visible = False

        self.selected_label.configure(
            text=f"✅  {food['name']} sélectionné",
            text_color=C_GREEN,
        )

        # Afficher les infos nutritionnelles pour 100g
        for w in self.food_info_frame.winfo_children():
            w.destroy()

        info_row = ctk.CTkFrame(self.food_info_frame, fg_color="#1a2744", corner_radius=8)
        info_row.pack(fill="x", pady=4)

        for k, v, c in [
            ("P", food["proteins"], "#ab47bc"),
            ("G", food["carbs"],    "#42a5f5"),
            ("L", food["fats"],     "#ff9800"),
        ]:
            chip = ctk.CTkFrame(info_row, fg_color=c + "22", corner_radius=6)
            chip.pack(side="left", padx=4, pady=6)
            ctk.CTkLabel(chip, text=f"{k} {v}g", font=ctk.CTkFont(size=10),
                         text_color=c).pack(padx=8, pady=3)

        if self.on_food_selected:
            self.on_food_selected(food)

    def get_selected_food(self):
        return self.selected_food

    def clear_selection(self):
        self.selected_food = None
        self.search_var.set("")
        self.selected_label.configure(text="Aucun aliment sélectionné", text_color=C_GRAY)
        for w in self.food_info_frame.winfo_children():
            w.destroy()