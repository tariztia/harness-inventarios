# Informe del piloto

- Etapa: `eval_final`; split `eval`; semilla base 2026; 10 por celda; 5 muestras.
- Entorno: GPU NVIDIA H100 80GB HBM3; torch 2.14.0+cu130; transformers 5.22.2.
- Código: `b0de8f37f80e1e3f`; fecha 2026-12-08T21:06:34+00:00.
- Archivos leídos: 1. Rollouts válidos: 900.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | completo | 900/900 | 0.155 | — |

## Resultados por modelo, condición, familia y dificultad

pass@1 usa la muestra 0 de cada instancia. pass@5 cuenta las instancias con al menos un acierto entre las primeras 5 muestras. El IC95 es de Wilson sobre instancias. La tasa por muestra se da sin IC porque las muestras están correlacionadas.

### `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm`

| Condición | Familia | Nivel | n inst. | pass@1 | pass@5 | Tasa por muestra | Incompletas k=5 |
|---|---|---|---|---|---|---|---|
| tools | availability | easy | 10 | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 94.0 % | 0 |
| tools | availability | medium | 10 | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 94.0 % | 0 |
| tools | availability | hard | 10 | 50.0 % (5/10; IC95 24–76) | 100.0 % (10/10; IC95 72–100) | 60.0 % | 0 |
| tools | selection | easy | 10 | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 98.0 % | 0 |
| tools | selection | medium | 10 | 30.0 % (3/10; IC95 11–60) | 100.0 % (10/10; IC95 72–100) | 54.0 % | 0 |
| tools | selection | hard | 10 | 10.0 % (1/10; IC95 2–40) | 30.0 % (3/10; IC95 11–60) | 6.0 % | 0 |
| tools | composition | easy | 10 | 50.0 % (5/10; IC95 24–76) | 90.0 % (9/10; IC95 60–98) | 58.0 % | 0 |
| tools | composition | medium | 10 | 10.0 % (1/10; IC95 2–40) | 30.0 % (3/10; IC95 11–60) | 6.0 % | 0 |
| tools | composition | hard | 10 | 0.0 % (0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | 0.0 % | 0 |
| visible | availability | easy | 10 | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 92.0 % | 0 |
| visible | availability | medium | 10 | 70.0 % (7/10; IC95 40–89) | 100.0 % (10/10; IC95 72–100) | 82.0 % | 0 |
| visible | availability | hard | 10 | 50.0 % (5/10; IC95 24–76) | 100.0 % (10/10; IC95 72–100) | 62.0 % | 0 |
| visible | selection | easy | 10 | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 88.0 % | 0 |
| visible | selection | medium | 10 | 60.0 % (6/10; IC95 31–83) | 100.0 % (10/10; IC95 72–100) | 68.0 % | 0 |
| visible | selection | hard | 10 | 50.0 % (5/10; IC95 24–76) | 90.0 % (9/10; IC95 60–98) | 50.0 % | 0 |
| visible | composition | easy | 10 | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | 82.0 % | 0 |
| visible | composition | medium | 10 | 10.0 % (1/10; IC95 2–40) | 90.0 % (9/10; IC95 60–98) | 24.0 % | 0 |
| visible | composition | hard | 10 | 0.0 % (0/10; IC95 0–28) | 20.0 % (2/10; IC95 6–51) | 4.0 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@5 | Herramientas pass@5 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | availability | easy | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | +10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | availability | hard | 50.0 % (5/10; IC95 24–76) | 50.0 % (5/10; IC95 24–76) | +0.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | availability | medium | 70.0 % (7/10; IC95 40–89) | 100.0 % (10/10; IC95 72–100) | +30.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | composition | easy | 80.0 % (8/10; IC95 49–94) | 50.0 % (5/10; IC95 24–76) | -30.0 pts | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | composition | hard | 0.0 % (0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | +0.0 pts | 20.0 % (2/10; IC95 6–51) | 0.0 % (0/10; IC95 0–28) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | composition | medium | 10.0 % (1/10; IC95 2–40) | 10.0 % (1/10; IC95 2–40) | +0.0 pts | 90.0 % (9/10; IC95 60–98) | 30.0 % (3/10; IC95 11–60) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | selection | easy | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | +10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | selection | hard | 50.0 % (5/10; IC95 24–76) | 10.0 % (1/10; IC95 2–40) | -40.0 pts | 90.0 % (9/10; IC95 60–98) | 30.0 % (3/10; IC95 11–60) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | selection | medium | 60.0 % (6/10; IC95 31–83) | 30.0 % (3/10; IC95 11–60) | -30.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |

### Diagnóstico de herramientas (por muestra)

| Modelo | Familia | Nivel | Llamadas válidas | Argumentos correctos | Datos requeridos | Límite excedido | Correcta sin recompensa |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | availability | easy | 100.0 % (50/50) | 100.0 % (50/50) | 100.0 % (50/50) | 2.0 % (1/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | availability | medium | 100.0 % (50/50) | 100.0 % (50/50) | 100.0 % (50/50) | 0.0 % (0/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | availability | hard | 98.0 % (49/50) | 92.0 % (46/50) | 98.0 % (49/50) | 0.0 % (0/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | selection | easy | 100.0 % (50/50) | 100.0 % (50/50) | 98.0 % (49/50) | 0.0 % (0/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | selection | medium | 96.0 % (48/50) | 92.0 % (46/50) | 82.0 % (41/50) | 10.0 % (5/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | selection | hard | 96.0 % (48/50) | 94.0 % (47/50) | 18.0 % (9/50) | 38.0 % (19/50) | 2.0 % (1/50) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | composition | easy | 100.0 % (50/50) | 100.0 % (50/50) | 100.0 % (50/50) | 4.0 % (2/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | composition | medium | 82.0 % (41/50) | 82.0 % (41/50) | 58.0 % (29/50) | 22.0 % (11/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | composition | hard | 90.0 % (45/50) | 86.0 % (43/50) | 12.0 % (6/50) | 16.0 % (8/50) | 0.0 % (0/50) |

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
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | availability | hard | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | selection | easy | primera_sucursal 0.0 % | supera | primera_sucursal_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | selection | medium | primera_sucursal 0.0 % | supera | primera_sucursal_contada 20.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | selection | hard | primera_sucursal 10.0 % | no_distinguible | sucursal_azar_contada 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | composition | easy | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | composition | medium | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | composition | hard | todo_atendido 30.0 % | por_debajo | ignorar_reservas 30.0 % | por_debajo |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | availability | medium | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | availability | hard | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | selection | easy | primera_sucursal 0.0 % | supera | primera_sucursal_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | selection | medium | primera_sucursal 0.0 % | supera | primera_sucursal_contada 20.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | selection | hard | primera_sucursal 10.0 % | supera | sucursal_azar_contada 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | composition | easy | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | composition | medium | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | composition | hard | todo_atendido 30.0 % | por_debajo | ignorar_reservas 30.0 % | por_debajo |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | `ok` | 235 | 52.2 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | `wrong_value` | 149 | 33.1 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | `tool_limit_exceeded` | 46 | 10.2 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | `no_answer_block` | 17 | 3.8 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | `invalid_value` | 2 | 0.4 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | `missing_evidence` | 1 | 0.2 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | `ok` | 276 | 61.3 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | `wrong_value` | 159 | 35.3 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | `no_answer_block` | 11 | 2.4 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | `invalid_value` | 2 | 0.4 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | `multiple_answer_blocks` | 1 | 0.2 % |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | `ambiguous_value` | 1 | 0.2 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | 450 | 14.4 % (65/450) | 0.0 % (0/450) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | 450 | 3.3 % (15/450) | 0.0 % (0/450) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

**14 de 18 celdas tienen un IC muy ancho.** Hacen falta más instancias antes de sacar conclusiones de ellas.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | availability | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | availability | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | selection | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | selection | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | selection | hard | pass@1 cercano a 0 %, pero pass@k mayor | IC muy ancho, no concluir | no_distinguible | Señal escasa pero presente: candidata a SFT antes de RL |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | composition | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | composition | medium | pass@1 cercano a 0 %, pero pass@k mayor | IC muy ancho, no concluir | no_distinguible | Señal escasa pero presente: candidata a SFT antes de RL |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | composition | hard | Éxito cercano a 0 % incluso con k intentos | tentativa | por_debajo | Señal escasa: simplificar, SFT o reconsiderar |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | availability | easy | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | availability | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | availability | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | selection | easy | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | selection | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | selection | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | composition | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | composition | medium | pass@1 cercano a 0 %, pero pass@k mayor | IC muy ancho, no concluir | no_distinguible | Señal escasa pero presente: candidata a SFT antes de RL |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | composition | hard | pass@1 cercano a 0 %, pero pass@k mayor | IC muy ancho, no concluir | por_debajo | Señal escasa pero presente: candidata a SFT antes de RL |

### Entre condiciones

| Modelo | Familia | Nivel | Lectura | Certeza | Acción sugerida |
|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | availability | easy | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | availability | hard | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | availability | medium | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | composition | easy | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | composition | hard | Mal en ambas condiciones | firme | Aislar operaciones y ajustar niveles |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | composition | medium | Mal en ambas condiciones | IC muy ancho, no concluir | Aislar operaciones y ajustar niveles |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | selection | easy | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | selection | hard | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | selection | medium | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |

## Costo

| Modelo | Condición | Muestras | Tokens nuevos por muestra | s por muestra | Horas (suma de `usage.seconds`) | Llegó al tope de tokens |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | tools | 450 | 1442 | 0.20 | 0.02 | 0.9 % (4/450) |
| `Qwen/Qwen3-1.7B+think+lora:grpo_base_vllm` | visible | 450 | 1080 | 0.11 | 0.01 | 2.7 % (12/450) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 5 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 93 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
