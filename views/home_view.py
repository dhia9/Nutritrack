"""
NutriTrack — Vue Accueil
Sélection de profil et création d'un nouveau profil.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import customtkinter as ctk
from data.test_data import USERS, generate_history
from utils.constants import C_CARD, C_GREEN, C_ORANGE, C_RED, C_BLUE, C_PURPLE, C_GRAY, C_BG, GOAL_COLORS, lighten_color


class HomeView(ctk.CTkFrame):
    def __init__(self, parent, app):
        super().__init__(parent, fg_color="transparent")
        self.app = app
        self._build()

    # ─────────────────────────────────────────────────────
    def _build(self):
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=0, pady=0)

        # ── En-tête ──────────────────────────────────────
        header = ctk.CTkFrame(scroll, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(30, 5))

        ctk.CTkLabel(
            header,
            text="Bienvenue sur NutriTrack 🥗",
            font=ctk.CTkFont(size=26, weight="bold"),
        ).pack(anchor="w")
        ctk.CTkLabel(
            header,
            text="Sélectionnez un profil ou créez-en un nouveau pour commencer.",
            font=ctk.CTkFont(size=13),
            text_color=C_GRAY,
        ).pack(anchor="w", pady=(4, 0))

        # Séparateur
        ctk.CTkFrame(scroll, height=1, fg_color="#333355").pack(
            fill="x", padx=30, pady=20
        )

        # ── Profils existants ────────────────────────────
        ctk.CTkLabel(
            scroll,
            text="  Profils existants",
            font=ctk.CTkFont(size=16, weight="bold"),
        ).pack(anchor="w", padx=30, pady=(0, 12))

        cards_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        cards_frame.pack(fill="x", padx=30)

        for user in USERS:
            self._build_profile_card(cards_frame, user)

        # Séparateur
        ctk.CTkFrame(scroll, height=1, fg_color="#333355").pack(
            fill="x", padx=30, pady=28
        )

        # ── Créer un profil ──────────────────────────────
        ctk.CTkLabel(
            scroll,
            text="  Créer un nouveau profil",
            font=ctk.CTkFont(size=16, weight="bold"),
        ).pack(anchor="w", padx=30, pady=(0, 15))

        self._build_create_form(scroll)

    # ─────────────────────────────────────────────────────
    def _build_profile_card(self, parent, user: dict):
        history = generate_history(user, 30)
        today   = history[-1] if history else {}

        cal_pct = min(1.0, today.get("calories", 0) / user["target_calories"])
        goal_color = GOAL_COLORS.get(user["goal"], C_GREEN)

        # Carte
        card = ctk.CTkFrame(parent, fg_color=C_CARD, corner_radius=14)
        card.pack(side="left", fill="both", expand=True, padx=6, pady=4)

        # Bandeau couleur en haut
        accent = ctk.CTkFrame(card, height=5, fg_color=goal_color, corner_radius=14)
        accent.pack(fill="x", pady=(0, 0))

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=18, pady=14)

        # Avatar + nom
        top = ctk.CTkFrame(inner, fg_color="transparent")
        top.pack(fill="x")

        avatar_frame = ctk.CTkFrame(
            top,
            fg_color=lighten_color(goal_color, factor=0.88),
            corner_radius=50,
            width=52,
            height=52,
        )
        avatar_frame.pack(side="left")
        avatar_frame.pack_propagate(False)
        ctk.CTkLabel(avatar_frame, text=user["avatar"], font=ctk.CTkFont(size=22)).pack(expand=True)

        info = ctk.CTkFrame(top, fg_color="transparent")
        info.pack(side="left", padx=12, fill="y")
        ctk.CTkLabel(info, text=user["name"], font=ctk.CTkFont(size=15, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(
            info,
            text=f"{user['age']} ans · {user['weight']} kg · {user['height']} cm",
            font=ctk.CTkFont(size=11),
            text_color=C_GRAY,
        ).pack(anchor="w")

        # Badge objectif
        badge = ctk.CTkFrame(
            inner,
            fg_color=lighten_color(goal_color, factor=0.92),
            corner_radius=20,
        )
        badge.pack(anchor="w", pady=(10, 8))
        ctk.CTkLabel(
            badge,
            text=f" 🎯  {user['goal']} ",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color=goal_color,
        ).pack(padx=6, pady=3)

        # Calories du jour
        ctk.CTkLabel(
            inner,
            text="Calories aujourd'hui",
            font=ctk.CTkFont(size=11),
            text_color=C_GRAY,
        ).pack(anchor="w")

        cal_row = ctk.CTkFrame(inner, fg_color="transparent")
        cal_row.pack(fill="x", pady=(3, 6))
        ctk.CTkLabel(
            cal_row,
            text=f"{today.get('calories', 0)} kcal",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=goal_color,
        ).pack(side="left")
        ctk.CTkLabel(
            cal_row,
            text=f" / {user['target_calories']} kcal",
            font=ctk.CTkFont(size=11),
            text_color=C_GRAY,
        ).pack(side="left", pady=(5, 0))

        ctk.CTkProgressBar(
            inner,
            progress_color=goal_color,
            fg_color="#2a2a4a",
            height=8,
            corner_radius=4,
        ).pack(fill="x")

        # (hack: set value après pack)
        prog = inner.winfo_children()[-1]
        prog.set(cal_pct)

        # Macros résumé
        macros_frame = ctk.CTkFrame(inner, fg_color="transparent")
        macros_frame.pack(fill="x", pady=(12, 8))

        for label, val, unit, color in [
            ("P", today.get("proteins", 0), "g", C_PURPLE),
            ("G", today.get("carbs",    0), "g", C_BLUE),
            ("L", today.get("fats",     0), "g", C_ORANGE),
        ]:
            m = ctk.CTkFrame(
                macros_frame,
                fg_color=lighten_color(color, factor=0.92),
                corner_radius=8,
            )
            m.pack(side="left", expand=True, fill="x", padx=2)
            ctk.CTkLabel(m, text=label, font=ctk.CTkFont(size=10), text_color=C_GRAY).pack(pady=(5, 0))
            ctk.CTkLabel(
                m,
                text=f"{val:.0f}{unit}",
                font=ctk.CTkFont(size=13, weight="bold"),
                text_color=color,
            ).pack(pady=(0, 5))

        # Bouton sélection
        ctk.CTkButton(
            inner,
            text="Sélectionner ce profil",
            fg_color=goal_color,
            hover_color=lighten_color(goal_color, factor=0.12),
            font=ctk.CTkFont(size=12, weight="bold"),
            height=34,
            corner_radius=8,
            command=lambda u=user: self._select_user(u),
        ).pack(fill="x", pady=(8, 0))

    # ─────────────────────────────────────────────────────
    def _build_create_form(self, parent):
        form_card = ctk.CTkFrame(parent, fg_color=C_CARD, corner_radius=14)
        form_card.pack(fill="x", padx=30, pady=(0, 30))

        inner = ctk.CTkFrame(form_card, fg_color="transparent")
        inner.pack(fill="both", padx=25, pady=20)

        # Ligne 1 : Nom / Âge
        row1 = ctk.CTkFrame(inner, fg_color="transparent")
        row1.pack(fill="x", pady=(0, 10))

        self.f_name = self._field(row1, "Prénom et nom", side="left", expand=True)
        self.f_age  = self._field(row1, "Âge", width=90, side="left")

        # Ligne 2 : Taille / Poids / Sexe
        row2 = ctk.CTkFrame(inner, fg_color="transparent")
        row2.pack(fill="x", pady=(0, 10))

        self.f_height = self._field(row2, "Taille (cm)", width=120, side="left")
        self.f_weight = self._field(row2, "Poids (kg)", width=120, side="left")

        sex_frame = ctk.CTkFrame(row2, fg_color="transparent")
        sex_frame.pack(side="left", fill="y", padx=(0, 12))
        ctk.CTkLabel(sex_frame, text="Sexe", font=ctk.CTkFont(size=11), text_color=C_GRAY).pack(anchor="w", pady=(0, 4))
        self.sex_var = ctk.StringVar(value="Homme")
        sex_row = ctk.CTkFrame(sex_frame, fg_color="transparent")
        sex_row.pack(anchor="w")
        for s in ["Homme", "Femme"]:
            ctk.CTkRadioButton(sex_row, text=s, variable=self.sex_var, value=s,
                               font=ctk.CTkFont(size=12)).pack(side="left", padx=(0, 12))

        # Ligne 3 : Objectif
        row3 = ctk.CTkFrame(inner, fg_color="transparent")
        row3.pack(fill="x", pady=(0, 10))

        goal_frame = ctk.CTkFrame(row3, fg_color="transparent")
        goal_frame.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(goal_frame, text="Objectif physique", font=ctk.CTkFont(size=11), text_color=C_GRAY).pack(anchor="w")
        self.goal_var = ctk.StringVar(value="Maintien")
        ctk.CTkOptionMenu(
            goal_frame,
            variable=self.goal_var,
            values=["Prise de masse", "Perte de poids", "Maintien"],
            width=200,
            font=ctk.CTkFont(size=12),
        ).pack(anchor="w")

        # Message de retour
        self.form_msg = ctk.CTkLabel(inner, text="", font=ctk.CTkFont(size=12))
        self.form_msg.pack(pady=(12, 4))

        # Bouton
        ctk.CTkButton(
            inner,
            text="✚  Créer le profil",
            fg_color=C_GREEN,
            hover_color="#388E3C",
            font=ctk.CTkFont(size=13, weight="bold"),
            height=40,
            corner_radius=10,
            command=self._create_profile,
        ).pack(pady=(0, 4))

    # ─────────────────────────────────────────────────────
    def _field(self, parent, placeholder, width=None, side="top", expand=False):
        """Crée un champ de saisie avec label."""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        if side == "left":
            frame.pack(side="left", fill="x", expand=expand, padx=(0, 12), pady=(0, 6))
        else:
            frame.pack(fill="x", pady=(0, 6))

        ctk.CTkLabel(frame, text=placeholder, font=ctk.CTkFont(size=11), text_color=C_GRAY).pack(anchor="w", pady=(0, 4))
        kw = {"font": ctk.CTkFont(size=12), "corner_radius": 8, "border_width": 1,
              "border_color": "#333355"}
        if width:
            kw["width"] = width
        entry = ctk.CTkEntry(frame, **kw)
        entry.pack(anchor="w", fill="x")
        return entry

    # ─────────────────────────────────────────────────────
    def _select_user(self, user: dict):
        self.app.set_user(user)
        self.app._show_nutrition()

    def _create_profile(self):
        name = self.f_name.get().strip()
        if not name:
            self.form_msg.configure(text="⚠️  Veuillez saisir un nom.", text_color=C_ORANGE)
            return
        self.form_msg.configure(
            text=f"✅  Profil « {name} » créé avec succès !",
            text_color=C_GREEN,
        )
