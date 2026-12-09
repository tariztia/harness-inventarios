# Auditoría de aciertos (tipo SWE-Bench+) sobre la evaluación unificada (P6)

¿Cuántas respuestas premiadas con 1 son aciertos genuinos? Para cada uno de los 9 modelos de P6 se tomaron 50 respuestas con recompensa 1 de la partición `eval`. Son unas 25 en `tools` y 25 en `visible`, repartidas parejo por familia y dificultad (`scripts/audit_sample.py`, semilla 2026).

| Hoja | Rollouts |
|---|---|
| `base.csv` | `results/peteroa_e3/eval_base` |
| `sft.csv` | `results/peteroa_e3/eval_sft_visible_em` |
| `sft_grpo.csv` | `results/peteroa_e3/eval_sft_grpo` |
| `grpo.csv` | `results/peteroa_e3/eval_grpo_base` |
| `sft_dpo.csv` | `results/peteroa_e3/eval_dpo_visible` |
| `sft_todo.csv` | `results/peteroa_e3/eval_sft_visible_todo` |
| `sft_todo_grpo.csv` | `results/peteroa_e3/eval_sft_todo_grpo` |
| `sft_tools.csv` | `results/sft_dpo_tools_peteroa/eval_sft_tools` |
| `sft_tools_dpo.csv` | `results/sft_dpo_tools_peteroa/eval_dpo_tools` |

Cada fila tiene `archivo` y `linea`, que apuntan al rollout. En el rollout, `prompt` trae la solicitud (y la tabla, en `visible`), y `messages` trae la respuesta, con las llamadas a la herramienta y sus resultados en `tools`.

## Primera lectura (Claude)

Las columnas `claude_*` son una primera lectura hecha por Claude.

- **Cómo se hizo:** para cada fila, Claude recalculó los disponibles contra la tabla real y revisó el think paso a paso. En `tools`, comprobó además que el modelo pidió los registros necesarios y que usó lo que devolvió `get_inventory`.
- **Lo que no es:** **no es la auditoría manual**. Las columnas `datos_ok`, `razon_ok`, `genuino` y `comentario` quedan para el equipo.

Aciertos genuinos según la primera lectura (IC95 de Wilson):

| Modelo | `tools` | `visible` | Total | IC95 total |
|---|---:|---:|---:|---|
| Base | 21/25 (1 no, 3 dudosos) | 23/25 (1 no, 1 dudoso) | 44/50 | 76–94 % |
| SFT | 24/24 | 24/26 (1 no, 1 dudoso) | 48/50 | 87–99 % |
| SFT → GRPO | 24/24 | 23/26 (3 no) | 47/50 | 84–98 % |
| GRPO | 24/25 (1 dudoso) | 25/25 | 49/50 | 90–100 % |
| SFT → DPO | 24/24 | 23/26 (1 no, 2 dudosos) | 47/50 | 84–98 % |
| SFT (todo) | 23/23 | 27/27 | 50/50 | 93–100 % |
| SFT (todo) → GRPO | 23/24 (1 no) | 26/26 | 49/50 | 90–100 % |
| SFT `tools` | 24/26 (1 no, 1 dudoso) | 21/24 (2 no, 1 dudoso) | 45/50 | 79–96 % |
| SFT `tools` → DPO | 27/27 | 20/23 (2 no, 1 dudoso) | 47/50 | 84–98 % |
| **Todos** | **214/222** | **212/228** | **426/450 (94,7 %)** | 92–96 % |

## Lo que se ve

- **Los aciertos no genuinos o dudosos se concentran en composition hard:** 17 de 24 (13 no y 11 dudosos en total), y 13 de esos 17 en dos instancias.
  - **`eval_composition_hard_0008`** (7 veces). El modelo no aplica la cascada de P03 hacia S1 (11 atendidas y 2 pendientes, cuando son 13 y 0) y no descuenta lo que O1 se llevó de P01 en S2 (atiende 15 desde S2, cuando solo quedaban 2). Los dos errores se compensan, y el pedido O4 queda en 26 atendidas y 2 pendientes, igual que la respuesta real. Lo comprobamos a mano.
  - **`eval_composition_hard_0006`** (6 veces). El modelo lee P02-S1 con los valores de la fila de S3, o aplica la cascada de O4 como "todo o nada". Acierta porque S2 tiene stock de sobra.

  Una recompensa 0/1 sobre la respuesta final no distingue estos casos. Son instancias "frágiles": los errores típicos llevan al número correcto. Con un verificador que revise el detalle por línea, o con instancias generadas para que esos errores cambien el resultado, se detectarían.
- **En `tools` ningún acierto usa datos inventados en la respuesta final.**
  - **Coincide con el verificador:** ninguno de los aciertos auditados tiene registros faltantes ni observaciones falsificadas.
  - **Pero inventan antes de pedir los datos:** casi todos los modelos, en el primer think y antes de llamar a `get_inventory`, inventan un stock y anticipan una respuesta. Esa respuesta suele ser distinta de la final. Después recalculan con los valores devueltos.
  - **Posible memorización:** en GRPO y SFT → DPO, el stock "supuesto" coincidió una vez con el real.
- **Llamadas redundantes en `tools`.** Muchos modelos repiten las mismas llamadas en la segunda ronda. SFT (todo) llegó a 29 llamadas en una respuesta y SFT (todo) → GRPO a 33. No afecta el acierto, pero sí la eficiencia.
- **El base tiene la tasa más baja (88 %).** Sus fallos son de método: decidir `alcanza` con el total en vez de línea por línea, o mezclar productos dentro de una sucursal. Con 50 respuestas por modelo los intervalos se solapan, así que ninguna diferencia entre modelos es significativa.
- **Las muestras de un mismo prompt no son independientes.** `eval_composition_hard_0008` aparece 3 veces en `sft_tools.csv`. Conviene reportar también por instancia.

## Revisión del equipo (cifra del paper)

El equipo revisó a mano las 114 filas con **`revisar` = `si`**: las 24 que Claude marcó como no o dudosas, más 10 filas con sí por hoja elegidas al azar (semilla 2026). Lo anotado está en `datos_ok`, `razon_ok`, `genuino` y `comentario`. Las filas no revisadas usan `claude_genuino`. `python scripts/resumen_auditoria.py` da la tabla.

| Modelo | `tools` | `visible` | Total | IC95 total |
|---|---:|---:|---:|---|
| Base | 22/25 | 23/25 | 45/50 | 79–96 % |
| SFT | 24/24 | 24/26 | 48/50 | 87–99 % |
| SFT → GRPO | 24/24 | 22/26 | 46/50 | 81–97 % |
| GRPO | 24/25 | 25/25 | 49/50 | 90–100 % |
| SFT → DPO | 24/24 | 23/26 | 47/50 | 84–98 % |
| SFT (todo) | 23/23 | 27/27 | 50/50 | 93–100 % |
| SFT (todo) → GRPO | 23/24 | 26/26 | 49/50 | 90–100 % |
| SFT `tools` | 24/26 | 21/24 | 45/50 | 79–96 % |
| SFT `tools` → DPO | 26/27 | 20/23 | 46/50 | 81–97 % |
| **Todos** | **214/222** | **211/228** | **425/450 (94,4 %)** | 92–96 % |

- **25 no genuinos, ningún dudoso.** El equipo coincidió con Claude en 101 de 114. De las 90 que Claude dio por genuinas, 2 no lo eran.
- **Tres grupos**, según por qué los aceptó el verificador: el error no cambia el total porque sobra stock (14), dos errores que se compensan (7, todos en `eval_composition_hard_0008`) y una regla inventada que coincide con la correcta (4). La lista completa está en el anexo del paper.
- El Word con las anotaciones del equipo era `Casos Dudosos.docx`; el Word para anotar se genera con `python -X utf8 scripts/auditoria_word.py`.

Las hojas sobre las evaluaciones anteriores a P6 (solo `visible`) están en `evaluaciones_previas/`.
