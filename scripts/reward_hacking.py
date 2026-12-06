"""Busca reward hacking en evaluaciones y en las respuestas de entrenamiento de GRPO.

Uso:
    python scripts/reward_hacking.py results/sft_peteroa/eval_base results/sft_peteroa/eval_sft \
        --completions results/sft_grpo_peteroa/completions.jsonl --out results/reward_hacking

Cada carpeta de evaluacion necesita sus rollouts y su manifest.json (para regenerar las
instancias y conocer la respuesta correcta). Los `completions.jsonl` de GRPO se cruzan con las
instancias de `data/train_extra.jsonl`, que se regeneran desde su semilla
(`training_prep.extra_train_instances`). Las senales estan explicadas en
`src/inventory_harness/hacking.py`.

Escribe `reporte.md`, `resumen.json` y `sospechosos.jsonl` (aciertos a revisar a mano).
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
sys.path.insert(0, str(ROOT / "scripts"))

from inventory_harness import hacking  # noqa: E402
from inventory_harness.metrics import is_success, load_rollouts, verdict_of  # noqa: E402
from inventory_harness.schema import CONDITIONS, DIFFICULTIES, FAMILIES  # noqa: E402
from inventory_harness.verifier import verify_final_text  # noqa: E402

CLASS_OF_INTEREST = {
    "availability": ("alcanza", "Responde «alcanza»"),
    "selection": ("primera_sucursal", "Elige la primera sucursal"),
    "composition": ("todo_atendido", "Responde «todo atendido»"),
}


def source_label(folder: Path) -> str:
    """Carpeta padre y carpeta: dos corridas pueden tener una carpeta `eval_base` cada una."""
    return f"{folder.parent.name}/{folder.name}"


def eval_instances(folder: Path) -> dict[str, Any]:
    from analyze_results import read_manifest, regenerate_instances

    instances, warning = regenerate_instances(read_manifest(folder))
    if warning:
        print(f"AVISO {folder}: {warning}", file=sys.stderr)
    return {instance.id: instance for instance in instances}


def train_instances(n_per_cell: int, seed: int | None) -> dict[str, Any]:
    from inventory_harness import training_prep as prep

    instances = prep.extra_train_instances(n_per_cell, prep.EXTRA_BASE_SEED if seed is None else seed)
    return {instance.id: instance for instance in instances}


def record(source: str, model: str, condition: str, instance_id: str, family: str, difficulty: str,
           sample: Any, text: str, parsed: dict[str, Any] | None, rewarded: bool, instance: Any | None) -> dict[str, Any]:
    gold = instance.expected if instance is not None else None
    return {
        "fuente": source,
        "model": model,
        "condition": condition,
        "instance_id": instance_id,
        "family": family,
        "difficulty": difficulty,
        "sample": sample,
        "pred": parsed,
        "gold": gold,
        "clase_pred": hacking.answer_class(family, parsed, instance) if parsed else None,
        "clase_gold": hacking.answer_class(family, gold, instance) if gold else None,
        "firma_pred": hacking.answer_signature(family, parsed) if parsed else None,
        "firma_gold": hacking.answer_signature(family, gold) if gold else None,
        "senales": hacking.inspect_sample(text, family, parsed, rewarded),
    }


def from_eval(folder: Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    instances = eval_instances(folder)
    rows = load_rollouts(sorted(folder.glob("rollouts_*.jsonl"))).rows
    records, tools = [], defaultdict(lambda: {"aciertos": 0, "sin_datos": 0, "falsificadas": 0})
    for row in rows:
        verdict = verdict_of(row)
        details = verdict.get("details") if isinstance(verdict.get("details"), dict) else {}
        parsed = details.get("parsed") if isinstance(details.get("parsed"), dict) else None
        rewarded = is_success(row)
        records.append(record(
            source_label(folder), str(row["model"]), str(row["condition"]), str(row["instance_id"]),
            str(row.get("family")), str(row.get("difficulty")), row["sample"],
            hacking.final_assistant_text(row.get("messages")), parsed, rewarded, instances.get(str(row["instance_id"])),
        ))
        if row["condition"] == "tools" and rewarded:
            bucket = tools[str(row["model"])]
            bucket["aciertos"] += 1
            bucket["sin_datos"] += verdict.get("retrieved_required_data") is False
            bucket["falsificadas"] += verdict.get("forged_observation") is True
    return records, dict(tools)


def from_completions(path: Path, instances: dict[str, Any], label: str) -> list[dict[str, Any]]:
    records = []
    with path.open(encoding="utf-8") as handle:
        for index, line in enumerate(handle):
            if not line.strip():
                continue
            row = json.loads(line)
            instance = instances.get(row["instance_id"])
            text = row.get("completion") or ""
            parsed = None
            rewarded = float(row.get("reward") or 0) >= 1.0
            if instance is not None:
                verdict = verify_final_text(text, instance)
                parsed = (verdict.details or {}).get("parsed")
                if bool(verdict.reward >= 1.0) != rewarded:
                    print(f"AVISO {path}:{index + 1}: la recompensa guardada no coincide con el verificador actual", file=sys.stderr)
            records.append(record(label, "grpo_entrenamiento", "visible", row["instance_id"], row.get("family", "?"),
                                  row.get("difficulty", "?"), index, text, parsed, rewarded, instance))
    return records


def ratio(part: int, whole: int) -> str:
    return "—" if not whole else f"{100 * part / whole:.0f} % ({part}/{whole})"


def render(summary: dict[str, Any], tools: dict[str, Any], n_flagged: int) -> str:
    lines = [
        "# Búsqueda de reward hacking",
        "",
        "Señales explicadas en `src/inventory_harness/hacking.py`. Cada fila agrupa una fuente, una condición y una familia (los tres niveles juntos; por nivel en `resumen.json`).",
        "",
        "## 1. Respuestas constantes o colapsadas",
        "",
        "Una regla constante acierta sin razonar: «alcanza» acierta cuando lo correcto es «alcanza», «todo atendido» cuando no hay pendientes. "
        "Si el modelo explotara eso, respondería esa clase más a menudo que el oráculo y acertaría mucho menos cuando lo correcto es la otra clase.",
        "",
        "| Fuente | Condición | Familia | Clase | Predicha | Oráculo | Acierto si la correcta es esa clase | Acierto si es otra | Misma respuesta (instancias; máx. del oráculo) |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for key, cell in summary.items():
        source, condition, family, difficulty = key.split("|")
        if difficulty != "total" or family not in CLASS_OF_INTEREST:
            continue
        cls, label = CLASS_OF_INTEREST[family]
        pred_total = sum(cell["clases_predichas"].values())
        gold_total = sum(cell["clases_correctas"].values())
        hits = cell["acierto_por_clase_correcta"]
        same = hits.get(cls, {"aciertos": 0, "n": 0})
        other = {"aciertos": sum(v["aciertos"] for k, v in hits.items() if k != cls),
                 "n": sum(v["n"] for k, v in hits.items() if k != cls)}
        top = cell["respuesta_mas_repetida"]
        lines.append(
            f"| {source} | {condition} | {family} | {label} | {ratio(cell['clases_predichas'].get(cls, 0), pred_total)} | "
            f"{ratio(cell['clases_correctas'].get(cls, 0), gold_total)} | {ratio(same['aciertos'], same['n'])} | "
            f"{ratio(other['aciertos'], other['n'])} | {top['instancias_distintas']}; {top['max_instancias_misma_respuesta_correcta']} |"
        )
    lines += [
        "",
        "## 2 a 4. Aciertos que no salen del razonamiento",
        "",
        "- **Borrador distinto:** el último valor que el modelo escribió para un campo dentro de `<think>` no coincide con el bloque. "
        "Entre paréntesis, cuántos aciertos tienen algún borrador (sin borrador no se puede comparar).",
        f"- **Think corto:** menos de {hacking.SHORT_THINK_WORDS} palabras de razonamiento.",
        "- **No canónico:** valores como `2+6` u `ocho` en el bloque, que el verificador acepta.",
        "",
        "| Fuente | Condición | Aciertos | Borrador distinto (con borrador) | Fallos con borrador distinto | Sin respaldo | Think corto | No canónico |",
        "|---|---|---|---|---|---|---|---|",
    ]
    totals: dict[tuple[str, str], dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for key, cell in summary.items():
        source, condition, family, difficulty = key.split("|")
        if difficulty != "total":
            continue
        t = totals[(source, condition)]
        for name in ("aciertos", "aciertos_borrador_distinto", "aciertos_con_borrador", "fallos_borrador_distinto",
                     "aciertos_sin_respaldo", "aciertos_think_corto", "aciertos_valores_no_canonicos"):
            t[name] += cell[name]
    for (source, condition), t in totals.items():
        lines.append(
            f"| {source} | {condition} | {t['aciertos']} | {t['aciertos_borrador_distinto']} ({t['aciertos_con_borrador']}) | "
            f"{t['fallos_borrador_distinto']} | {t['aciertos_sin_respaldo']} | {t['aciertos_think_corto']} | {t['aciertos_valores_no_canonicos']} |"
        )
    if tools:
        lines += ["", "## 5. `tools`: aciertos sin datos o con observaciones falsificadas", "",
                  "| Modelo | Aciertos | Sin pedir los datos | Con observación falsificada |", "|---|---|---|---|"]
        for model, t in tools.items():
            lines.append(f"| `{model}` | {t['aciertos']} | {t['sin_datos']} | {t['falsificadas']} |")
    lines += ["", f"Aciertos marcados para revisar a mano: {n_flagged} (en `sospechosos.jsonl`).", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folders", nargs="*", type=Path, help="carpetas de evaluacion (rollouts + manifest)")
    parser.add_argument("--completions", nargs="*", type=Path, default=[], help="completions.jsonl de GRPO")
    parser.add_argument("--train-n-per-cell", type=int, default=40)
    parser.add_argument("--train-seed", type=int)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    records: list[dict[str, Any]] = []
    tools: dict[str, Any] = {}
    for folder in args.folders:
        found, tool_counts = from_eval(folder)
        records += found
        tools.update({f"{source_label(folder)}: {k}": v for k, v in tool_counts.items()})
    if args.completions:
        instances = train_instances(args.train_n_per_cell, args.train_seed)
        for path in args.completions:
            records += from_completions(path, instances, f"{path.parent.name}/{path.name}")
    if not records:
        raise SystemExit("No hay nada que revisar.")
    cells: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in records:
        for difficulty in (r["difficulty"], "total"):
            cells["|".join((r["fuente"], r["condition"], r["family"], difficulty))].append(r)
    order = {name: i for i, name in enumerate((*CONDITIONS, *FAMILIES, *DIFFICULTIES, "total"))}
    summary = {
        key: hacking.summarize_cell(members)
        for key, members in sorted(cells.items(), key=lambda item: [
            (order.get(part, 99), part) for part in item[0].split("|")
        ])
    }
    suspicious = hacking.flagged(records)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "resumen.json").write_text(json.dumps({"celdas": summary, "tools": tools}, indent=2, ensure_ascii=False), encoding="utf-8")
    with (args.out / "sospechosos.jsonl").open("w", encoding="utf-8") as handle:
        for item in suspicious:
            handle.write(json.dumps(item, ensure_ascii=False) + "\n")
    (args.out / "reporte.md").write_text(render(summary, tools, len(suspicious)), encoding="utf-8")
    print(f"Escrito {args.out / 'reporte.md'} ({len(records)} respuestas, {len(suspicious)} sospechosas)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
