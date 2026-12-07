# Informe del piloto

- Etapa: `test_final`; split `test`; semilla base 2026; 10 por celda; 5 muestras.
- Entorno: GPU NVIDIA H100 80GB HBM3; torch 2.14.0+cu130; transformers 5.22.2.
- Código: `e666dea83780d165`; fecha 2026-12-06T20:45:21+00:00.
- Archivos leídos: 1. Rollouts válidos: 900.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | completo | 900/900 | 0.306 | — |

## Resultados por modelo, condición, familia y dificultad

**pass@1 (todas las muestras)** es el estimador insesgado: los aciertos de cada instancia divididos por sus muestras, promediados sobre instancias (Chen et al., 2021). Es la cifra principal: usa todas las muestras y varía menos entre corridas. Su IC95 es normal sobre instancias. **pass@1 (muestra 0)** usa solo la primera muestra, con IC de Wilson; se conserva para comparar con corridas anteriores. pass@5 cuenta las instancias con al menos un acierto entre las primeras 5 muestras (IC de Wilson).

### `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible`

| Condición | Familia | Nivel | n inst. | pass@1 (todas las muestras) | pass@1 (muestra 0) | pass@5 | Tasa por muestra | Incompletas k=5 |
|---|---|---|---|---|---|---|---|---|
| tools | availability | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| tools | availability | medium | 10 | 96.0 % (9.6/10; IC95 88–100) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 96.0 % | 0 |
| tools | availability | hard | 10 | 78.0 % (7.8/10; IC95 67–89) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 78.0 % | 0 |
| tools | selection | easy | 10 | 88.0 % (8.8/10; IC95 79–97) | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | 88.0 % | 0 |
| tools | selection | medium | 10 | 62.0 % (6.2/10; IC95 46–78) | 60.0 % (6/10; IC95 31–83) | 100.0 % (10/10; IC95 72–100) | 62.0 % | 0 |
| tools | selection | hard | 10 | 12.0 % (1.2/10; IC95 2–22) | 20.0 % (2/10; IC95 6–51) | 40.0 % (4/10; IC95 17–69) | 12.0 % | 0 |
| tools | composition | easy | 10 | 50.0 % (5.0/10; IC95 38–62) | 50.0 % (5/10; IC95 24–76) | 100.0 % (10/10; IC95 72–100) | 50.0 % | 0 |
| tools | composition | medium | 10 | 18.0 % (1.8/10; IC95 4–32) | 20.0 % (2/10; IC95 6–51) | 50.0 % (5/10; IC95 24–76) | 18.0 % | 0 |
| tools | composition | hard | 10 | 0.0 % (0.0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | 0.0 % | 0 |
| visible | availability | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | availability | medium | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | availability | hard | 10 | 98.0 % (9.8/10; IC95 94–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 98.0 % | 0 |
| visible | selection | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | selection | medium | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | selection | hard | 10 | 94.0 % (9.4/10; IC95 86–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 94.0 % | 0 |
| visible | composition | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | composition | medium | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | composition | hard | 10 | 2.0 % (0.2/10; IC95 0–6) | 0.0 % (0/10; IC95 0–28) | 10.0 % (1/10; IC95 2–40) | 2.0 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@5 | Herramientas pass@5 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | availability | easy | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | +0.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | availability | hard | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) | -10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | availability | medium | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) | -10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | composition | easy | 100.0 % (10/10; IC95 72–100) | 50.0 % (5/10; IC95 24–76) | -50.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | composition | hard | 0.0 % (0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | +0.0 pts | 10.0 % (1/10; IC95 2–40) | 0.0 % (0/10; IC95 0–28) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | composition | medium | 100.0 % (10/10; IC95 72–100) | 20.0 % (2/10; IC95 6–51) | -80.0 pts | 100.0 % (10/10; IC95 72–100) | 50.0 % (5/10; IC95 24–76) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | selection | easy | 100.0 % (10/10; IC95 72–100) | 80.0 % (8/10; IC95 49–94) | -20.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | selection | hard | 100.0 % (10/10; IC95 72–100) | 20.0 % (2/10; IC95 6–51) | -80.0 pts | 100.0 % (10/10; IC95 72–100) | 40.0 % (4/10; IC95 17–69) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | selection | medium | 100.0 % (10/10; IC95 72–100) | 60.0 % (6/10; IC95 31–83) | -40.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |

### Diagnóstico de herramientas (por muestra)

| Modelo | Familia | Nivel | Llamadas válidas | Argumentos correctos | Datos requeridos | Límite excedido | Correcta sin recompensa |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | availability | easy | 98.0 % (49/50) | 98.0 % (49/50) | 100.0 % (50/50) | 0.0 % (0/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | availability | medium | 96.0 % (48/50) | 96.0 % (48/50) | 96.0 % (48/50) | 0.0 % (0/50) | 4.0 % (2/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | availability | hard | 82.0 % (41/50) | 82.0 % (41/50) | 82.0 % (41/50) | 0.0 % (0/50) | 4.0 % (2/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | selection | easy | 90.0 % (45/50) | 88.0 % (44/50) | 90.0 % (45/50) | 2.0 % (1/50) | 4.0 % (2/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | selection | medium | 68.0 % (34/50) | 64.0 % (32/50) | 70.0 % (35/50) | 8.0 % (4/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | selection | hard | 64.0 % (32/50) | 64.0 % (32/50) | 16.0 % (8/50) | 16.0 % (8/50) | 8.0 % (4/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | composition | easy | 92.0 % (46/50) | 92.0 % (46/50) | 92.0 % (46/50) | 42.0 % (21/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | composition | medium | 90.0 % (45/50) | 90.0 % (45/50) | 88.0 % (44/50) | 68.0 % (34/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | composition | hard | 48.0 % (24/50) | 48.0 % (24/50) | 26.0 % (13/50) | 30.0 % (15/50) | 0.0 % (0/50) |

`Correcta sin recompensa` cuenta respuestas finales correctas que no recibieron recompensa, por ejemplo sin haber obtenido los datos: una señal de adivinación.

## Comparación con líneas base

Cada regla se evalúa con `verify_final_text` sobre las mismas instancias que los rollouts. Las triviales y de azar no leen el inventario. Las marcadas como `error_razonable` o azar contado sí lo leen: son errores plausibles, no azar. El control usa `expected` y solo valida el formato; no se compara con los modelos. Las reglas miden solo el texto final; en `tools` el modelo necesita además evidencia.

| Regla | Clase | avail/easy | avail/medium | avail/hard | selec/easy | selec/medium | selec/hard | compo/easy | compo/medium | compo/hard |
|---|---|---|---|---|---|---|---|---|---|---|
| `control_expected` | control | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 |
| `ignorar_reservas` | error_razonable | 5/10 | 5/10 | 5/10 | 3/10 | 1/10 | 1/10 | 1/10 | 3/10 | 1/10 |
| `no_descontar_stock` | error_razonable | — | — | — | — | — | — | 1/10 | 3/10 | 1/10 |
| `nunca_alcanza` | trivial | 0/10 | 0/10 | 0/10 | — | — | — | — | — | — |
| `primera_sucursal` | trivial | — | — | — | 3/10 | 1/10 | 1/10 | — | — | — |
| `primera_sucursal_contada` | error_razonable | — | — | — | 6/10 | 6/10 | 2/10 | — | — | — |
| `siempre_alcanza` | trivial | 5/10 | 5/10 | 5/10 | — | — | — | — | — | — |
| `sucursal_azar` | azar | — | — | — | 3/10 | 0/10 | 0/10 | — | — | — |
| `sucursal_azar_contada` | azar | — | — | — | 6/10 | 3/10 | 3/10 | — | — | — |
| `todo_atendido` | trivial | — | — | — | — | — | — | 1/10 | 3/10 | 1/10 |

Cada fila se compara con la tasa de la regla sobre las mismas instancias de ese modelo y condición. `supera` significa que el límite inferior del IC de pass@1 queda sobre la tasa de la regla; `no_distinguible`, que la regla cae dentro del IC. Son muchas comparaciones con IC95 sin corrección por multiplicidad: algún `supera` puede ser casual.

| Modelo | Condición | Familia | Nivel | Mejor sin inventario | pass@1 frente a ella | Mejor con inventario | pass@1 frente a ella |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | availability | hard | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | selection | easy | primera_sucursal 30.0 % | supera | primera_sucursal_contada 60.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | selection | medium | primera_sucursal 10.0 % | supera | primera_sucursal_contada 60.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | selection | hard | primera_sucursal 10.0 % | no_distinguible | sucursal_azar_contada 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | composition | easy | todo_atendido 10.0 % | supera | ignorar_reservas 10.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | composition | medium | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | composition | hard | todo_atendido 10.0 % | no_distinguible | ignorar_reservas 10.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | availability | hard | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | selection | easy | primera_sucursal 30.0 % | supera | primera_sucursal_contada 60.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | selection | medium | primera_sucursal 10.0 % | supera | primera_sucursal_contada 60.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | selection | hard | primera_sucursal 10.0 % | supera | sucursal_azar_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | composition | easy | todo_atendido 10.0 % | supera | ignorar_reservas 10.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | composition | medium | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | composition | hard | todo_atendido 10.0 % | no_distinguible | ignorar_reservas 10.0 % | no_distinguible |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | `ok` | 252 | 56.0 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | `tool_limit_exceeded` | 83 | 18.4 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | `wrong_value` | 71 | 15.8 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | `no_answer_block` | 33 | 7.3 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | `missing_evidence` | 10 | 2.2 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | `multiple_answer_blocks` | 1 | 0.2 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | `ok` | 397 | 88.2 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | `wrong_value` | 48 | 10.7 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | `no_answer_block` | 5 | 1.1 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | 450 | 26.0 % (117/450) | 0.0 % (0/450) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | 450 | 1.1 % (5/450) | 0.0 % (0/450) |

### Fallos cortados por el tope de tokens

Una muestra cortada por `max_new_tokens` recibe 0 aunque el razonamiento fuera bien encaminado. Se separa para no confundir truncamiento con error de razonamiento. Porcentajes sobre todas las muestras.

| Modelo | Condición | Nivel | Muestras | Fallos | Cortados por tokens | Otros fallos |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | easy | 150 | 31 (20.7 %) | 1 (0.7 %) | 30 (20.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | medium | 150 | 62 (41.3 %) | 3 (2.0 %) | 59 (39.3 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | hard | 150 | 105 (70.0 %) | 39 (26.0 %) | 66 (44.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | total | 450 | 198 (44.0 %) | 43 (9.6 %) | 155 (34.4 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | easy | 150 | 0 (0.0 %) | 0 (0.0 %) | 0 (0.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | medium | 150 | 0 (0.0 %) | 0 (0.0 %) | 0 (0.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | hard | 150 | 53 (35.3 %) | 5 (3.3 %) | 48 (32.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | total | 450 | 53 (11.8 %) | 5 (1.1 %) | 48 (10.7 %) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

**8 de 18 celdas tienen un IC muy ancho.** Hacen falta más instancias antes de sacar conclusiones de ellas.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | availability | medium | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | availability | hard | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | selection | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | selection | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | selection | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | composition | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | composition | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | composition | hard | Éxito cercano a 0 % incluso con k intentos | tentativa | no_distinguible | Señal escasa: simplificar, SFT o reconsiderar |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | availability | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | availability | hard | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | selection | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | selection | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | selection | hard | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | composition | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | composition | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | composition | hard | Éxito cercano a 0 % incluso con k intentos | IC muy ancho, no concluir | no_distinguible | Señal escasa: simplificar, SFT o reconsiderar |

### Entre condiciones

| Modelo | Familia | Nivel | Lectura | Certeza | Acción sugerida |
|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | availability | easy | Ningún patrón de §6 entre condiciones | tentativa | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | availability | hard | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | availability | medium | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | composition | easy | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | composition | hard | Mal en ambas condiciones | firme | Aislar operaciones y ajustar niveles |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | composition | medium | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | selection | easy | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | selection | hard | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | selection | medium | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |

## Costo

| Modelo | Condición | Muestras | Tokens nuevos por muestra | s por muestra | Horas (suma de `usage.seconds`) | Llegó al tope de tokens |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | tools | 450 | 2698 | 0.53 | 0.07 | 9.8 % (44/450) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em+lora:dpo_visible` | visible | 450 | 1194 | 0.11 | 0.01 | 1.1 % (5/450) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 5 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 66 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
