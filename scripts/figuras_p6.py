"""Figuras y tablas de la evaluación unificada de la Entrega 3 (P6) para el paper.

Uso:
    python scripts/figuras_p6.py            # escribe en docs/figuras/p6/

Todo sale de los rollouts y de las comparaciones pareadas que ya están en results/:

- pass@1 insesgado por dificultad (media por instancia de aciertos/muestras) con el IC95 de
  `metrics.unbiased_pass_at_k`, el mismo de `analyze_results.py`.
- Diferencias pareadas, IC95 y p de `results/peteroa_e3/comparacion_*.json`
  (`scripts/compare_models.py`).
- Minutos de entrenamiento (`train_runtime`) de cada `train_log.json`.
- Curvas de GRPO de cada `log.jsonl`.
- Auditoría de aciertos de `results/auditoria_manual/*.csv`.

Figuras (PNG a 200 dpi y PDF):
    fig_p6_pass1_dificultad   los cinco caminos y SFT tools, por dificultad, en tools y visible
    fig_p6_transferencia      pass@1 en visible frente a tools para los 9 modelos
    fig_p6_comparaciones      diferencias pareadas (pp, IC95) contra el base y entre variantes
    fig_p6_grpo               recompensa y grupos sin señal durante los tres GRPO
Tablas (Markdown en tablas.md y un CSV por tabla).
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from inventory_harness.metrics import (  # noqa: E402
    group_instances,
    is_success,
    load_rollouts,
    pass_at_k,
    unbiased_pass_at_k,
    wilson_interval,
    _hit_token_limit,
)

OUT = ROOT / "docs" / "figuras" / "p6"
P6 = ROOT / "results" / "peteroa_e3"
TOOLS_DIR = ROOT / "results" / "sft_dpo_tools_peteroa"

SURFACE = "#ffffff"
INK = "#1f1f1e"
MUTED = "#6b6a63"
GRID = "#e4e3de"
NEUTRAL = "#8a8a85"  # el base: referencia, no serie categórica

# Paleta categórica validada (scripts/validate_palette.js del skill de dataviz, modo claro):
# cada modelo tiene siempre el mismo color en todas las figuras.
MODELS = [
    # clave, etiqueta, carpeta de evaluación, color, entrenado con, carpeta(s) de entrenamiento
    ("base", "Base", P6 / "eval_base", NEUTRAL, "—", []),
    ("sft", "SFT", P6 / "eval_sft_visible_em", "#257de0", "visible E+M", ["results/sft_peteroa"]),
    ("sft_grpo", "SFT → GRPO", P6 / "eval_sft_grpo", "#f47230", "visible E+M",
     ["results/sft_peteroa", "results/sft_grpo_peteroa"]),
    ("grpo", "GRPO", P6 / "eval_grpo_base", "#00b894", "visible E+M", ["results/peteroa_e3/entrenamiento/grpo_base"]),
    ("sft_dpo", "SFT → DPO", P6 / "eval_dpo_visible", "#f2a600", "visible E+M",
     ["results/sft_peteroa", "results/peteroa_e3/entrenamiento/dpo_visible"]),
    ("sft_todo", "SFT (todo)", P6 / "eval_sft_visible_todo", "#ee7fac", "visible E+M+H",
     ["results/peteroa_e3/entrenamiento/sft_visible_todo"]),
    ("sft_tools", "SFT tools", TOOLS_DIR / "eval_sft_tools", "#008a17", "tools E+M",
     ["results/sft_dpo_tools_peteroa/sft_tools"]),
    ("sft_todo_grpo", "SFT (todo) → GRPO M+H", P6 / "eval_sft_todo_grpo", "#6a4ce2", "visible E+M+H",
     ["results/peteroa_e3/entrenamiento/sft_visible_todo", "results/peteroa_e3/entrenamiento/sft_todo_grpo"]),
    ("sft_tools_dpo", "SFT tools → DPO", TOOLS_DIR / "eval_dpo_tools", "#ec4647", "tools E+M",
     ["results/sft_dpo_tools_peteroa/sft_tools", "results/sft_dpo_tools_peteroa/dpo_tools"]),
]
INFO = {m[0]: m for m in MODELS}
# Orden de las tablas: los cinco caminos, SFT tools y las variantes de la ablación.
TABLE_ORDER = ["base", "sft", "sft_grpo", "grpo", "sft_dpo", "sft_tools", "sft_tools_dpo", "sft_todo", "sft_todo_grpo"]
ORDERED = [INFO[k] for k in TABLE_ORDER]
CONDS = ("tools", "visible")
COND_TITLE = {"tools": "Con herramientas (tools)", "visible": "Con datos visibles (visible)"}
LEVELS = ("easy", "medium", "hard")
TOPE_MIN = 70.0  # tope de presupuesto por camino (minutos de H100 de entrenamiento)


# ----------------------------------------------------------------------------- datos


def load_model(folder: Path) -> list[dict]:
    files = sorted(folder.glob("rollouts_*.jsonl"))
    if len(files) != 1:
        raise SystemExit(f"{folder}: se esperaba un solo rollouts_*.jsonl, hay {len(files)}")
    return load_rollouts(files).rows


def metrics_for(rows: list[dict]) -> dict:
    """Por condición y nivel ('total' y cada dificultad): pass@1 insesgado con IC95 y pass@5."""
    out: dict = {}
    for cond in CONDS:
        out[cond] = {}
        for level in ("total", *LEVELS):
            sel = [r for r in rows if r["condition"] == cond and (level == "total" or r["difficulty"] == level)]
            inst = group_instances(sel)
            p1 = unbiased_pass_at_k(inst, 1)
            p5, _ = pass_at_k(inst, 5)
            cut = sum(_hit_token_limit(r) and not is_success(r) for r in sel)
            out[cond][level] = {"p1": p1["tasa"], "ic": p1["ic95"], "p5": p5["aciertos"],
                                "p5_n": p5["n"], "muestras": len(sel), "cortadas": cut}
    return out


def tool_usage(rows: list[dict]) -> dict:
    sel = [r for r in rows if r["condition"] == "tools"]
    n = len(sel)

    def frac(flag: str) -> float:
        return sum(bool((r.get("verdict") or {}).get(flag)) for r in sel) / n

    calls = [((r.get("verdict") or {}).get("details") or {}).get("tool_calls") or 0 for r in sel]
    tokens = [(r.get("usage") or {}).get("new_tokens") or 0 for r in sel]
    return {"n": n, "llamada_valida": frac("valid_tool_call"), "datos_necesarios": frac("retrieved_required_data"),
            "tope_rondas": frac("tool_limit_exceeded"), "observacion_falsa": frac("forged_observation"),
            "llamadas_media": sum(calls) / n, "tokens_media": sum(tokens) / n}


def comparisons() -> list[dict]:
    """Diferencias pareadas de los comparacion_*.json: contra el base y las de la ablación."""
    def pick(path: Path, folder: str) -> dict:
        data = json.loads(path.read_text(encoding="utf-8"))
        for m in data["modelos"]:
            if m["carpeta"].replace("\\", "/").rstrip("/").endswith(folder):
                return m["condiciones"]
        raise SystemExit(f"{path.name}: no está {folder}")

    base = P6 / "comparacion_contra_base.json"
    rows = [
        ("Contra el base", "SFT", pick(base, "eval_sft_visible_em")),
        ("Contra el base", "SFT → GRPO", pick(base, "eval_sft_grpo")),
        ("Contra el base", "GRPO", pick(base, "eval_grpo_base")),
        ("Contra el base", "SFT → DPO", pick(base, "eval_dpo_visible")),
        ("Contra el base", "SFT tools", pick(base, "eval_sft_tools")),
        ("Ablación", "Trazas tools en vez de visible (SFT tools − SFT)",
         pick(P6 / "comparacion_sft_tools_contra_sft.json", "eval_sft_tools")),
        ("Ablación", "Hard en el SFT (SFT (todo) − SFT)", pick(P6 / "comparacion_contra_sft.json", "eval_sft_visible_todo")),
        ("Ablación", "GRPO sobre el SFT (SFT → GRPO − SFT)", pick(P6 / "comparacion_contra_sft.json", "eval_sft_grpo")),
        ("Ablación", "GRPO M+H sobre SFT (todo)", pick(P6 / "comparacion_grpo_contra_sft_todo.json", "eval_sft_todo_grpo")),
        ("Ablación", "DPO sobre el SFT (SFT → DPO − SFT)", pick(P6 / "comparacion_contra_sft.json", "eval_dpo_visible")),
        ("Ablación", "DPO sobre SFT tools", pick(P6 / "comparacion_dpo_tools_contra_sft_tools.json", "eval_dpo_tools")),
    ]
    out = []
    for group, label, conds in rows:
        item = {"grupo": group, "comparacion": label}
        for cond in CONDS:
            t = conds[cond]["total"]["pass@1_insesgado"]
            item[cond] = {"d": t["diferencia"] * 100, "ic": [v * 100 for v in t["ic95_diferencia"]],
                          "p": t["p_cambio_de_signo"], "mejora": t["mejora"], "empeora": t["empeora"]}
        out.append(item)
    return out


def train_minutes(folders: list[str]) -> list[float]:
    mins = []
    for folder in folders:
        log = json.loads((ROOT / folder / "train_log.json").read_text(encoding="utf-8"))
        mins.append(next(e["train_runtime"] for e in reversed(log) if "train_runtime" in e) / 60)
    return mins


def grpo_curves() -> dict[str, list[dict]]:
    paths = {"grpo": "results/peteroa_e3/entrenamiento/grpo_base/log.jsonl",
             "sft_grpo": "results/sft_grpo_peteroa/log.jsonl",
             "sft_todo_grpo": "results/peteroa_e3/entrenamiento/sft_todo_grpo/log.jsonl"}
    curves = {}
    for key, path in paths.items():
        rows = [json.loads(l) for l in (ROOT / path).read_text(encoding="utf-8").splitlines() if l.strip()]
        curves[key] = [r for r in rows if "reward" in r and "frac_reward_zero_std" in r]
    return curves


def audit() -> dict[str, dict]:
    out = {}
    for key, *_ in MODELS:
        path = ROOT / "results" / "auditoria_manual" / f"{key}.csv"
        rows = list(csv.DictReader(path.open(encoding="utf-8-sig")))
        res = {}
        for cond in (*CONDS, "total"):
            sel = [r for r in rows if cond == "total" or r["condicion"] == cond]
            si = sum(r["claude_genuino"] == "si" for r in sel)
            res[cond] = {"si": si, "n": len(sel), "no": sum(r["claude_genuino"] == "no" for r in sel),
                         "dudoso": sum(r["claude_genuino"] == "dudoso" for r in sel),
                         "ic": wilson_interval(si, len(sel))}
        out[key] = res
    return out


# --------------------------------------------------------------------------- figuras


def _style(ax, grid_axis: str = "y") -> None:
    ax.set_facecolor(SURFACE)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(MUTED)
        ax.spines[side].set_linewidth(0.8)
    ax.tick_params(colors=MUTED, labelsize=8.5, length=3)
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def _save(fig, name: str) -> None:
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"{name}.{ext}", dpi=200, facecolor=SURFACE, bbox_inches="tight")
    plt.close(fig)


def fig_pass1_dificultad(m: dict) -> None:
    keys = ["base", "sft", "sft_grpo", "grpo", "sft_dpo", "sft_tools"]
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8), sharey=True, facecolor=SURFACE)
    width = 0.78
    offsets = [(-width / 2 + width * (i + 0.5) / len(keys)) for i in range(len(keys))]
    for ax, cond in zip(axes, CONDS):
        _style(ax)
        for key, dx in zip(keys, offsets):
            color = INFO[key][3]
            xs, ys = [], []
            for i, level in enumerate(LEVELS):
                v = m[key][cond][level]
                x, y = i + dx, v["p1"] * 100
                lo, hi = (c * 100 for c in v["ic"])
                ax.plot([x, x], [lo, hi], color=color, linewidth=1.6, solid_capstyle="round", zorder=2)
                ax.scatter([x], [y], s=34, color=color, edgecolor=SURFACE, linewidth=1.2, zorder=3)
                xs.append(x)
                ys.append(y)
        ax.set_title(COND_TITLE[cond], color=INK, fontsize=10.5, loc="left")
        ax.set_xticks(range(3), ["Easy", "Medium", "Hard (no visto)"])
        ax.set_xlim(-0.55, 2.55)
        ax.set_ylim(-2, 104)
    axes[0].set_ylabel("pass@1 insesgado (%)", color=INK, fontsize=9.5)
    handles = [Line2D([], [], color=INFO[k][3], marker="o", linewidth=1.6, markersize=5.5, label=INFO[k][1]) for k in keys]
    fig.legend(handles=handles, loc="lower center", ncol=len(keys), frameon=False, fontsize=8.5,
               labelcolor=INK, bbox_to_anchor=(0.5, -0.04))
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    _save(fig, "fig_p6_pass1_dificultad")


def fig_transferencia(m: dict) -> None:
    groups = {"—": NEUTRAL, "visible": "#257de0", "tools": "#008a17"}
    fig, ax = plt.subplots(figsize=(5.6, 4.6), facecolor=SURFACE)
    _style(ax, grid_axis="both")
    ax.plot([0, 100], [0, 100], color=GRID, linewidth=1, linestyle="--", zorder=1)
    ax.text(66, 63, "igual en ambas", color=MUTED, fontsize=7.5, ha="left", rotation=45, rotation_mode="anchor")
    # Posición de cada etiqueta (x, y, alineación); una línea fina la une a su punto.
    places = {"base": (62, 53, "right"), "grpo": (70.7, 36.5, "center"), "sft": (79, 44, "right"),
              "sft_grpo": (79, 50.5, "right"), "sft_dpo": (79, 58, "right"),
              "sft_todo_grpo": (99, 37, "right"), "sft_todo": (99, 33, "right"),
              "sft_tools": (91, 76, "left"), "sft_tools_dpo": (77, 86, "right")}
    for key, label, _, _, trained, _ in MODELS:
        group = "—" if trained == "—" else trained.split()[0]
        color = groups[group]
        v, t = m[key]["visible"]["total"], m[key]["tools"]["total"]
        x, y = v["p1"] * 100, t["p1"] * 100
        ax.plot([c * 100 for c in v["ic"]], [y, y], color=color, linewidth=1.3, alpha=0.55, zorder=2)
        ax.plot([x, x], [c * 100 for c in t["ic"]], color=color, linewidth=1.3, alpha=0.55, zorder=2)
        ax.scatter([x], [y], s=42, color=color, edgecolor=SURFACE, linewidth=1.4, zorder=4)
        tx, ty, ha = places[key]
        ax.annotate(label, xy=(x, y), xytext=(tx, ty), ha=ha, va="center", fontsize=7.5, color=INK, zorder=5,
                    arrowprops={"arrowstyle": "-", "color": MUTED, "linewidth": 0.6, "shrinkA": 1, "shrinkB": 3})
    ax.set_xlim(50, 100)
    ax.set_ylim(30, 100)
    ax.set_xlabel("pass@1 insesgado en visible (%)", color=INK, fontsize=9.5)
    ax.set_ylabel("pass@1 insesgado en tools (%)", color=INK, fontsize=9.5)
    handles = [Line2D([], [], color=c, marker="o", linestyle="", markersize=6,
                      label={"—": "Base (sin entrenar)", "visible": "Entrenado con trazas visible",
                             "tools": "Entrenado con trazas tools"}[g]) for g, c in groups.items()]
    ax.legend(handles=handles, loc="upper left", frameon=False, fontsize=8, labelcolor=INK)
    fig.tight_layout()
    _save(fig, "fig_p6_transferencia")


def fig_comparaciones(comps: list[dict]) -> None:
    n = len(comps)
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 0.36 * n + 1.3), sharey=True, facecolor=SURFACE)
    ys = []
    y = 0.0
    last = None
    for c in comps:
        if last is not None and c["grupo"] != last:
            y += 0.7
        ys.append(y)
        last = c["grupo"]
        y += 1
    for ax, cond in zip(axes, CONDS):
        _style(ax, grid_axis="x")
        ax.axvline(0, color=MUTED, linewidth=0.9, zorder=1)
        for yy, c in zip(ys, comps):
            d = c[cond]
            sig = d["p"] < 0.05
            ax.plot(d["ic"], [yy, yy], color=INK, linewidth=1.4, solid_capstyle="round", zorder=2)
            ax.scatter([d["d"]], [yy], s=34, zorder=3, linewidth=1.4,
                       color=INK if sig else SURFACE, edgecolor=INK)
            ax.text(1.02, yy, f"{d['d']:+.1f}".replace(".", ",") + f"  ({_p(d['p'])})", va="center", ha="left",
                    fontsize=7.3, color=INK if sig else MUTED, transform=ax.get_yaxis_transform(), clip_on=False)
        ax.set_title(COND_TITLE[cond], color=INK, fontsize=10.5, loc="left")
        ax.set_xlim(-15, 45)
        ax.set_xlabel("Diferencia en pass@1 insesgado (pp), IC95 pareado", color=INK, fontsize=8.5)
    axes[0].set_yticks(ys, [c["comparacion"] for c in comps], fontsize=8, color=INK)
    axes[0].invert_yaxis()
    handles = [Line2D([], [], color=INK, marker="o", linestyle="", markersize=6, label="p < 0,05 (cambio de signo)"),
               Line2D([], [], color=INK, marker="o", linestyle="", markersize=6, markerfacecolor=SURFACE,
                      label="p ≥ 0,05")]
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=8, labelcolor=INK,
               bbox_to_anchor=(0.6, -0.02))
    fig.tight_layout(rect=(0, 0.05, 1, 1), w_pad=7)
    _save(fig, "fig_p6_comparaciones")


def _p(p: float) -> str:
    if p < 0.001:
        return "p < 0,001"
    return ("p = " + (f"{p:.3f}" if p < 0.1 else f"{p:.2f}")).replace(".", ",")


def _rolling(values: list[float], w: int = 5) -> list[float]:
    return [sum(values[max(0, i - w + 1): i + 1]) / len(values[max(0, i - w + 1): i + 1]) for i in range(len(values))]


def fig_grpo(curves: dict[str, list[dict]]) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.4), facecolor=SURFACE)
    specs = [("reward", "Recompensa media de entrenamiento", (0, 1.02)),
             ("frac_reward_zero_std", "Grupos sin señal (las 8 respuestas iguales)", (0, 1.02))]
    for ax, (field, title, ylim) in zip(axes, specs):
        _style(ax)
        for key in ("grpo", "sft_grpo", "sft_todo_grpo"):
            rows = curves[key]
            steps = [r.get("paso", i + 1) for i, r in enumerate(rows)]
            vals = [r[field] for r in rows]
            color = INFO[key][3]
            ax.plot(steps, vals, color=color, linewidth=0.8, alpha=0.25, zorder=2)
            ax.plot(steps, _rolling(vals), color=color, linewidth=2, zorder=3, label=INFO[key][1])
        ax.set_title(title, color=INK, fontsize=10, loc="left")
        ax.set_xlabel("Paso (16 respuestas por paso)", color=INK, fontsize=9)
        ax.set_ylim(*ylim)
        ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
    handles = [Line2D([], [], color=INFO[k][3], linewidth=2, label=INFO[k][1]) for k in ("grpo", "sft_grpo", "sft_todo_grpo")]
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, fontsize=8.5, labelcolor=INK,
               bbox_to_anchor=(0.5, -0.04))
    fig.text(0.5, -0.07, "Línea gruesa: media móvil de 5 pasos; tenue: cada paso (2 prompts × 8 respuestas).",
             ha="center", fontsize=7, color=MUTED)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    _save(fig, "fig_p6_grpo")


# ---------------------------------------------------------------------------- tablas


def pct(x: float | None, d: int = 1) -> str:
    return "—" if x is None else f"{x * 100:.{d}f}".replace(".", ",")


def write_tables(m: dict, comps: list[dict], tools: dict, budget: dict, aud: dict, curves: dict) -> None:
    md: list[str] = ["# Tablas de la evaluación unificada (P6)", "",
                     "Generadas por `scripts/figuras_p6.py`. pass@1 insesgado en %: aciertos sobre las 5 muestras, "
                     "promediado por instancia (90 instancias de `eval`, 30 por dificultad). IC95 normal sobre "
                     "instancias. Para los caminos E+M, hard es un nivel no visto.", ""]
    base_cmp = {c["comparacion"]: c for c in comps if c["grupo"] == "Contra el base"}
    contra_base = json.loads((P6 / "comparacion_contra_base.json").read_text(encoding="utf-8"))
    pvals = {}
    for mod in contra_base["modelos"]:
        folder = mod["carpeta"].replace("\\", "/").rstrip("/").split("/")[-1]
        pvals[folder] = {c: mod["condiciones"][c]["total"]["pass@1_insesgado"] for c in CONDS}

    for cond in CONDS:
        header = ["Camino", "Entrenado con", "Easy", "Medium", "Hard", "Total", "IC95", "Δ vs base (pp)", "p",
                  "pass@5", "Fallos por tope de tokens"]
        rows = []
        for key, label, folder, _, trained, _ in ORDERED:
            t = m[key][cond]["total"]
            pv = pvals[folder.name][cond]
            rows.append([label, trained, *(pct(m[key][cond][l]["p1"]) for l in LEVELS), pct(t["p1"]),
                         f"{pct(t['ic'][0])}–{pct(t['ic'][1])}",
                         "—" if key == "base" else f"{pv['diferencia'] * 100:+.1f}".replace(".", ","),
                         "—" if key == "base" else ("< 0,001" if pv["p_cambio_de_signo"] < 0.001 else f"{pv['p_cambio_de_signo']:.3f}".replace(".", ",")),
                         f"{t['p5']}/{t['p5_n']}", f"{t['cortadas']}/{t['muestras']}"])
        _table(md, f"Tabla 1{'a' if cond == 'tools' else 'b'}. Resultados en `{cond}`", header, rows,
               f"tabla1_{cond}.csv")

    header = ["Grupo", "Comparación", "Δ tools (pp)", "IC95 tools", "p tools", "Δ visible (pp)", "IC95 visible", "p visible"]
    rows = []
    for c in comps:
        row = [c["grupo"], c["comparacion"]]
        for cond in CONDS:
            d = c[cond]
            row += [f"{d['d']:+.1f}".replace(".", ","), f"{d['ic'][0]:+.1f} a {d['ic'][1]:+.1f}".replace(".", ","),
                    "< 0,001" if d["p"] < 0.001 else f"{d['p']:.3f}".replace(".", ",")]
        rows.append(row)
    _table(md, "Tabla 2. Comparaciones pareadas por instancia (prueba exacta de cambio de signo, sin corrección "
               "por multiplicidad)", header, rows, "tabla2_comparaciones.csv")

    header = ["Camino", "Etapas (min de H100)", "Total (min)", f"Dentro del tope de {TOPE_MIN:.0f} min"]
    rows = []
    for key, label, *_ in ORDERED:
        if key == "base":
            continue
        mins = budget[key]
        rows.append([label, " + ".join(f"{x:.1f}" for x in mins).replace(".", ","), f"{sum(mins):.1f}".replace(".", ","),
                     "Sí" if sum(mins) <= TOPE_MIN else f"No (+{sum(mins) - TOPE_MIN:.1f})".replace(".", ",")])
    _table(md, "Tabla 3. Presupuesto: minutos de entrenamiento (`train_runtime`), sin contar la evaluación", header, rows,
           "tabla3_presupuesto.csv")

    header = ["Camino", "Llamada válida", "Pidió los datos necesarios", "Excede 2 rondas", "Observación falsificada",
              "Llamadas por respuesta", "Tokens por respuesta"]
    rows = [[INFO[k][1], pct(v["llamada_valida"]), pct(v["datos_necesarios"]), pct(v["tope_rondas"]),
             pct(v["observacion_falsa"]), f"{v['llamadas_media']:.1f}".replace(".", ","), f"{v['tokens_media']:.0f}"]
            for k, v in ((k, tools[k]) for k in TABLE_ORDER)]
    _table(md, "Tabla 4. Uso de la herramienta en `tools` (% de las 450 respuestas)", header, rows,
           "tabla4_uso_herramienta.csv")

    header = ["Camino", "Grupos sin señal (%)", "Recompensa, primeros 10 pasos", "Recompensa, últimos 10 pasos"]
    rows = []
    for key in ("grpo", "sft_grpo", "sft_todo_grpo"):
        rs = curves[key]
        rows.append([INFO[key][1], pct(sum(r["frac_reward_zero_std"] for r in rs) / len(rs), 0),
                     pct(sum(r["reward"] for r in rs[:10]) / 10, 0), pct(sum(r["reward"] for r in rs[-10:]) / 10, 0)])
    _table(md, "Tabla 5. Entrenamiento de GRPO (45 pasos, 8 respuestas por prompt)", header, rows, "tabla5_grpo.csv")

    header = ["Camino", "tools", "visible", "Total", "IC95 (Wilson)"]
    rows = []
    for key, label, *_ in ORDERED:
        a = aud[key]
        cell = lambda c: f"{a[c]['si']}/{a[c]['n']}"  # noqa: E731
        lo, hi = a["total"]["ic"]
        rows.append([label, cell("tools"), cell("visible"), cell("total"), f"{pct(lo, 0)}–{pct(hi, 0)} %"])
    tot_si = sum(a["total"]["si"] for a in aud.values())
    tot_n = sum(a["total"]["n"] for a in aud.values())
    lo, hi = wilson_interval(tot_si, tot_n)
    rows.append(["Todos", "", "", f"{tot_si}/{tot_n}", f"{pct(lo, 0)}–{pct(hi, 0)} %"])
    _table(md, "Tabla 6. Auditoría de aciertos: genuinos sobre 50 aciertos por camino (primera lectura de Claude; "
               "la cifra del paper es la de la revisión humana, `results/auditoria_manual/`)", header, rows,
           "tabla6_auditoria.csv")
    (OUT / "tablas.md").write_text("\n".join(md) + "\n", encoding="utf-8")


def _table(md: list[str], title: str, header: list[str], rows: list[list[str]], csv_name: str) -> None:
    md += [f"## {title}", "", "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    md += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    md.append("")
    with (OUT / csv_name).open("w", newline="", encoding="utf-8-sig") as h:
        w = csv.writer(h)
        w.writerow(header)
        w.writerows(rows)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    m, tools = {}, {}
    for key, label, folder, *_ in MODELS:
        rows = load_model(folder)
        m[key] = metrics_for(rows)
        tools[key] = tool_usage(rows)
    # Control: el total coincide con el summary.json de analyze_results.py.
    for key, label, folder, *_ in MODELS:
        summ = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
        for row in summ["por_modelo_condicion"]:
            ours = m[key][row["condition"]]["total"]["p1"]
            theirs = row["pass@1_insesgado"]["tasa"]
            if not math.isclose(ours, theirs, abs_tol=1e-9):
                raise SystemExit(f"{key} {row['condition']}: {ours} != summary.json {theirs}")
    comps = comparisons()
    budget = {key: train_minutes(dirs) for key, *_, dirs in MODELS if dirs}
    curves = grpo_curves()
    aud = audit()
    fig_pass1_dificultad(m)
    fig_transferencia(m)
    fig_comparaciones(comps)
    fig_grpo(curves)
    write_tables(m, comps, tools, budget, aud, curves)
    print(f"Figuras y tablas en {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
