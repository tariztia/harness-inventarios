# Informe del piloto

- Etapa: `eval_final`; split `eval`; semilla base 2026; 10 por celda; 5 muestras.
- Entorno: GPU NVIDIA H100 80GB HBM3; torch 2.14.0+cu130; transformers 5.22.2.
- Código: `e666dea83780d165`; fecha 2026-12-06T03:09:57+00:00.
- Archivos leídos: 1. Rollouts válidos: 900.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | completo | 900/900 | 0.325 | — |

## Resultados por modelo, condición, familia y dificultad

**pass@1 (todas las muestras)** es el estimador insesgado: los aciertos de cada instancia divididos por sus muestras, promediados sobre instancias (Chen et al., 2021). Es la cifra principal: usa todas las muestras y varía menos entre corridas. Su IC95 es normal sobre instancias. **pass@1 (muestra 0)** usa solo la primera muestra, con IC de Wilson; se conserva para comparar con corridas anteriores. pass@5 cuenta las instancias con al menos un acierto entre las primeras 5 muestras (IC de Wilson).

### `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo`

| Condición | Familia | Nivel | n inst. | pass@1 (todas las muestras) | pass@1 (muestra 0) | pass@5 | Tasa por muestra | Incompletas k=5 |
|---|---|---|---|---|---|---|---|---|
| tools | availability | easy | 10 | 92.0 % (9.2/10; IC95 86–98) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 92.0 % | 0 |
| tools | availability | medium | 10 | 96.0 % (9.6/10; IC95 91–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 96.0 % | 0 |
| tools | availability | hard | 10 | 88.0 % (8.8/10; IC95 76–100) | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | 88.0 % | 0 |
| tools | selection | easy | 10 | 70.0 % (7.0/10; IC95 57–83) | 70.0 % (7/10; IC95 40–89) | 100.0 % (10/10; IC95 72–100) | 70.0 % | 0 |
| tools | selection | medium | 10 | 36.0 % (3.6/10; IC95 21–51) | 20.0 % (2/10; IC95 6–51) | 90.0 % (9/10; IC95 60–98) | 36.0 % | 0 |
| tools | selection | hard | 10 | 10.0 % (1.0/10; IC95 0–21) | 10.0 % (1/10; IC95 2–40) | 30.0 % (3/10; IC95 11–60) | 10.0 % | 0 |
| tools | composition | easy | 10 | 12.0 % (1.2/10; IC95 3–21) | 0.0 % (0/10; IC95 0–28) | 50.0 % (5/10; IC95 24–76) | 12.0 % | 0 |
| tools | composition | medium | 10 | 2.0 % (0.2/10; IC95 0–6) | 10.0 % (1/10; IC95 2–40) | 10.0 % (1/10; IC95 2–40) | 2.0 % | 0 |
| tools | composition | hard | 10 | 4.0 % (0.4/10; IC95 0–9) | 10.0 % (1/10; IC95 2–40) | 20.0 % (2/10; IC95 6–51) | 4.0 % | 0 |
| visible | availability | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | availability | medium | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | availability | hard | 10 | 94.0 % (9.4/10; IC95 86–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 94.0 % | 0 |
| visible | selection | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | selection | medium | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | selection | hard | 10 | 86.0 % (8.6/10; IC95 73–99) | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | 86.0 % | 0 |
| visible | composition | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | composition | medium | 10 | 92.0 % (9.2/10; IC95 83–100) | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | 92.0 % | 0 |
| visible | composition | hard | 10 | 38.0 % (3.8/10; IC95 14–62) | 40.0 % (4/10; IC95 17–69) | 70.0 % (7/10; IC95 40–89) | 38.0 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@5 | Herramientas pass@5 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | easy | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | +0.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | hard | 100.0 % (10/10; IC95 72–100) | 80.0 % (8/10; IC95 49–94) | -20.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | medium | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | +0.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | easy | 100.0 % (10/10; IC95 72–100) | 0.0 % (0/10; IC95 0–28) | -100.0 pts | 100.0 % (10/10; IC95 72–100) | 50.0 % (5/10; IC95 24–76) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | hard | 40.0 % (4/10; IC95 17–69) | 10.0 % (1/10; IC95 2–40) | -30.0 pts | 70.0 % (7/10; IC95 40–89) | 20.0 % (2/10; IC95 6–51) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | medium | 80.0 % (8/10; IC95 49–94) | 10.0 % (1/10; IC95 2–40) | -70.0 pts | 100.0 % (10/10; IC95 72–100) | 10.0 % (1/10; IC95 2–40) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | easy | 100.0 % (10/10; IC95 72–100) | 70.0 % (7/10; IC95 40–89) | -30.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | hard | 80.0 % (8/10; IC95 49–94) | 10.0 % (1/10; IC95 2–40) | -70.0 pts | 100.0 % (10/10; IC95 72–100) | 30.0 % (3/10; IC95 11–60) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | medium | 100.0 % (10/10; IC95 72–100) | 20.0 % (2/10; IC95 6–51) | -80.0 pts | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) |

### Diagnóstico de herramientas (por muestra)

| Modelo | Familia | Nivel | Llamadas válidas | Argumentos correctos | Datos requeridos | Límite excedido | Correcta sin recompensa |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | easy | 98.0 % (49/50) | 98.0 % (49/50) | 98.0 % (49/50) | 6.0 % (3/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | medium | 98.0 % (49/50) | 98.0 % (49/50) | 98.0 % (49/50) | 2.0 % (1/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | hard | 92.0 % (46/50) | 92.0 % (46/50) | 94.0 % (47/50) | 0.0 % (0/50) | 2.0 % (1/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | easy | 94.0 % (47/50) | 86.0 % (43/50) | 88.0 % (44/50) | 22.0 % (11/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | medium | 66.0 % (33/50) | 66.0 % (33/50) | 66.0 % (33/50) | 30.0 % (15/50) | 2.0 % (1/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | hard | 56.0 % (28/50) | 56.0 % (28/50) | 20.0 % (10/50) | 34.0 % (17/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | easy | 94.0 % (47/50) | 94.0 % (47/50) | 100.0 % (50/50) | 88.0 % (44/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | medium | 90.0 % (45/50) | 90.0 % (45/50) | 74.0 % (37/50) | 80.0 % (40/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | hard | 76.0 % (38/50) | 76.0 % (38/50) | 68.0 % (34/50) | 64.0 % (32/50) | 2.0 % (1/50) |

`Correcta sin recompensa` cuenta respuestas finales correctas que no recibieron recompensa, por ejemplo sin haber obtenido los datos: una señal de adivinación.

## Comparación con líneas base

Cada regla se evalúa con `verify_final_text` sobre las mismas instancias que los rollouts. Las triviales y de azar no leen el inventario. Las marcadas como `error_razonable` o azar contado sí lo leen: son errores plausibles, no azar. El control usa `expected` y solo valida el formato; no se compara con los modelos. Las reglas miden solo el texto final; en `tools` el modelo necesita además evidencia.

| Regla | Clase | avail/easy | avail/medium | avail/hard | selec/easy | selec/medium | selec/hard | compo/easy | compo/medium | compo/hard |
|---|---|---|---|---|---|---|---|---|---|---|
| `control_expected` | control | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 |
| `ignorar_reservas` | error_razonable | 5/10 | 5/10 | 5/10 | 0/10 | 0/10 | 1/10 | 3/10 | 3/10 | 3/10 |
| `no_descontar_stock` | error_razonable | — | — | — | — | — | — | 3/10 | 3/10 | 3/10 |
| `nunca_alcanza` | trivial | 0/10 | 0/10 | 0/10 | — | — | — | — | — | — |
| `primera_sucursal` | trivial | — | — | — | 0/10 | 0/10 | 1/10 | — | — | — |
| `primera_sucursal_contada` | error_razonable | — | — | — | 3/10 | 2/10 | 2/10 | — | — | — |
| `siempre_alcanza` | trivial | 5/10 | 5/10 | 5/10 | — | — | — | — | — | — |
| `sucursal_azar` | azar | — | — | — | 0/10 | 0/10 | 0/10 | — | — | — |
| `sucursal_azar_contada` | azar | — | — | — | 2/10 | 2/10 | 3/10 | — | — | — |
| `todo_atendido` | trivial | — | — | — | — | — | — | 3/10 | 3/10 | 3/10 |

Cada fila se compara con la tasa de la regla sobre las mismas instancias de ese modelo y condición. `supera` significa que el límite inferior del IC de pass@1 queda sobre la tasa de la regla; `no_distinguible`, que la regla cae dentro del IC. Son muchas comparaciones con IC95 sin corrección por multiplicidad: algún `supera` puede ser casual.

| Modelo | Condición | Familia | Nivel | Mejor sin inventario | pass@1 frente a ella | Mejor con inventario | pass@1 frente a ella |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | hard | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | easy | primera_sucursal 0.0 % | supera | primera_sucursal_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | medium | primera_sucursal 0.0 % | supera | primera_sucursal_contada 20.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | hard | primera_sucursal 10.0 % | no_distinguible | sucursal_azar_contada 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | easy | todo_atendido 30.0 % | por_debajo | ignorar_reservas 30.0 % | por_debajo |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | medium | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | hard | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | hard | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | easy | primera_sucursal 0.0 % | supera | primera_sucursal_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | medium | primera_sucursal 0.0 % | supera | primera_sucursal_contada 20.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | hard | primera_sucursal 10.0 % | supera | sucursal_azar_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | easy | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | medium | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | hard | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `ok` | 205 | 45.6 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `tool_limit_exceeded` | 163 | 36.2 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `wrong_value` | 57 | 12.7 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `no_answer_block` | 21 | 4.7 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `missing_evidence` | 3 | 0.7 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `multiple_answer_blocks` | 1 | 0.2 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | `ok` | 405 | 90.0 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | `wrong_value` | 42 | 9.3 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | `no_answer_block` | 3 | 0.7 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | 450 | 41.1 % (185/450) | 0.0 % (0/450) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | 450 | 0.7 % (3/450) | 0.0 % (0/450) |

### Fallos cortados por el tope de tokens

Una muestra cortada por `max_new_tokens` recibe 0 aunque el razonamiento fuera bien encaminado. Se separa para no confundir truncamiento con error de razonamiento. Porcentajes sobre todas las muestras.

| Modelo | Condición | Nivel | Muestras | Fallos | Cortados por tokens | Otros fallos |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | easy | 150 | 63 (42.0 %) | 1 (0.7 %) | 62 (41.3 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | medium | 150 | 83 (55.3 %) | 2 (1.3 %) | 81 (54.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | hard | 150 | 99 (66.0 %) | 17 (11.3 %) | 82 (54.7 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | total | 450 | 245 (54.4 %) | 20 (4.4 %) | 225 (50.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | easy | 150 | 0 (0.0 %) | 0 (0.0 %) | 0 (0.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | medium | 150 | 4 (2.7 %) | 0 (0.0 %) | 4 (2.7 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | hard | 150 | 41 (27.3 %) | 3 (2.0 %) | 38 (25.3 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | total | 450 | 45 (10.0 %) | 3 (0.7 %) | 42 (9.3 %) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

**10 de 18 celdas tienen un IC muy ancho.** Hacen falta más instancias antes de sacar conclusiones de ellas.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | hard | pass@1 cercano a 0 %, pero pass@k mayor | IC muy ancho, no concluir | no_distinguible | Señal escasa pero presente: candidata a SFT antes de RL |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | easy | pass@1 cercano a 0 %, pero pass@k mayor | IC muy ancho, no concluir | por_debajo | Señal escasa pero presente: candidata a SFT antes de RL |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | medium | Éxito cercano a 0 % incluso con k intentos | IC muy ancho, no concluir | no_distinguible | Señal escasa: simplificar, SFT o reconsiderar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | hard | Acierto intermedio sin ganancia apreciable | IC muy ancho, no concluir | no_distinguible | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | hard | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |

### Entre condiciones

| Modelo | Familia | Nivel | Lectura | Certeza | Acción sugerida |
|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | easy | Ningún patrón de §6 entre condiciones | tentativa | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | hard | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | medium | Ningún patrón de §6 entre condiciones | tentativa | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | easy | Bien con datos visibles, mal con herramientas | firme | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | hard | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | medium | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | easy | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | hard | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | medium | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |

## Costo

| Modelo | Condición | Muestras | Tokens nuevos por muestra | s por muestra | Horas (suma de `usage.seconds`) | Llegó al tope de tokens |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | 450 | 2390 | 0.59 | 0.07 | 4.7 % (21/450) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | 450 | 992 | 0.10 | 0.01 | 0.7 % (3/450) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 5 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 73 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
