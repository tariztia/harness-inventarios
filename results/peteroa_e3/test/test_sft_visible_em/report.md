# Informe del piloto

- Etapa: `test_final`; split `test`; semilla base 2026; 10 por celda; 5 muestras.
- Entorno: GPU NVIDIA H100 80GB HBM3; torch 2.14.0+cu130; transformers 5.22.2.
- Código: `e666dea83780d165`; fecha 2026-12-07T03:01:56+00:00.
- Archivos leídos: 1. Rollouts válidos: 900.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | completo | 900/900 | 9.566 | — |

## Resultados por modelo, condición, familia y dificultad

**pass@1 (todas las muestras)** es el estimador insesgado: los aciertos de cada instancia divididos por sus muestras, promediados sobre instancias (Chen et al., 2021). Es la cifra principal: usa todas las muestras y varía menos entre corridas. Su IC95 es normal sobre instancias. **pass@1 (muestra 0)** usa solo la primera muestra, con IC de Wilson; se conserva para comparar con corridas anteriores. pass@5 cuenta las instancias con al menos un acierto entre las primeras 5 muestras (IC de Wilson).

### `Qwen/Qwen3-1.7B+think+lora:sft_visible_em`

| Condición | Familia | Nivel | n inst. | pass@1 (todas las muestras) | pass@1 (muestra 0) | pass@5 | Tasa por muestra | Incompletas k=5 |
|---|---|---|---|---|---|---|---|---|
| tools | availability | easy | 10 | 98.0 % (9.8/10; IC95 94–100) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 98.0 % | 0 |
| tools | availability | medium | 10 | 96.0 % (9.6/10; IC95 91–100) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 96.0 % | 0 |
| tools | availability | hard | 10 | 74.0 % (7.4/10; IC95 60–88) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 74.0 % | 0 |
| tools | selection | easy | 10 | 78.0 % (7.8/10; IC95 64–92) | 70.0 % (7/10; IC95 40–89) | 100.0 % (10/10; IC95 72–100) | 78.0 % | 0 |
| tools | selection | medium | 10 | 40.0 % (4.0/10; IC95 25–55) | 50.0 % (5/10; IC95 24–76) | 100.0 % (10/10; IC95 72–100) | 40.0 % | 0 |
| tools | selection | hard | 10 | 4.0 % (0.4/10; IC95 0–9) | 0.0 % (0/10; IC95 0–28) | 20.0 % (2/10; IC95 6–51) | 4.0 % | 0 |
| tools | composition | easy | 10 | 46.0 % (4.6/10; IC95 29–63) | 50.0 % (5/10; IC95 24–76) | 90.0 % (9/10; IC95 60–98) | 46.0 % | 0 |
| tools | composition | medium | 10 | 10.0 % (1.0/10; IC95 1–19) | 0.0 % (0/10; IC95 0–28) | 40.0 % (4/10; IC95 17–69) | 10.0 % | 0 |
| tools | composition | hard | 10 | 0.0 % (0.0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | 0.0 % | 0 |
| visible | availability | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | availability | medium | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | availability | hard | 10 | 94.0 % (9.4/10; IC95 88–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 94.0 % | 0 |
| visible | selection | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | selection | medium | 10 | 98.0 % (9.8/10; IC95 94–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 98.0 % | 0 |
| visible | selection | hard | 10 | 88.0 % (8.8/10; IC95 78–98) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 88.0 % | 0 |
| visible | composition | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | composition | medium | 10 | 84.0 % (8.4/10; IC95 71–97) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 84.0 % | 0 |
| visible | composition | hard | 10 | 2.0 % (0.2/10; IC95 0–6) | 0.0 % (0/10; IC95 0–28) | 10.0 % (1/10; IC95 2–40) | 2.0 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@5 | Herramientas pass@5 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | availability | easy | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) | -10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | availability | hard | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) | -10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | availability | medium | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) | -10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | composition | easy | 100.0 % (10/10; IC95 72–100) | 50.0 % (5/10; IC95 24–76) | -50.0 pts | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | composition | hard | 0.0 % (0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | +0.0 pts | 10.0 % (1/10; IC95 2–40) | 0.0 % (0/10; IC95 0–28) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | composition | medium | 100.0 % (10/10; IC95 72–100) | 0.0 % (0/10; IC95 0–28) | -100.0 pts | 100.0 % (10/10; IC95 72–100) | 40.0 % (4/10; IC95 17–69) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | selection | easy | 100.0 % (10/10; IC95 72–100) | 70.0 % (7/10; IC95 40–89) | -30.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | selection | hard | 90.0 % (9/10; IC95 60–98) | 0.0 % (0/10; IC95 0–28) | -90.0 pts | 100.0 % (10/10; IC95 72–100) | 20.0 % (2/10; IC95 6–51) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | selection | medium | 100.0 % (10/10; IC95 72–100) | 50.0 % (5/10; IC95 24–76) | -50.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |

### Diagnóstico de herramientas (por muestra)

| Modelo | Familia | Nivel | Llamadas válidas | Argumentos correctos | Datos requeridos | Límite excedido | Correcta sin recompensa |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | availability | easy | 98.0 % (49/50) | 98.0 % (49/50) | 100.0 % (50/50) | 2.0 % (1/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | availability | medium | 96.0 % (48/50) | 96.0 % (48/50) | 96.0 % (48/50) | 0.0 % (0/50) | 2.0 % (1/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | availability | hard | 76.0 % (38/50) | 76.0 % (38/50) | 76.0 % (38/50) | 0.0 % (0/50) | 6.0 % (3/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | selection | easy | 84.0 % (42/50) | 84.0 % (42/50) | 84.0 % (42/50) | 4.0 % (2/50) | 6.0 % (3/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | selection | medium | 50.0 % (25/50) | 50.0 % (25/50) | 48.0 % (24/50) | 4.0 % (2/50) | 6.0 % (3/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | selection | hard | 66.0 % (33/50) | 66.0 % (33/50) | 8.0 % (4/50) | 10.0 % (5/50) | 6.0 % (3/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | composition | easy | 92.0 % (46/50) | 92.0 % (46/50) | 96.0 % (48/50) | 50.0 % (25/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | composition | medium | 88.0 % (44/50) | 88.0 % (44/50) | 84.0 % (42/50) | 74.0 % (37/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | composition | hard | 60.0 % (30/50) | 58.0 % (29/50) | 28.0 % (14/50) | 48.0 % (24/50) | 2.0 % (1/50) |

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
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | availability | hard | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | selection | easy | primera_sucursal 30.0 % | supera | primera_sucursal_contada 60.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | selection | medium | primera_sucursal 10.0 % | supera | primera_sucursal_contada 60.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | selection | hard | primera_sucursal 10.0 % | no_distinguible | sucursal_azar_contada 30.0 % | por_debajo |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | composition | easy | todo_atendido 10.0 % | supera | ignorar_reservas 10.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | composition | medium | todo_atendido 30.0 % | por_debajo | ignorar_reservas 30.0 % | por_debajo |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | composition | hard | todo_atendido 10.0 % | no_distinguible | ignorar_reservas 10.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | availability | hard | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | selection | easy | primera_sucursal 30.0 % | supera | primera_sucursal_contada 60.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | selection | medium | primera_sucursal 10.0 % | supera | primera_sucursal_contada 60.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | selection | hard | primera_sucursal 10.0 % | supera | sucursal_azar_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | composition | easy | todo_atendido 10.0 % | supera | ignorar_reservas 10.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | composition | medium | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | composition | hard | todo_atendido 10.0 % | no_distinguible | ignorar_reservas 10.0 % | no_distinguible |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | `ok` | 223 | 49.6 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | `wrong_value` | 97 | 21.6 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | `tool_limit_exceeded` | 96 | 21.3 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | `no_answer_block` | 20 | 4.4 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | `missing_evidence` | 14 | 3.1 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | `ok` | 383 | 85.1 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | `wrong_value` | 62 | 13.8 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | `no_answer_block` | 4 | 0.9 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | `ambiguous_value` | 1 | 0.2 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | 450 | 25.8 % (116/450) | 0.0 % (0/450) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | 450 | 1.1 % (5/450) | 0.0 % (0/450) |

### Fallos cortados por el tope de tokens

Una muestra cortada por `max_new_tokens` recibe 0 aunque el razonamiento fuera bien encaminado. Se separa para no confundir truncamiento con error de razonamiento. Porcentajes sobre todas las muestras.

| Modelo | Condición | Nivel | Muestras | Fallos | Cortados por tokens | Otros fallos |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | easy | 150 | 39 (26.0 %) | 0 (0.0 %) | 39 (26.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | medium | 150 | 77 (51.3 %) | 1 (0.7 %) | 76 (50.7 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | hard | 150 | 111 (74.0 %) | 21 (14.0 %) | 90 (60.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | total | 450 | 227 (50.4 %) | 22 (4.9 %) | 205 (45.6 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | easy | 150 | 0 (0.0 %) | 0 (0.0 %) | 0 (0.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | medium | 150 | 9 (6.0 %) | 0 (0.0 %) | 9 (6.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | hard | 150 | 58 (38.7 %) | 4 (2.7 %) | 54 (36.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | total | 450 | 67 (14.9 %) | 4 (0.9 %) | 63 (14.0 %) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

**10 de 18 celdas tienen un IC muy ancho.** Hacen falta más instancias antes de sacar conclusiones de ellas.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | availability | easy | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | availability | medium | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | availability | hard | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | selection | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | selection | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | selection | hard | pass@1 cercano a 0 %, pero pass@k mayor | IC muy ancho, no concluir | no_distinguible | Señal escasa pero presente: candidata a SFT antes de RL |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | composition | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | composition | medium | pass@1 cercano a 0 %, pero pass@k mayor | IC muy ancho, no concluir | por_debajo | Señal escasa pero presente: candidata a SFT antes de RL |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | composition | hard | Éxito cercano a 0 % incluso con k intentos | tentativa | no_distinguible | Señal escasa: simplificar, SFT o reconsiderar |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | availability | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | availability | hard | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | selection | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | selection | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | selection | hard | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | composition | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | composition | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | composition | hard | Éxito cercano a 0 % incluso con k intentos | IC muy ancho, no concluir | no_distinguible | Señal escasa: simplificar, SFT o reconsiderar |

### Entre condiciones

| Modelo | Familia | Nivel | Lectura | Certeza | Acción sugerida |
|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | availability | easy | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | availability | hard | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | availability | medium | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | composition | easy | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | composition | hard | Mal en ambas condiciones | firme | Aislar operaciones y ajustar niveles |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | composition | medium | Bien con datos visibles, mal con herramientas | firme | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | selection | easy | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | selection | hard | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | selection | medium | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |

## Costo

| Modelo | Condición | Muestras | Tokens nuevos por muestra | s por muestra | Horas (suma de `usage.seconds`) | Llegó al tope de tokens |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | tools | 450 | 2246 | 0.63 | 0.08 | 4.9 % (22/450) |
| `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` | visible | 450 | 1048 | 0.10 | 0.01 | 0.9 % (4/450) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 5 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 77 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
