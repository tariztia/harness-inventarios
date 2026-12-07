# Informe del piloto

- Etapa: `test_final`; split `test`; semilla base 2026; 10 por celda; 5 muestras.
- Entorno: GPU NVIDIA H100 80GB HBM3; torch 2.14.0+cu130; transformers 5.22.2.
- Código: `e666dea83780d165`; fecha 2026-12-06T20:57:05+00:00.
- Archivos leídos: 1. Rollouts válidos: 900.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | completo | 900/900 | 0.287 | — |

## Resultados por modelo, condición, familia y dificultad

**pass@1 (todas las muestras)** es el estimador insesgado: los aciertos de cada instancia divididos por sus muestras, promediados sobre instancias (Chen et al., 2021). Es la cifra principal: usa todas las muestras y varía menos entre corridas. Su IC95 es normal sobre instancias. **pass@1 (muestra 0)** usa solo la primera muestra, con IC de Wilson; se conserva para comparar con corridas anteriores. pass@5 cuenta las instancias con al menos un acierto entre las primeras 5 muestras (IC de Wilson).

### `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo`

| Condición | Familia | Nivel | n inst. | pass@1 (todas las muestras) | pass@1 (muestra 0) | pass@5 | Tasa por muestra | Incompletas k=5 |
|---|---|---|---|---|---|---|---|---|
| tools | availability | easy | 10 | 94.0 % (9.4/10; IC95 88–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 94.0 % | 0 |
| tools | availability | medium | 10 | 90.0 % (9.0/10; IC95 83–97) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 90.0 % | 0 |
| tools | availability | hard | 10 | 86.0 % (8.6/10; IC95 78–94) | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | 86.0 % | 0 |
| tools | selection | easy | 10 | 92.0 % (9.2/10; IC95 83–100) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 92.0 % | 0 |
| tools | selection | medium | 10 | 30.0 % (3.0/10; IC95 19–41) | 30.0 % (3/10; IC95 11–60) | 90.0 % (9/10; IC95 60–98) | 30.0 % | 0 |
| tools | selection | hard | 10 | 8.0 % (0.8/10; IC95 2–14) | 10.0 % (1/10; IC95 2–40) | 40.0 % (4/10; IC95 17–69) | 8.0 % | 0 |
| tools | composition | easy | 10 | 20.0 % (2.0/10; IC95 5–35) | 30.0 % (3/10; IC95 11–60) | 60.0 % (6/10; IC95 31–83) | 20.0 % | 0 |
| tools | composition | medium | 10 | 4.0 % (0.4/10; IC95 0–9) | 10.0 % (1/10; IC95 2–40) | 20.0 % (2/10; IC95 6–51) | 4.0 % | 0 |
| tools | composition | hard | 10 | 0.0 % (0.0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | 0.0 % | 0 |
| visible | availability | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | availability | medium | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | availability | hard | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | selection | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | selection | medium | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | selection | hard | 10 | 92.0 % (9.2/10; IC95 83–100) | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | 92.0 % | 0 |
| visible | composition | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | composition | medium | 10 | 96.0 % (9.6/10; IC95 91–100) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 96.0 % | 0 |
| visible | composition | hard | 10 | 38.0 % (3.8/10; IC95 22–54) | 20.0 % (2/10; IC95 6–51) | 80.0 % (8/10; IC95 49–94) | 38.0 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@5 | Herramientas pass@5 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | easy | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | +0.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | hard | 100.0 % (10/10; IC95 72–100) | 80.0 % (8/10; IC95 49–94) | -20.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | medium | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) | -10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | easy | 100.0 % (10/10; IC95 72–100) | 30.0 % (3/10; IC95 11–60) | -70.0 pts | 100.0 % (10/10; IC95 72–100) | 60.0 % (6/10; IC95 31–83) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | hard | 20.0 % (2/10; IC95 6–51) | 0.0 % (0/10; IC95 0–28) | -20.0 pts | 80.0 % (8/10; IC95 49–94) | 0.0 % (0/10; IC95 0–28) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | medium | 90.0 % (9/10; IC95 60–98) | 10.0 % (1/10; IC95 2–40) | -80.0 pts | 100.0 % (10/10; IC95 72–100) | 20.0 % (2/10; IC95 6–51) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | easy | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) | -10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | hard | 80.0 % (8/10; IC95 49–94) | 10.0 % (1/10; IC95 2–40) | -70.0 pts | 100.0 % (10/10; IC95 72–100) | 40.0 % (4/10; IC95 17–69) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | medium | 100.0 % (10/10; IC95 72–100) | 30.0 % (3/10; IC95 11–60) | -70.0 pts | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) |

### Diagnóstico de herramientas (por muestra)

| Modelo | Familia | Nivel | Llamadas válidas | Argumentos correctos | Datos requeridos | Límite excedido | Correcta sin recompensa |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | easy | 98.0 % (49/50) | 98.0 % (49/50) | 100.0 % (50/50) | 6.0 % (3/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | medium | 96.0 % (48/50) | 96.0 % (48/50) | 96.0 % (48/50) | 4.0 % (2/50) | 2.0 % (1/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | hard | 92.0 % (46/50) | 92.0 % (46/50) | 92.0 % (46/50) | 2.0 % (1/50) | 4.0 % (2/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | easy | 100.0 % (50/50) | 96.0 % (48/50) | 100.0 % (50/50) | 6.0 % (3/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | medium | 56.0 % (28/50) | 54.0 % (27/50) | 52.0 % (26/50) | 22.0 % (11/50) | 4.0 % (2/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | hard | 66.0 % (33/50) | 66.0 % (33/50) | 28.0 % (14/50) | 38.0 % (19/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | easy | 98.0 % (49/50) | 98.0 % (49/50) | 98.0 % (49/50) | 78.0 % (39/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | medium | 100.0 % (50/50) | 100.0 % (50/50) | 100.0 % (50/50) | 92.0 % (46/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | hard | 62.0 % (31/50) | 62.0 % (31/50) | 62.0 % (31/50) | 60.0 % (30/50) | 2.0 % (1/50) |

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
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | hard | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | easy | primera_sucursal 30.0 % | supera | primera_sucursal_contada 60.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | medium | primera_sucursal 10.0 % | supera | primera_sucursal_contada 60.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | hard | primera_sucursal 10.0 % | no_distinguible | sucursal_azar_contada 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | easy | todo_atendido 10.0 % | supera | ignorar_reservas 10.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | medium | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | hard | todo_atendido 10.0 % | no_distinguible | ignorar_reservas 10.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | hard | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | easy | primera_sucursal 30.0 % | supera | primera_sucursal_contada 60.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | medium | primera_sucursal 10.0 % | supera | primera_sucursal_contada 60.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | hard | primera_sucursal 10.0 % | supera | sucursal_azar_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | easy | todo_atendido 10.0 % | supera | ignorar_reservas 10.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | medium | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | hard | todo_atendido 10.0 % | no_distinguible | ignorar_reservas 10.0 % | no_distinguible |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `ok` | 212 | 47.1 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `tool_limit_exceeded` | 154 | 34.2 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `wrong_value` | 55 | 12.2 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `no_answer_block` | 23 | 5.1 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | `missing_evidence` | 6 | 1.3 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | `ok` | 413 | 91.8 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | `wrong_value` | 37 | 8.2 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | 450 | 39.3 % (177/450) | 0.0 % (0/450) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | 450 | 0.0 % (0/450) | 0.0 % (0/450) |

### Fallos cortados por el tope de tokens

Una muestra cortada por `max_new_tokens` recibe 0 aunque el razonamiento fuera bien encaminado. Se separa para no confundir truncamiento con error de razonamiento. Porcentajes sobre todas las muestras.

| Modelo | Condición | Nivel | Muestras | Fallos | Cortados por tokens | Otros fallos |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | easy | 150 | 47 (31.3 %) | 0 (0.0 %) | 47 (31.3 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | medium | 150 | 88 (58.7 %) | 0 (0.0 %) | 88 (58.7 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | hard | 150 | 103 (68.7 %) | 29 (19.3 %) | 74 (49.3 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | total | 450 | 238 (52.9 %) | 29 (6.4 %) | 209 (46.4 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | easy | 150 | 0 (0.0 %) | 0 (0.0 %) | 0 (0.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | medium | 150 | 2 (1.3 %) | 0 (0.0 %) | 2 (1.3 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | hard | 150 | 35 (23.3 %) | 0 (0.0 %) | 35 (23.3 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | total | 450 | 37 (8.2 %) | 0 (0.0 %) | 37 (8.2 %) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

**10 de 18 celdas tienen un IC muy ancho.** Hacen falta más instancias antes de sacar conclusiones de ellas.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | medium | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | availability | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | easy | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | selection | hard | pass@1 cercano a 0 %, pero pass@k mayor | IC muy ancho, no concluir | no_distinguible | Señal escasa pero presente: candidata a SFT antes de RL |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | medium | Acierto intermedio sin ganancia apreciable | IC muy ancho, no concluir | no_distinguible | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | composition | hard | Éxito cercano a 0 % incluso con k intentos | tentativa | no_distinguible | Señal escasa: simplificar, SFT o reconsiderar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | availability | hard | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | selection | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | medium | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | composition | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |

### Entre condiciones

| Modelo | Familia | Nivel | Lectura | Certeza | Acción sugerida |
|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | easy | Ningún patrón de §6 entre condiciones | tentativa | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | hard | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | availability | medium | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | easy | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | hard | Mal en ambas condiciones | IC muy ancho, no concluir | Aislar operaciones y ajustar niveles |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | composition | medium | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | easy | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | hard | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | selection | medium | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |

## Costo

| Modelo | Condición | Muestras | Tokens nuevos por muestra | s por muestra | Horas (suma de `usage.seconds`) | Llegó al tope de tokens |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | tools | 450 | 2345 | 0.52 | 0.06 | 6.4 % (29/450) |
| `Qwen/Qwen3-1.7B+think+lora:sft_todo_grpo` | visible | 450 | 994 | 0.09 | 0.01 | 0.0 % (0/450) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 5 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 62 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
