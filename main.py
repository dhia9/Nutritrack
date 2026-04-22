"""
NutriTrack — Application principale
Point d'entrée, navigation latérale, gestion des vues.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import customtkinter as ctk
from views.home_view      import HomeView
from views.nutrition_view import NutritionView
from views.stats_view     import StatsView
from data.test_data       import USERS
from utils.constants      import C_SIDEBAR, C_ACTIVE, C_GREEN, C_GRAY, C_BG


class NutriTrackApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("NutriTrack — Suivi Nutritionnel")
        self.geometry("1280x800")
        self.minsize(1050, 680)
        self.configure(fg_color=C_BG)

        self.current_user = USERS[0]   # Profil par défaut au démarrage
        self._build_layout()
        self._show_home()

    # ─────────────────────────────────────────────────────
    def _build_layout(self):
        # ── Sidebar ───────────────────────────────────────
        self.sidebar = ctk.CTkFrame(
            self, width=230, corner_radius=0, fg_color=C_SIDEBAR,
            border_width=1, border_color="#1e2535"
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Logo
        logo = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        logo.pack(pady=(28, 10), padx=20)

        logo_badge = ctk.CTkFrame(logo, fg_color="#1a3a1a", corner_radius=16,
                                   width=56, height=56)
        logo_badge.pack()
        logo_badge.pack_propagate(False)
        ctk.CTkLabel(logo_badge, text="🥗", font=ctk.CTkFont(size=28)).pack(expand=True)

        ctk.CTkLabel(logo, text="NutriTrack",
                     font=ctk.CTkFont(size=20, weight="bold"),
                     text_color=C_GREEN).pack(pady=(8, 1))
        ctk.CTkLabel(logo, text="Suivi nutritionnel local",
                     font=ctk.CTkFont(size=10), text_color=C_GRAY).pack()

        # Séparateur
        ctk.CTkFrame(self.sidebar, height=1, fg_color="#1e2535").pack(
            fill="x", padx=16, pady=18)

        # Titre section
        ctk.CTkLabel(self.sidebar, text="  NAVIGATION",
                     font=ctk.CTkFont(size=10), text_color="#4a4a6a").pack(
            anchor="w", padx=16)

        # Boutons de navigation
        self._nav_buttons: dict[str, ctk.CTkButton] = {}
        nav_items = [
            ("🏠", "Accueil",        self._show_home),
            ("🍽️", "Nutrition",      self._show_nutrition),
            ("📊", "Statistiques",   self._show_stats),
        ]

        for icon, label, cmd in nav_items:
            btn = ctk.CTkButton(
                self.sidebar,
                text=f"   {icon}   {label}",
                anchor="w",
                fg_color="transparent",
                hover_color=C_ACTIVE,
                text_color="white",
                font=ctk.CTkFont(size=13),
                height=44,
                corner_radius=10,
                command=cmd,
            )
            btn.pack(fill="x", padx=10, pady=2)
            self._nav_buttons[label] = btn

        # Séparateur
        ctk.CTkFrame(self.sidebar, height=1, fg_color="#1e2535").pack(
            fill="x", padx=16, pady=18)

        # Section profil
        ctk.CTkLabel(self.sidebar, text="  PROFIL ACTIF",
                     font=ctk.CTkFont(size=10), text_color="#4a4a6a").pack(anchor="w", padx=16)

        self.profile_card = ctk.CTkFrame(
            self.sidebar, fg_color="#131b2e", corner_radius=12,
            border_width=1, border_color="#1e2535"
        )
        self.profile_card.pack(fill="x", padx=10, pady=8)
        self._refresh_profile_card()

        # Version en bas
        ctk.CTkLabel(self.sidebar, text="NutriTrack v1.0 — Local",
                     font=ctk.CTkFont(size=9), text_color="#3a3a5a").pack(side="bottom", pady=14)

        # ── Zone de contenu ────────────────────────────────
        self.content = ctk.CTkFrame(self, fg_color=C_BG, corner_radius=0)
        self.content.pack(side="right", fill="both", expand=True)

    # ─────────────────────────────────────────────────────
    def _refresh_profile_card(self):
        for w in self.profile_card.winfo_children():
            w.destroy()

        u = self.current_user
        inner = ctk.CTkFrame(self.profile_card, fg_color="transparent")
        inner.pack(padx=12, pady=10)

        top = ctk.CTkFrame(inner, fg_color="transparent")
        top.pack(fill="x")

        av = ctk.CTkFrame(top, fg_color="#1a3a1a", corner_radius=30, width=36, height=36)
        av.pack(side="left")
        av.pack_propagate(False)
        ctk.CTkLabel(av, text=u.get("avatar", "👤"), font=ctk.CTkFont(size=16)).pack(expand=True)

        info = ctk.CTkFrame(top, fg_color="transparent")
        info.pack(side="left", padx=8)
        ctk.CTkLabel(info, text=u["name"].split()[0],
                     font=ctk.CTkFont(size=12, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(info, text=u["goal"], font=ctk.CTkFont(size=10),
                     text_color=C_GRAY).pack(anchor="w")

        ctk.CTkLabel(inner,
                     text=f"🎯 {u['target_calories']} kcal  ·  💪 {u['target_proteins']}g prot.",
                     font=ctk.CTkFont(size=10), text_color=C_GRAY).pack(anchor="w", pady=(6, 0))

    # ─────────────────────────────────────────────────────
    def _clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def _set_active_nav(self, active: str):
        for label, btn in self._nav_buttons.items():
            if label == active:
                btn.configure(fg_color=C_ACTIVE, text_color=C_GREEN)
            else:
                btn.configure(fg_color="transparent", text_color="white")

    # ─────────────────────────────────────────────────────
    def _show_home(self):
        self._clear_content()
        self._set_active_nav("Accueil")
        HomeView(self.content, self).pack(fill="both", expand=True)

    def _show_nutrition(self):
        self._clear_content()
        self._set_active_nav("Nutrition")
        NutritionView(self.content, self).pack(fill="both", expand=True)

    def _show_stats(self):
        self._clear_content()
        self._set_active_nav("Statistiques")
        StatsView(self.content, self).pack(fill="both", expand=True)

    # ─────────────────────────────────────────────────────
    def set_user(self, user: dict):
        self.current_user = user
        self._refresh_profile_card()


# ══════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = NutriTrackApp()
    try:
        app.mainloop()
    except KeyboardInterrupt:
        app.destroy()
        print("Application stopped.")
