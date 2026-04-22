"""
NutriTrack — Vue Statistiques
4 graphiques Matplotlib intégrés + score de cohérence nutritionnelle.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import customtkinter as ctk
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from datetime import datetime

from data.test_data import USERS, generate_history
from utils.constants import C_CARD, C_GREEN, C_ORANGE, C_RED, C_BLUE, C_PURPLE, C_GRAY, C_BORDER, C_TEAL

# ══════════════════════════════════════════════════════════
# THÈME MATPLOTLIB
# ══════════════════════════════════════════════════════════
MPLRC = {
    "figure.facecolor":  "#16213e",
    "axes.facecolor":    "#111929",
    "axes.edgecolor":    "#2a2a4a",
    "axes.labelcolor":   "#9090b0",
    "text.color":        "#c0c0d0",
    "xtick.color":       "#606080",
    "ytick.color":       "#606080",
    "xtick.labelsize":   8,
    "ytick.labelsize":   8,
    "grid.color":        "#252545",
    "grid.alpha":        0.7,
    "legend.facecolor":  "#16213e",
    "legend.edgecolor":  "#2a2a4a",
    "legend.fontsize":   8,
    "lines.linewidth":   2.2,
}
plt.rcParams.update(MPLRC)


class StatsView(ctk.CTkFrame):
    def __init__(self, parent, app):
        super().__init__(parent, fg_color="transparent")
        self.app     = app
        self.user    = app.current_user if app.current_user else USERS[0]
        self.history = generate_history(self.user, 30)
        self.period  = 7
        self._build()

    # ─────────────────────────────────────────────────────
    def _build(self):
        # ── En-tête ──────────────────────────────────────
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(20, 8))

        left = ctk.CTkFrame(header, fg_color="transparent")
        left.pack(side="left")
        ctk.CTkLabel(left, text="📊  Statistiques nutritionnelles",
                     font=ctk.CTkFont(size=24, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(left, text=f"Profil : {self.user['name']}  ·  Objectif : {self.user['goal']}",
                     font=ctk.CTkFont(size=12), text_color=C_GRAY).pack(anchor="w", pady=(2, 0))

        # Sélecteur de période
        period_frame = ctk.CTkFrame(header, fg_color=C_CARD, corner_radius=10)
        period_frame.pack(side="right")

        self.btn_7  = ctk.CTkButton(period_frame, text="7 jours",  width=80,
                                     fg_color=C_GREEN, hover_color="#388E3C",
                                     font=ctk.CTkFont(size=12),
                                     command=lambda: self._set_period(7))
        self.btn_7.pack(side="left", padx=4, pady=4)

        self.btn_30 = ctk.CTkButton(period_frame, text="30 jours", width=80,
                                     fg_color="transparent", border_width=1,
                                     border_color=C_BORDER,
                                     font=ctk.CTkFont(size=12),
                                     command=lambda: self._set_period(30))
        self.btn_30.pack(side="left", padx=(0, 4), pady=4)

        # ── Score cards ───────────────────────────────────
        self._build_score_cards()

        # ── Zone scrollable pour les graphiques ───────────
        self.charts_scroll = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color=C_BORDER,
        )
        self.charts_scroll.pack(fill="both", expand=True, padx=20, pady=8)

        self._render_all_charts()

    # ─────────────────────────────────────────────────────
    def _build_score_cards(self):
        self.score_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.score_frame.pack(fill="x", padx=20, pady=6)
        self._refresh_score_cards()

    def _refresh_score_cards(self):
        for w in self.score_frame.winfo_children():
            w.destroy()

        data = self.history
        tgt  = self.user["target_calories"]

        # Score de cohérence : jours où les calories sont à ±10% de l'objectif
        good  = sum(1 for d in data if abs(d["calories"] - tgt) / tgt <= 0.10)
        score = int(good / len(data) * 100) if data else 0

        avg_cal  = int(sum(d["calories"] for d in data) / len(data))
        avg_prot = int(sum(d["proteins"] for d in data) / len(data))
        over_salt = sum(1 for d in data if d["salt"] > self.user["target_salt"])

        score_color = C_GREEN if score >= 70 else (C_ORANGE if score >= 45 else C_RED)

        metrics = [
            ("🎯 Score de cohérence", f"{score}%",          "jours dans l'objectif (±10%)",  score_color),
            ("🔥 Moy. calorique",     f"{avg_cal} kcal",    "moyenne sur 30 jours",          C_BLUE),
            ("💪 Moy. protéines",     f"{avg_prot} g",      "moyenne sur 30 jours",          C_PURPLE),
            ("🧂 Dépass. sel",        f"{over_salt} jours", "au-dessus du seuil OMS",        C_RED if over_salt > 10 else C_ORANGE),
        ]

        for title, value, subtitle, color in metrics:
            card = ctk.CTkFrame(self.score_frame, fg_color=C_CARD, corner_radius=12)
            card.pack(side="left", fill="both", expand=True, padx=5)

            # Barre de couleur
            ctk.CTkFrame(card, height=4, fg_color=color, corner_radius=12).pack(fill="x")

            inner = ctk.CTkFrame(card, fg_color="transparent")
            inner.pack(fill="both", padx=14, pady=10)

            ctk.CTkLabel(inner, text=title, font=ctk.CTkFont(size=11), text_color=C_GRAY).pack(anchor="w")
            ctk.CTkLabel(inner, text=value,  font=ctk.CTkFont(size=24, weight="bold"),
                         text_color=color).pack(anchor="w", pady=(3, 1))
            ctk.CTkLabel(inner, text=subtitle, font=ctk.CTkFont(size=10), text_color=C_GRAY).pack(anchor="w")

    # ─────────────────────────────────────────────────────
    def _set_period(self, period: int):
        self.period = period

        if period == 7:
            self.btn_7.configure(fg_color=C_GREEN, border_width=0)
            self.btn_30.configure(fg_color="transparent", border_width=1)
        else:
            self.btn_30.configure(fg_color=C_GREEN, border_width=0)
            self.btn_7.configure(fg_color="transparent", border_width=1)

        for w in self.charts_scroll.winfo_children():
            w.destroy()
        self._render_all_charts()

    def _period_data(self) -> list:
        return self.history[-self.period:]

    # ─────────────────────────────────────────────────────
    def _render_all_charts(self):
        data = self._period_data()

        # 1. Courbe calories
        self._chart_calories(data)

        # 2. Camembert + Histogramme côte à côte
        row = ctk.CTkFrame(self.charts_scroll, fg_color="transparent")
        row.pack(fill="x", pady=8)
        self._chart_macros_pie(data, row)
        self._chart_macros_bar(data, row)

        # 3. Courbes sel & sucre
        self._chart_salt_sugar(data)

    # ─────────────────────────────────────────────────────
    def _card(self, parent, title: str, fill_x: bool = True) -> ctk.CTkFrame:
        card = ctk.CTkFrame(parent, fg_color=C_CARD, corner_radius=12)
        if fill_x:
            card.pack(fill="x", pady=6)
        else:
            card.pack(side="left", fill="both", expand=True, padx=4)
        ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=14, weight="bold")).pack(
            anchor="w", padx=16, pady=(14, 6))
        return card

    def _embed(self, fig, card: ctk.CTkFrame):
        canvas = FigureCanvasTkAgg(fig, master=card)
        canvas.get_tk_widget().pack(fill="both", padx=12, pady=(0, 14))
        canvas.draw()
        plt.close(fig)

    def _spines(self, ax):
        for sp in ax.spines.values():
            sp.set_edgecolor("#2a2a4a")

    # ─────────────────────────────────────────────────────
    # GRAPHIQUE 1 — Évolution calorique
    # ─────────────────────────────────────────────────────
    def _chart_calories(self, data: list):
        card = self._card(self.charts_scroll, "🔥  Évolution des apports caloriques")

        fig, ax = plt.subplots(figsize=(10, 3.4))
        dates    = [datetime.strptime(d["date"], "%Y-%m-%d") for d in data]
        calories = [d["calories"] for d in data]
        tgt      = self.user["target_calories"]

        # Zone colorée selon dépassement
        over   = [c if c > tgt else tgt  for c in calories]
        under  = [c if c <= tgt else tgt for c in calories]

        ax.fill_between(dates, tgt, over,  where=[c > tgt  for c in calories],
                        alpha=0.25, color=C_RED,   label="_nolegend_", interpolate=True)
        ax.fill_between(dates, 0,   under, alpha=0.12, color=C_GREEN, interpolate=True)

        # Courbe principale
        ax.plot(dates, calories, color=C_GREEN, linewidth=2.5, zorder=3, label="Consommé")
        ax.scatter(dates, calories,
                   c=[C_RED if c > tgt else C_GREEN for c in calories],
                   s=28, zorder=4)

        # Ligne objectif
        ax.axhline(tgt, color=C_ORANGE, linewidth=1.8, linestyle="--",
                   label=f"Objectif ({tgt} kcal)", alpha=0.85)

        # Moyenne
        avg = int(sum(calories) / len(calories))
        ax.axhline(avg, color=C_BLUE, linewidth=1.2, linestyle=":",
                   label=f"Moyenne ({avg} kcal)", alpha=0.75)

        # Formatage
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
        ax.xaxis.set_major_locator(mdates.DayLocator(interval=max(1, len(data) // 7)))
        ax.set_ylabel("kcal")
        ax.grid(True, axis="y")
        ax.legend(loc="upper left")
        self._spines(ax)
        fig.tight_layout(pad=1.2)

        self._embed(fig, card)

    # ─────────────────────────────────────────────────────
    # GRAPHIQUE 2 — Camembert macronutriments
    # ─────────────────────────────────────────────────────
    def _chart_macros_pie(self, data: list, parent):
        card = ctk.CTkFrame(parent, fg_color=C_CARD, corner_radius=12)
        card.pack(side="left", fill="both", expand=True, padx=(0, 4))
        ctk.CTkLabel(card, text="🥧  Répartition des macros",
                     font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=16, pady=(14, 6))

        avg_p = sum(d["proteins"] for d in data) / len(data)
        avg_c = sum(d["carbs"]    for d in data) / len(data)
        avg_f = sum(d["fats"]     for d in data) / len(data)

        # Conversion en kcal
        sizes  = [avg_p * 4, avg_c * 4, avg_f * 9]
        labels = [f"Protéines\n{avg_p:.0f} g",
                  f"Glucides\n{avg_c:.0f} g",
                  f"Lipides\n{avg_f:.0f} g"]
        colors  = [C_PURPLE, C_BLUE, C_ORANGE]
        explode = (0.04, 0.04, 0.04)

        fig, ax = plt.subplots(figsize=(4.8, 3.8))

        wedges, texts, autotexts = ax.pie(
            sizes, labels=labels, colors=colors,
            autopct="%1.0f%%", explode=explode,
            startangle=90,
            textprops={"color": "#c0c0d0", "fontsize": 9},
            wedgeprops={"edgecolor": "#16213e", "linewidth": 2.5},
        )
        for at in autotexts:
            at.set_fontweight("bold")
            at.set_fontsize(9)
            at.set_color("white")

        # Objectifs cibles en légende
        tgt_p = self.user["target_proteins"]
        tgt_c = self.user["target_carbs"]
        tgt_f = self.user["target_fats"]
        ax.set_title(
            f"Cibles : P {tgt_p}g  |  G {tgt_c}g  |  L {tgt_f}g",
            fontsize=9, color=C_GRAY, pad=8
        )

        fig.tight_layout()
        self._embed(fig, card)

    # ─────────────────────────────────────────────────────
    # GRAPHIQUE 3 — Histogramme consommé vs objectif
    # ─────────────────────────────────────────────────────
    def _chart_macros_bar(self, data: list, parent):
        card = ctk.CTkFrame(parent, fg_color=C_CARD, corner_radius=12)
        card.pack(side="right", fill="both", expand=True, padx=(4, 0))
        ctk.CTkLabel(card, text="📊  Consommé vs Objectif (moy.)",
                     font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=16, pady=(14, 6))

        n    = len(data)
        avgs = {
            "Calories\n(÷10)": (sum(d["calories"] for d in data) / n / 10,
                                 self.user["target_calories"] / 10),
            "Protéines\n(g)":  (sum(d["proteins"] for d in data) / n,
                                 self.user["target_proteins"]),
            "Glucides\n(g)":   (sum(d["carbs"]    for d in data) / n,
                                 self.user["target_carbs"]),
            "Lipides\n(g)":    (sum(d["fats"]     for d in data) / n,
                                 self.user["target_fats"]),
        }

        labels   = list(avgs.keys())
        consumed = [v[0] for v in avgs.values()]
        targets  = [v[1] for v in avgs.values()]
        bar_cols = [C_GREEN, C_PURPLE, C_BLUE, C_ORANGE]

        x     = np.arange(len(labels))
        width = 0.36

        fig, ax = plt.subplots(figsize=(4.8, 3.8))

        bars_c = ax.bar(x - width / 2, consumed, width,
                        color=bar_cols, alpha=0.88, label="Moy. consommé", zorder=3)
        bars_t = ax.bar(x + width / 2, targets,  width,
                        color="#3a3a5a", alpha=0.90, label="Objectif",
                        hatch="///", edgecolor="#5a5a7a", zorder=3)

        # Labels valeurs
        for bar in bars_c:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 0.5,
                    f"{h:.0f}", ha="center", va="bottom", fontsize=7, color="#c0c0d0")

        ax.set_xticks(x)
        ax.set_xticklabels(labels, fontsize=8)
        ax.grid(True, axis="y", zorder=0)
        ax.legend()
        self._spines(ax)
        fig.tight_layout(pad=1.0)
        self._embed(fig, card)

    # ─────────────────────────────────────────────────────
    # GRAPHIQUE 4 — Courbes sel & sucre avec seuils
    # ─────────────────────────────────────────────────────
    def _chart_salt_sugar(self, data: list):
        card = self._card(self.charts_scroll, "⚠️  Évolution sel & sucre")

        fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))

        configs = [
            (axes[0], "salt",  "Sel (g)",   self.user["target_salt"],  C_RED,    "🧂"),
            (axes[1], "sugar", "Sucre (g)", self.user["target_sugar"], C_ORANGE, "🍬"),
        ]

        dates = [datetime.strptime(d["date"], "%Y-%m-%d") for d in data]

        for ax, key, ylabel, threshold, color, icon in configs:
            values = [d[key] for d in data]
            pt_colors = [C_RED if v > threshold else C_GREEN for v in values]

            # Zones
            ax.fill_between(dates, threshold, [max(v, threshold) for v in values],
                            where=[v > threshold for v in values],
                            alpha=0.20, color=C_RED, interpolate=True)
            ax.fill_between(dates, 0, [min(v, threshold) for v in values],
                            alpha=0.10, color=C_GREEN, interpolate=True)

            # Courbe + points
            ax.plot(dates, values, color=color, linewidth=2.2, zorder=3)
            ax.scatter(dates, values, c=pt_colors, s=26, zorder=5, edgecolors="none")

            # Seuil
            ax.axhline(threshold, color=C_RED, linewidth=1.6, linestyle="--",
                       label=f"Seuil ({threshold} g)", alpha=0.80)

            # Moyenne
            avg = sum(values) / len(values)
            ax.axhline(avg, color=color, linewidth=1.1, linestyle=":",
                       label=f"Moy. ({avg:.1f} g)", alpha=0.75)

            # Nombre de dépassements
            n_over = sum(1 for v in values if v > threshold)
            ax.set_title(
                f"{icon} {ylabel}  —  {n_over}/{len(data)} jours au-dessus du seuil",
                fontsize=10, color="#c0c0d0", pad=6
            )
            ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
            ax.xaxis.set_major_locator(mdates.DayLocator(interval=max(1, len(data) // 6)))
            ax.set_ylabel("grammes")
            ax.grid(True, axis="y")
            ax.legend(loc="upper right")
            self._spines(ax)

        fig.tight_layout(pad=1.5)
        self._embed(fig, card)
