"""Compara modelos contra una referencia en las mismas instancias, con pruebas pareadas.

Uso:
    python scripts/compare_models.py results/eval_peteroa/eval_base results/eval_peteroa/eval_sft_visible_em \
        results/eval_peteroa/eval_grpo_base --out results/eval_peteroa/comparacion.md

La primera carpeta es la referencia. Cada carpeta debe tener los rollouts de un solo modelo
(si trae varios, elegir uno con --model-filter). Por condicion y por nivel informa:

- pass@1 con todas las muestras (estimador insesgado), la diferencia con la referencia, su IC95
  pareado y el p exacto de la prueba de cambio de signo por instancia. Es la cifra principal.
- pass@1 con la muestra 0 y pass@k: instancias que gana y pierde, con McNemar exacto.
- Fallos cortados por el tope de tokens, aparte de los demas fallos.

Son muchas comparaciones sin correccion por multiplicidad: un p cercano a 0,05 en una celda
no basta por si solo.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from inventory_harness.metrics import (  # noqa: E402
    _hit_token_limit,
    is_success,
    load_rollouts,
    paired_comparison,
)
from inventory_harness.schema import CONDITIONS, DIFFICULTIES  # noqa: E402

LEVELS = ("total", *DIFFICULTIES)


def load_folder(folder: Path, model_filter: str | None = None) -> tuple[str, list[dict[str, Any]]]:
    """(modelo, filas) de una carpeta de evaluacion."""
    paths = sorted(folder.glob("rollouts_*.jsonl"))
    if not paths:
        raise SystemExit(f"{folder}: no hay rollouts_*.jsonl")
    rows = load_rollouts(paths).rows
    if model_filter:
        rows = [row for row in rows if model_filter in str(row["model"])]
    models = sorted({str(row["model"]) for row in rows})
    if len(models) != 1:
        raise SystemExit(f"{folder}: se esperaba un modelo y hay {len(models)} ({models}); usa --model-filter")
    return models[0], rows


def by_instance(rows: list[dict[str, Any]], condition: str, level: str) -> dict[str, dict[int, bool]]:
    out: dict[str, dict[int, bool]] = defaultdict(dict)
    for row in rows:
        if row["condition"] != condition or (level != "total" and row.get("difficulty") != level):
            continue
        out[str(row["instance_id"])].setdefault(row["sample"], is_success(row))
    return dict(out)


def truncation(rows: list[dict[str, Any]], condition: str, level: str) -> tuple[int, int]:
    """(muestras cortadas por el tope de tokens entre los fallos, muestras)."""
    chosen = [
        row for row in rows
        if row["condition"] == condition and (level == "total" or row.get("difficulty") == level)
    ]
    return sum(_hit_token_limit(row) and not is_success(row) for row in chosen), len(chosen)


def pct(value: float | None) -> str:
    return "n/d" if value is None else f"{100 * value:.1f}"


def p_cell(p: float) -> str:
    return f"{p:.3f}" if p >= 0.001 else "<0,001"


def compare(folders: list[Path], k: int, model_filter: str | None) -> dict[str, Any]:
    loaded = [(folder, *load_folder(folder, model_filter)) for folder in folders]
    reference_folder, reference_model, reference_rows = loaded[0]
    result: dict[str, Any] = {"referencia": {"carpeta": str(reference_folder), "modelo": reference_model}, "modelos": []}
    conditions = [c for c in CONDITIONS if any(r["condition"] == c for r in reference_rows)]
    for folder, model, rows in loaded:
        entry: dict[str, Any] = {"carpeta": str(folder), "modelo": model, "condiciones": {}}
        for condition in conditions:
            per_level = {}
            for level in LEVELS:
                ref = by_instance(reference_rows, condition, level)
                other = by_instance(rows, condition, level)
                if not ref or not other:
                    continue
                comparison = paired_comparison(ref, other, k)
                cut, samples = truncation(rows, condition, level)
                comparison["cortados_por_tokens"] = {"si": cut, "muestras": samples}
                per_level[level] = comparison
            entry["condiciones"][condition] = per_level
        result["modelos"].append(entry)
    return result


def render(result: dict[str, Any], k: int, labels: list[str]) -> str:
    lines = [
        "# Comparación pareada contra la referencia",
        "",
        f"Referencia: `{result['referencia']['modelo']}` ({result['referencia']['carpeta']}).",
        "",
        "- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador "
        "insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo "
        "por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.",
        f"- **pass@1 (muestra 0)** y **pass@{k}**: instancias ganadas y perdidas frente a la referencia, "
        "con McNemar exacto.",
        "- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.",
        "- Sin corrección por multiplicidad.",
        "",
    ]
    for condition in CONDITIONS:
        rows = []
        for label, entry in zip(labels, result["modelos"]):
            for level in LEVELS:
                c = entry["condiciones"].get(condition, {}).get(level)
                if not c:
                    continue
                u = c["pass@1_insesgado"]
                low, high = u["ic95_diferencia"]
                interval = "" if low is None else f" [{100 * low:+.1f}, {100 * high:+.1f}]"
                m0, mk = c["pass@1_muestra0"], c[f"pass@{k}"]
                cut = c["cortados_por_tokens"]
                rows.append([
                    label if level == "total" else "",
                    level,
                    c["instancias"],
                    pct(u["otro"]),
                    f"{100 * u['diferencia']:+.1f}{interval}",
                    f"+{u['mejora']} / −{u['empeora']}",
                    p_cell(u["p_cambio_de_signo"]),
                    f"{m0['otro']}/{m0['n']} (+{m0['gana']} −{m0['pierde']}, p {p_cell(m0['p_mcnemar'])})",
                    f"{mk['otro']}/{mk['n']} (+{mk['gana']} −{mk['pierde']}, p {p_cell(mk['p_mcnemar'])})",
                    f"{cut['si']}/{cut['muestras']}",
                ])
        if not rows:
            continue
        headers = ["Modelo", "Nivel", "Inst.", "pass@1 (todas) %", "Δ pp [IC95]", "+/−", "p",
                   "pass@1 (muestra 0)", f"pass@{k}", "Cortados"]
        lines += [f"## Condición `{condition}`", ""]
        lines += ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
        lines += ["| " + " | ".join(str(x) for x in row) + " |" for row in rows]
        lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folders", nargs="+", type=Path, help="la primera es la referencia")
    parser.add_argument("--labels", nargs="+", help="nombres cortos, uno por carpeta (por omision, el nombre de la carpeta)")
    parser.add_argument("--k", type=int, default=5)
    parser.add_argument("--model-filter", help="subcadena del nombre del modelo, si una carpeta trae varios")
    parser.add_argument("--out", type=Path, help="report .md; tambien escribe el .json al lado")
    args = parser.parse_args(argv)
    labels = args.labels or [folder.name for folder in args.folders]
    if len(labels) != len(args.folders):
        raise SystemExit("--labels debe tener un nombre por carpeta")
    result = compare(args.folders, args.k, args.model_filter)
    text = render(result, args.k, labels)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
        args.out.with_suffix(".json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Escrito {args.out}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
