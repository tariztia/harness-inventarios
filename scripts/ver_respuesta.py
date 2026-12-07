"""Muestra una fila de la auditoria manual: inventario real, respuesta correcta y respuesta del modelo.

Uso:
    python scripts/ver_respuesta.py sft 73
    python scripts/ver_respuesta.py sft_tools 512 > fila.txt     # para leerla con calma

El primer argumento es la hoja de results/auditoria_manual/ (sin .csv); el segundo, la columna
`linea` de esa fila. Muestra la solicitud, el inventario completo con lo disponible, la respuesta
correcta segun el solucionador y la conversacion completa del modelo (razonamiento, llamadas a
la herramienta y lo que devolvio).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

CARPETAS = {
    "base": "results/peteroa_e3/eval_base",
    "sft": "results/peteroa_e3/eval_sft_visible_em",
    "sft_grpo": "results/peteroa_e3/eval_sft_grpo",
    "grpo": "results/peteroa_e3/eval_grpo_base",
    "sft_dpo": "results/peteroa_e3/eval_dpo_visible",
    "sft_todo": "results/peteroa_e3/eval_sft_visible_todo",
    "sft_todo_grpo": "results/peteroa_e3/eval_sft_todo_grpo",
    "sft_tools": "results/sft_dpo_tools_peteroa/eval_sft_tools",
    "sft_tools_dpo": "results/sft_dpo_tools_peteroa/eval_dpo_tools",
    "sft_mixto": "results/peteroa_e3/eval_sft_mixto",
}


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] not in CARPETAS:
        print(__doc__)
        print("Hojas: " + ", ".join(CARPETAS))
        return 2
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    carpeta = ROOT / CARPETAS[sys.argv[1]]
    linea = int(sys.argv[2])
    archivo = next(carpeta.glob("rollouts_*.jsonl"))
    with archivo.open(encoding="utf-8") as fh:
        for i, texto in enumerate(fh, 1):
            if i == linea:
                rollout = json.loads(texto)
                break
        else:
            print(f"{archivo.name} no tiene la linea {linea}")
            return 1

    from analyze_results import read_manifest, regenerate_instances

    instancias, _ = regenerate_instances(read_manifest(carpeta))
    instancia = next(x for x in instancias if x.id == rollout["instance_id"])

    print(f"=== {rollout['instance_id']} · muestra {rollout['sample']} · condicion {rollout['condition']}")
    print(f"Recompensa: {rollout['verdict']['reward']}\n")
    print("--- SOLICITUD")
    print(instancia.request)
    print("\n--- INVENTARIO REAL (disponible = fisico - reservado)")
    print(f"{'producto':>9} {'sucursal':>9} {'fisico':>7} {'reservado':>10} {'disponible':>11}")
    for r in instancia.inventory:
        print(f"{r.product_id:>9} {r.location_id:>9} {r.physical_stock:>7} {r.reserved_stock:>10} "
              f"{r.physical_stock - r.reserved_stock:>11}")
    print("\n--- RESPUESTA CORRECTA (solucionador)")
    for clave, valor in instancia.expected.items():
        print(f"  {clave}: {valor}")
    if instancia.solution_program:
        print("\n--- CALCULO DEL SOLUCIONADOR")
        print(instancia.solution_program if isinstance(instancia.solution_program, str)
              else json.dumps(instancia.solution_program, ensure_ascii=False, indent=1))
    print("\n--- CONVERSACION DEL MODELO")
    for mensaje in rollout["messages"]:
        print(f"\n[{mensaje['role']}]")
        print(mensaje.get("content") or "")
        for llamada in mensaje.get("tool_calls") or []:
            print(f"<tool_call> {json.dumps(llamada, ensure_ascii=False)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
