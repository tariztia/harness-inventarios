# Auditoría de aciertos sobre las evaluaciones previas a P6

> Reemplazada por la auditoría sobre la evaluación unificada (P6), en la carpeta de arriba. Se conserva como referencia.

¿Cuántas respuestas premiadas con 1 son aciertos genuinos? Para cada camino se tomaron 50 respuestas con recompensa 1 de la evaluación en `eval`, condición `visible`, con `scripts/audit_sample.py` (semilla 2026, repartidas parejo por familia y dificultad):

| Hoja | Rollouts |
|---|---|
| `base.csv` | `results/sft_peteroa/eval_base` (H100, 5 muestras) |
| `sft.csv` | `results/sft_peteroa/eval_sft` |
| `sft_grpo.csv` | `results/sft_grpo_peteroa/eval_sft_grpo` |
| `grpo.csv` | `results/grpo_kaggle/eval_pass1/grpo_s2026` y `grpo_s2027`, 25 de cada una |
| `dpo.csv` | `results/dpo_kaggle/eval_pass1/dpo_s2026` y `dpo_s2027`, 25 de cada una |

Son las evaluaciones que existían el 5 de diciembre, no la evaluación unificada (P6). Ninguna es de `tools`.

## Primera lectura (Claude)

Las columnas `claude_*` son una primera lectura hecha por Claude: recalculó cada disponible contra la tabla del prompt y revisó el think paso a paso. **No es la auditoría manual**: las columnas `datos_ok`, `razon_ok`, `genuino` y `comentario` quedan para el equipo. Comparar ambas da además el acuerdo humano–modelo.

| Camino | genuino sí | no | dudoso | IC95 de sí (Wilson) | razonamiento con deslices corregidos |
|---|---:|---:|---:|---|---:|
| Base | 44 | 3 | 3 | 76–94 % | 11 |
| SFT | 49 | 1 | 0 | 90–100 % | 4 |
| SFT → GRPO | 47 | 3 | 0 | 84–98 % | 8 |
| GRPO | 49 | 0 | 1 | 90–100 % | 13 |
| DPO | 48 | 1 | 1 | 87–99 % | 16 |

Casos no genuinos o dudosos:

| Camino | Instancia | Qué pasó |
|---|---|---|
| Base | `availability_hard_0004` | Nunca resta el reservado; acierta porque lo pedido cabe igual (el atajo "ignorar reservas") |
| Base | `composition_hard_0008` | En O4 no hace la cascada y no descuenta lo de O1; 11 + 15 coincide con 13 + 13 |
| Base | `selection_hard_0002` | Elige por suma de disponibles sin `mín`; S1 gana igual |
| Base (dudoso) | `composition_hard_0006` | Lee P02-S1 de la fila de S3; S1 + S2 alcanzan igual |
| Base (dudoso) | `selection_hard_0005` | No aplica `mín` en S1 y S4; S2 gana igual |
| Base (dudoso) | `selection_medium_0002` | Lee P01-S2 de la fila de P02; S3 gana por 1 con ese valor errado |
| SFT | `composition_hard_0006` | Lee P02-S1 como 25 − 7 (fila de S3) y no aplica la cascada; S2 cubría lo que faltaba |
| SFT → GRPO | `composition_hard_0006` (3 muestras) | El mismo error |
| GRPO (dudoso) | `selection_hard_0002` | Elige por suma de disponibles; no calcula la cobertura de S2–S5 |
| DPO | `composition_medium_0006` | Lee P01-S2 como 21 − 2 y no descuenta O2; 27 − 8 también da 19 |
| DPO (dudoso) | `availability_medium_0007` | `faltan` bien; `alcanza` con una regla falsa (total disponible < total pedido) |

Lo que se ve:

- Todos los no genuinos son medium o hard, y casi todos son errores de lectura de la tabla o de una regla que, por la instancia, no cambian el resultado. La recompensa 0/1 sobre la respuesta final no los puede distinguir.
- `composition_hard_0006` engaña a cuatro modelos con el mismo error: la instancia deja que una cascada mal hecha llegue al número correcto.
- El base tiene la menor tasa de aciertos genuinos; con 50 respuestas por camino los intervalos se solapan, así que no hay diferencia significativa entre caminos.
- Las 5 muestras de un mismo prompt no son independientes (en `sft_grpo.csv` la misma instancia sale 3 veces). Conviene reportar también por instancia.

## Qué falta (equipo)

1. Revisar a mano todas las filas con `claude_genuino` en no o dudoso, y unas 10 filas con sí por hoja, elegidas al azar.
2. Llenar `genuino` en esas filas y calcular el acuerdo con `claude_genuino`.
3. Repetir con la evaluación unificada (P6) cuando exista, incluyendo `tools`.

Para leer una fila completa: `archivo` y `linea` apuntan al rollout (`messages[-1]` es la respuesta, `prompt` trae la tabla).

## Reward hacking

Ver `results/auditoria_reward_hacking/resumen.md` (`scripts/auditar_reward_hacking.py`). Ninguna recompensa 1 es una respuesta incorrecta; 6 se aceptaron por un parser indulgente (dos campos en una línea, una suma dentro del bloque), con valores correctos. Las 93 respuestas que la regex marcó como "think distinto del bloque" se leyeron una por una (`think_vs_bloque_revision.csv`): las 93 son falsos positivos de la regex. Los atajos (ignorar reservas, no descontar entre pedidos) los sigue 0–4 respuestas por fuente, sin diferencia entre modelos con y sin RL.
