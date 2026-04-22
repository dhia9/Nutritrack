"""
NutriTrack — Constantes et utilitaires communs
Couleurs, fonctions utilitaires partagées.
"""

# ══════════════════════════════════════════════════════════
# COULEURS GLOBALES
# ══════════════════════════════════════════════════════════
C_CARD   = "#16213e"
C_GREEN  = "#4CAF50"
C_ORANGE = "#ff9800"
C_RED    = "#ef5350"
C_BLUE   = "#42a5f5"
C_PURPLE = "#ab47bc"
C_GRAY   = "#8080a0"
C_BG     = "#1a1a2e"
C_BORDER = "#2a2a4a"
C_SIDEBAR = "#0d1117"
C_ACTIVE = "#1a3a1a"
C_TEAL   = "#26c6da"

GOAL_COLORS = {
    "Prise de masse": C_BLUE,
    "Perte de poids": C_GREEN,
    "Maintien":       C_ORANGE,
}


def lighten_color(hex_color: str, factor: float = 0.75) -> str:
    """Return a valid hex color lightened toward white."""
    color = hex_color.lstrip("#")
    if len(color) != 6:
        return hex_color
    r = int(color[0:2], 16)
    g = int(color[2:4], 16)
    b = int(color[4:6], 16)
    r = min(255, int(r + (255 - r) * factor))
    g = min(255, int(g + (255 - g) * factor))
    b = min(255, int(b + (255 - b) * factor))
    return f"#{r:02x}{g:02x}{b:02x}"


def compute_totals(foods: list) -> dict:
    """Calcule les totaux nutritionnels d'une liste d'aliments."""
    return {
        "calories": sum(f["calories"] for f in foods),
        "proteins": sum(f["proteins"] for f in foods),
        "carbs":    sum(f["carbs"]    for f in foods),
        "fats":     sum(f["fats"]     for f in foods),
    }