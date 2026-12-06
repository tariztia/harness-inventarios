"""Diagrama de bloques del proyecto para el paper (docs/figuras/p6/fig_p6_diagrama.{png,pdf}).

Uso: python scripts/diagrama_bloques.py

Cuatro franjas: el entorno (generador, prompt, modelo, herramienta y verificador), los datos
de entrenamiento (trazas en train verificadas), el entrenamiento (SFT, GRPO y DPO con LoRA) y la
evaluación. Reemplaza a docs/figuras/figura1_flujo.png, que es de la Entrega 2.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "docs" / "figuras" / "p6"
SURFACE = "#ffffff"
INK = "#1f1f1e"
MUTED = "#6b6a63"
LANE = "#f4f3ef"
# Un color por rol, de la paleta validada de figuras_p6.py.
ENV, MODEL, TOOL, CHECK = "#00b894", "#257de0", "#f47230", "#6b6a63"


def box(ax, x, y, w, h, title, body, color, title_size=9, body_size=7.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
                                facecolor=SURFACE, edgecolor=color, linewidth=1.5, zorder=2))
    if title:
        ax.text(x + w / 2, y + h - 0.022, title, ha="center", va="top", fontsize=title_size, color=INK,
                weight="bold", zorder=3)
    if body:
        ax.text(x + w / 2, y + h - 0.062, body, ha="center", va="top", fontsize=body_size, color=MUTED,
                linespacing=1.3, zorder=3)


def arrow(ax, start, end, label=None, rad=0.0, label_xy=None, ha="center"):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=10, color=MUTED, linewidth=1.1,
                                 connectionstyle=f"arc3,rad={rad}", zorder=1, shrinkA=0, shrinkB=0))
    if label:
        lx, ly = label_xy or ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2 + 0.012)
        ax.text(lx, ly, label, ha=ha, va="bottom", fontsize=7, color=MUTED, zorder=3,
                bbox={"facecolor": LANE, "edgecolor": "none", "pad": 0.6})


def lane(ax, y, h, title, title_x=0.003):
    ax.add_patch(FancyBboxPatch((-0.005, y), 1.01, h, boxstyle="round,pad=0,rounding_size=0.01",
                                facecolor=LANE, edgecolor="none", zorder=0))
    ax.text(title_x, y + h - 0.012, title, ha="left", va="top", fontsize=8, color=INK, weight="bold", zorder=3)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 6.6), facecolor=SURFACE)
    ax.set_xlim(-0.01, 1.01)
    ax.set_ylim(-0.01, 1.01)
    ax.axis("off")

    # 1. Entorno -------------------------------------------------------------------------
    lane(ax, 0.60, 0.385, "1. Entorno (harness)")
    by, bh = 0.765, 0.165
    box(ax, 0.01, by, 0.17, bh, "Generador",
        "3 familias × 3 niveles\ninventario y pedidos\nsolver → expected", ENV)
    box(ax, 0.23, by, 0.19, bh, "Prompt",
        "reglas + solicitud\nvisible: tabla de inventario\ntools: catálogo + herramienta", ENV)
    box(ax, 0.47, by, 0.19, bh, "Qwen3-1.7B",
        "con thinking\nrazona en <think>\ntermina con <answer>", MODEL)
    box(ax, 0.44, 0.615, 0.25, 0.095, "get_inventory", "formato nativo de Qwen3, máx. 2 rondas", TOOL,
        title_size=8.5, body_size=7)
    box(ax, 0.72, by, 0.27, bh, "Verificador → recompensa 0/1",
        "re-ejecuta las llamadas y exige los datos\nun solo <answer>, valores sin ambigüedad\n"
        "cada campo contra expected", CHECK)
    arrow(ax, (0.18, by + bh / 2), (0.23, by + bh / 2))
    arrow(ax, (0.42, by + bh / 2), (0.47, by + bh / 2))
    arrow(ax, (0.66, by + bh / 2), (0.72, by + bh / 2), "respuesta", label_xy=(0.69, by + bh / 2 + 0.012))
    arrow(ax, (0.545, by), (0.545, 0.71), "llama", label_xy=(0.515, 0.722))
    arrow(ax, (0.585, 0.71), (0.585, by), "registros", label_xy=(0.622, 0.722))
    arrow(ax, (0.095, by + bh), (0.855, by + bh), "expected (el modelo no lo ve)", rad=-0.1,
          label_xy=(0.475, 0.952))

    # 2. Datos ---------------------------------------------------------------------------
    lane(ax, 0.40, 0.18, "2. Datos de entrenamiento (train, Kaggle T4 con vLLM)")
    dy, dh = 0.415, 0.125
    box(ax, 0.01, dy, 0.27, dh, "Trazas SFT", "respuestas con recompensa 1\n(se prefiere el maestro)", ENV)
    box(ax, 0.36, dy, 0.30, dh, "Trazas en train",
        "Qwen3-8B (maestro) y Qwen3-1.7B\nresuelven train en visible y en tools", MODEL)
    box(ax, 0.72, dy, 0.27, dh, "Pares DPO", "elegida: correcta (8B)\nrechazada: incorrecta (1.7B)", ENV)
    arrow(ax, (0.36, dy + dh / 2), (0.28, dy + dh / 2))
    arrow(ax, (0.66, dy + dh / 2), (0.72, dy + dh / 2))
    arrow(ax, (0.86, by), (0.64, dy + dh), "las verifica", label_xy=(0.80, 0.595))

    # 3. Entrenamiento -------------------------------------------------------------------
    lane(ax, 0.155, 0.225, "3. Entrenamiento (Peteroa H100, TRL + LoRA, easy + medium, ≤ 70 min)", title_x=0.30)
    ty, th = 0.20, 0.135
    box(ax, 0.01, ty, 0.27, th, "SFT", "sobre las trazas SFT\nvisible o tools", MODEL)
    box(ax, 0.36, ty, 0.30, th, "GRPO", "8 respuestas por prompt, 45 pasos\nrecompensa = verificador, sin KL", MODEL)
    box(ax, 0.72, ty, 0.27, th, "DPO", "1 época, β = 0,3\nsobre el SFT", MODEL)
    arrow(ax, (0.145, dy), (0.145, ty + th))
    arrow(ax, (0.855, dy), (0.855, ty + th))
    arrow(ax, (0.28, ty + th / 2), (0.36, ty + th / 2), "init", label_xy=(0.32, ty + th / 2 + 0.012))
    arrow(ax, (0.20, ty), (0.80, ty), "init", rad=0.08, label_xy=(0.5, 0.163))

    # 4. Evaluación ----------------------------------------------------------------------
    lane(ax, -0.005, 0.15, "4. Evaluación de los caminos (Peteroa, vLLM)")
    box(ax, 0.01, 0.0, 0.98, 0.11, "", "", CHECK)
    ax.text(0.5, 0.094, "Base  ·  SFT  ·  SFT → GRPO  ·  GRPO  ·  SFT → DPO  ·  SFT tools  ·  SFT tools → DPO",
            ha="center", va="top", fontsize=8.2, color=INK, weight="bold", zorder=3)
    ax.text(0.5, 0.062, "90 instancias de eval × 5 muestras, en tools (principal) y en visible  →  "
            "pass@1 insesgado y pass@5 por dificultad, pruebas pareadas contra el base",
            ha="center", va="top", fontsize=7.5, color=INK, zorder=3)
    ax.text(0.5, 0.031, "auditoría de aciertos (tipo SWE-Bench+) y búsqueda de reward hacking  ·  "
            "test se mide una sola vez, con todo congelado",
            ha="center", va="top", fontsize=7.5, color=MUTED, zorder=3)

    fig.tight_layout(pad=0.3)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"fig_p6_diagrama.{ext}", dpi=200, facecolor=SURFACE, bbox_inches="tight")
    plt.close(fig)
    print(f"Diagrama en {OUT / 'fig_p6_diagrama.png'}")


if __name__ == "__main__":
    main()
