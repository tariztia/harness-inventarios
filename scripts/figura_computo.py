"""pass@1 en test frente al cómputo de entrenamiento (PFLOPs), una figura por condición.

Uso:
    python scripts/figura_computo.py     # escribe docs/paper/figs/fig_computo.{pdf,png}

PFLOPs de entrenamiento de cada camino, sumando sus etapas (SFT + GRPO, SFT + DPO):
- SFT y DPO: `total_flos` de su `train_log.json` (convención de HF: 6·N·tokens procesados).
- GRPO: TRL deja `total_flos` en 0, así que se estima con la misma convención:
  6·N·tokens procesados (`num_tokens`) + 2·N·tokens generados (largo medio × 16 respuestas por paso).
N = 1,72·10⁹ (Qwen3-1.7B). No incluye la generación de las trazas del maestro.

pass@1 insesgado en test: results/peteroa_e3/test/README.md.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "paper" / "figs"
N = 1.72e9
RESPUESTAS_POR_PASO = 16

SURFACE, INK, MUTED, GRID, NEUTRAL = "#ffffff", "#1f1f1e", "#6b6a63", "#e4e3de", "#8a8a85"
GRUPOS = {"visible": ("#257de0", "Entrenado con trazas visible"),
          "tools": ("#008a17", "Entrenado con trazas tools"),
          "ambas": ("#6a4ce2", "Entrenado con las dos")}

E3 = "results/peteroa_e3/entrenamiento"
# etiqueta, grupo, logs de entrenamiento, pass@1 test tools, pass@1 test visible
CAMINOS = [
    ("SFT", "visible", ["results/sft_peteroa"], 49.6, 85.1),
    ("SFT → GRPO", "visible", ["results/sft_peteroa", "results/sft_grpo_peteroa"], 52.7, 86.4),
    ("GRPO", "visible", [f"{E3}/grpo_base"], 49.8, 70.0),
    ("GRPO con vLLM", "visible", [f"{E3}/grpo_base_vllm"], 45.3, 61.6),
    ("SFT → DPO", "visible", ["results/sft_peteroa", f"{E3}/dpo_visible"], 56.0, 88.2),
    ("SFT (todo)", "visible", [f"{E3}/sft_visible_todo"], 47.6, 90.0),
    ("SFT (todo) → GRPO", "visible", [f"{E3}/sft_visible_todo", f"{E3}/sft_todo_grpo"], 47.1, 91.8),
    ("SFT tools", "tools", ["results/sft_dpo_tools_peteroa/sft_tools"], 80.9, 85.6),
    ("SFT tools → DPO", "tools", ["results/sft_dpo_tools_peteroa/sft_tools",
                                  "results/sft_dpo_tools_peteroa/dpo_tools"], 82.2, 84.4),
    ("SFT mixto", "ambas", [f"{E3}/sft_mixto"], 86.4, 91.8),
]
BASE = {"tools": 44.9, "visible": 67.1}


def pflops(folder: str) -> float:
    h = json.loads((ROOT / folder / "train_log.json").read_text())
    if isinstance(h, dict):
        h = h.get("log_history", [])
    pasos = [x for x in h if "completions/mean_length" in x]
    if not pasos:  # SFT o DPO
        return h[-1]["total_flos"] / 1e15
    generados = sum(x["completions/mean_length"] * RESPUESTAS_POR_PASO for x in pasos)
    procesados = max(x["num_tokens"] for x in pasos)
    return (6 * N * procesados + 2 * N * generados) / 1e15


# Posición de cada etiqueta en puntos de desplazamiento (dx, dy) y alineación, por condición.
ETIQUETAS = {
    "tools": {"SFT": (-6, -2, "right"), "SFT → GRPO": (-6, -3, "right"), "GRPO": (6, 6, "left"),
              "GRPO con vLLM": (0, -11, "center"), "SFT → DPO": (-6, 3, "right"),
              "SFT (todo)": (-2, 9, "left"), "SFT (todo) → GRPO": (7, 0, "left"),
              "SFT tools": (-6, 6, "right"), "SFT tools → DPO": (6, -8, "left"), "SFT mixto": (0, 8, "center")},
    "visible": {"SFT": (-6, -4, "right"), "SFT → GRPO": (-6, 6, "right"), "GRPO": (6, 0, "left"),
                "GRPO con vLLM": (6, -6, "left"), "SFT → DPO": (2, 8, "right"),
                "SFT (todo)": (6, -6, "left"), "SFT (todo) → GRPO": (-6, 6, "right"),
                "SFT tools": (-4, -10, "center"), "SFT tools → DPO": (6, -8, "left"), "SFT mixto": (0, 8, "center")},
}


def main() -> int:
    puntos = [(et, g, sum(pflops(f) for f in logs), t, v) for et, g, logs, t, v in CAMINOS]
    for et, _, pf, t, v in puntos:
        print(f"{et:22s} {pf:6.1f} PFLOPs  tools {t:5.1f}  visible {v:5.1f}")

    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.9), sharey=True, facecolor=SURFACE)
    for ax, cond, titulo in zip(axes, ("tools", "visible"),
                                ("Con herramienta (tools)", "Con datos a la vista (visible)")):
        ax.set_facecolor(SURFACE)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color(MUTED)
        ax.tick_params(colors=MUTED, labelsize=8.5, length=3)
        ax.grid(color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.set_xscale("log")
        ax.axhline(BASE[cond], color=NEUTRAL, linestyle="--", linewidth=1)
        ax.text(390, BASE[cond] - 1,  f"Base ({BASE[cond]:.1f})".replace(".", ","), color=MUTED, fontsize=7.5, ha="right", va="top")
        for et, g, pf, t, v in puntos:
            y = t if cond == "tools" else v
            ax.scatter([pf], [y], s=40, color=GRUPOS[g][0], edgecolor=SURFACE, linewidth=1.2, zorder=3)
            dx, dy, ha = ETIQUETAS[cond][et]
            ax.annotate(et, (pf, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va="center",
                        fontsize=7, color=INK)
        ax.set_xlim(10, 400)
        ax.set_xticks([10, 30, 100, 300], ["10", "30", "100", "300"])
        ax.set_ylim(40, 97)
        ax.set_title(titulo, color=INK, fontsize=10.5, loc="left")
        ax.set_xlabel("PFLOPs de entrenamiento (escala log)", color=INK, fontsize=9)
    axes[0].set_ylabel("pass@1 insesgado en test (%)", color=INK, fontsize=9)
    handles = [Line2D([], [], color=c, marker="o", linestyle="", markersize=6, label=l) for c, l in GRUPOS.values()]
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, fontsize=8.5, labelcolor=INK,
               bbox_to_anchor=(0.5, -0.03))
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    OUT.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"fig_computo.{ext}", dpi=200, facecolor=SURFACE, bbox_inches="tight")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
