"""Resume la auditoria manual de aciertos (hojas de results/auditoria_manual/).

Uso:
    python scripts/resumen_auditoria.py

Para cada hoja usa la columna `genuino` del equipo donde esta llena y, donde no, la primera
lectura de Claude (`claude_genuino`). Las respuestas «dudoso» no cuentan como genuinas. Informe:

- filas marcadas para revisar (`revisar` = si) y cuantas ya tienen `genuino`;
- acuerdo entre el equipo y Claude en las filas revisadas;
- aciertos genuinos por hoja y en total, con IC95 de Wilson. Es la cifra del paper.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

CARPETA = Path(__file__).resolve().parent.parent / "results" / "auditoria_manual"
ORDEN = ["base", "sft", "sft_grpo", "grpo", "sft_dpo", "sft_todo", "sft_todo_grpo", "sft_tools", "sft_tools_dpo"]


def normalizar(valor: str) -> str:
    v = valor.strip().lower().replace("í", "i")
    return {"s": "si", "yes": "si", "n": "no", "duda": "dudoso"}.get(v, v)


def wilson(k: int, n: int) -> tuple[float, float]:
    if n == 0:
        return 0.0, 0.0
    z = 1.96
    p = k / n
    centro = (p + z * z / (2 * n)) / (1 + z * z / n)
    margen = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return 100 * (centro - margen), 100 * (centro + margen)


def main() -> None:
    hojas = sorted(CARPETA.glob("*.csv"), key=lambda p: ORDEN.index(p.stem) if p.stem in ORDEN else 99)
    print("| Hoja | Revisadas | Acuerdo con Claude | Genuinos | IC95 |")
    print("|---|---:|---:|---:|---|")
    tot_k = tot_n = tot_rev = tot_marcadas = tot_acuerdo = tot_comparables = 0
    faltan: list[str] = []
    for hoja in hojas:
        with hoja.open(encoding="utf-8-sig", newline="") as fh:
            filas = list(csv.DictReader(fh))
        marcadas = [f for f in filas if normalizar(f.get("revisar", "")) == "si"]
        revisadas = [f for f in marcadas if normalizar(f.get("genuino", ""))]
        sin_llenar = len(marcadas) - len(revisadas)
        if sin_llenar:
            faltan.append(f"{hoja.name}: {sin_llenar}")
        acuerdo = sum(normalizar(f.get("genuino", "")) == normalizar(f.get("claude_genuino", "")) for f in revisadas)
        k = 0
        for f in filas:
            etiqueta = normalizar(f.get("genuino", "")) or normalizar(f.get("claude_genuino", ""))
            k += etiqueta == "si"
        n = len(filas)
        lo, hi = wilson(k, n)
        acuerdo_txt = f"{acuerdo}/{len(revisadas)}" if revisadas else "—"
        print(f"| {hoja.stem} | {len(revisadas)}/{len(marcadas)} | {acuerdo_txt} | {k}/{n} | {lo:.0f}–{hi:.0f} % |")
        tot_k += k
        tot_n += n
        tot_rev += len(revisadas)
        tot_marcadas += len(marcadas)
        tot_acuerdo += acuerdo
        tot_comparables += len(revisadas)
    lo, hi = wilson(tot_k, tot_n)
    acuerdo_txt = f"{tot_acuerdo}/{tot_comparables}" if tot_comparables else "—"
    print(f"| **Total** | {tot_rev}/{tot_marcadas} | {acuerdo_txt} | **{tot_k}/{tot_n} ({100 * tot_k / tot_n:.1f} %)** | {lo:.0f}–{hi:.0f} % |")
    if faltan:
        print("\nFilas marcadas sin `genuino` (se usa la lectura de Claude): " + ", ".join(faltan))
    else:
        print("\nTodas las filas marcadas tienen `genuino`.")


if __name__ == "__main__":
    main()
