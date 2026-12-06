# Informe del piloto

- Etapa: `eval_final`; split `eval`; semilla base 2026; 10 por celda; 5 muestras.
- Entorno: GPU NVIDIA H100 80GB HBM3; torch 2.14.0+cu130; transformers 5.22.2.
- Código: `e666dea83780d165`; fecha 2026-12-06T03:13:53+00:00.
- Archivos leídos: 1. Rollouts válidos: 900.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | completo | 900/900 | 0.197 | — |

## Resultados por modelo, condición, familia y dificultad

**pass@1 (todas las muestras)** es el estimador insesgado: los aciertos de cada instancia divididos por sus muestras, promediados sobre instancias (Chen et al., 2021). Es la cifra principal: usa todas las muestras y varía menos entre corridas. Su IC95 es normal sobre instancias. **pass@1 (muestra 0)** usa solo la primera muestra, con IC de Wilson; se conserva para comparar con corridas anteriores. pass@5 cuenta las instancias con al menos un acierto entre las primeras 5 muestras (IC de Wilson).

### `Qwen/Qwen3-1.7B+think`

| Condición | Familia | Nivel | n inst. | pass@1 (todas las muestras) | pass@1 (muestra 0) | pass@5 | Tasa por muestra | Incompletas k=5 |
|---|---|---|---|---|---|---|---|---|
| tools | availability | easy | 10 | 94.0 % (9.4/10; IC95 88–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 94.0 % | 0 |
| tools | availability | medium | 10 | 80.0 % (8.0/10; IC95 65–95) | 70.0 % (7/10; IC95 40–89) | 100.0 % (10/10; IC95 72–100) | 80.0 % | 0 |
| tools | availability | hard | 10 | 54.0 % (5.4/10; IC95 37–71) | 60.0 % (6/10; IC95 31–83) | 100.0 % (10/10; IC95 72–100) | 54.0 % | 0 |
| tools | selection | easy | 10 | 98.0 % (9.8/10; IC95 94–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 98.0 % | 0 |
| tools | selection | medium | 10 | 50.0 % (5.0/10; IC95 41–59) | 60.0 % (6/10; IC95 31–83) | 100.0 % (10/10; IC95 72–100) | 50.0 % | 0 |
| tools | selection | hard | 10 | 8.0 % (0.8/10; IC95 0–17) | 20.0 % (2/10; IC95 6–51) | 30.0 % (3/10; IC95 11–60) | 8.0 % | 0 |
| tools | composition | easy | 10 | 44.0 % (4.4/10; IC95 27–61) | 50.0 % (5/10; IC95 24–76) | 90.0 % (9/10; IC95 60–98) | 44.0 % | 0 |
| tools | composition | medium | 10 | 6.0 % (0.6/10; IC95 0–14) | 0.0 % (0/10; IC95 0–28) | 20.0 % (2/10; IC95 6–51) | 6.0 % | 0 |
| tools | composition | hard | 10 | 0.0 % (0.0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | 0.0 % (0/10; IC95 0–28) | 0.0 % | 0 |
| visible | availability | easy | 10 | 86.0 % (8.6/10; IC95 76–96) | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | 86.0 % | 0 |
| visible | availability | medium | 10 | 92.0 % (9.2/10; IC95 83–100) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 92.0 % | 0 |
| visible | availability | hard | 10 | 66.0 % (6.6/10; IC95 49–83) | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | 66.0 % | 0 |
| visible | selection | easy | 10 | 90.0 % (9.0/10; IC95 74–100) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 90.0 % | 0 |
| visible | selection | medium | 10 | 84.0 % (8.4/10; IC95 74–94) | 70.0 % (7/10; IC95 40–89) | 100.0 % (10/10; IC95 72–100) | 84.0 % | 0 |
| visible | selection | hard | 10 | 60.0 % (6.0/10; IC95 47–73) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 60.0 % | 0 |
| visible | composition | easy | 10 | 78.0 % (7.8/10; IC95 64–92) | 60.0 % (6/10; IC95 31–83) | 100.0 % (10/10; IC95 72–100) | 78.0 % | 0 |
| visible | composition | medium | 10 | 32.0 % (3.2/10; IC95 20–44) | 40.0 % (4/10; IC95 17–69) | 80.0 % (8/10; IC95 49–94) | 32.0 % | 0 |
| visible | composition | hard | 10 | 2.0 % (0.2/10; IC95 0–6) | 10.0 % (1/10; IC95 2–40) | 10.0 % (1/10; IC95 2–40) | 2.0 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@5 | Herramientas pass@5 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | availability | easy | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | +20.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think` | availability | hard | 80.0 % (8/10; IC95 49–94) | 60.0 % (6/10; IC95 31–83) | -20.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think` | availability | medium | 90.0 % (9/10; IC95 60–98) | 70.0 % (7/10; IC95 40–89) | -20.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think` | composition | easy | 60.0 % (6/10; IC95 31–83) | 50.0 % (5/10; IC95 24–76) | -10.0 pts | 100.0 % (10/10; IC95 72–100) | 90.0 % (9/10; IC95 60–98) |
| `Qwen/Qwen3-1.7B+think` | composition | hard | 10.0 % (1/10; IC95 2–40) | 0.0 % (0/10; IC95 0–28) | -10.0 pts | 10.0 % (1/10; IC95 2–40) | 0.0 % (0/10; IC95 0–28) |
| `Qwen/Qwen3-1.7B+think` | composition | medium | 40.0 % (4/10; IC95 17–69) | 0.0 % (0/10; IC95 0–28) | -40.0 pts | 80.0 % (8/10; IC95 49–94) | 20.0 % (2/10; IC95 6–51) |
| `Qwen/Qwen3-1.7B+think` | selection | easy | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | +10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |
| `Qwen/Qwen3-1.7B+think` | selection | hard | 90.0 % (9/10; IC95 60–98) | 20.0 % (2/10; IC95 6–51) | -70.0 pts | 100.0 % (10/10; IC95 72–100) | 30.0 % (3/10; IC95 11–60) |
| `Qwen/Qwen3-1.7B+think` | selection | medium | 70.0 % (7/10; IC95 40–89) | 60.0 % (6/10; IC95 31–83) | -10.0 pts | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) |

### Diagnóstico de herramientas (por muestra)

| Modelo | Familia | Nivel | Llamadas válidas | Argumentos correctos | Datos requeridos | Límite excedido | Correcta sin recompensa |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | availability | easy | 100.0 % (50/50) | 100.0 % (50/50) | 100.0 % (50/50) | 0.0 % (0/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think` | availability | medium | 98.0 % (49/50) | 98.0 % (49/50) | 98.0 % (49/50) | 0.0 % (0/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think` | availability | hard | 98.0 % (49/50) | 98.0 % (49/50) | 98.0 % (49/50) | 0.0 % (0/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think` | selection | easy | 100.0 % (50/50) | 100.0 % (50/50) | 100.0 % (50/50) | 2.0 % (1/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think` | selection | medium | 96.0 % (48/50) | 92.0 % (46/50) | 74.0 % (37/50) | 8.0 % (4/50) | 4.0 % (2/50) |
| `Qwen/Qwen3-1.7B+think` | selection | hard | 96.0 % (48/50) | 92.0 % (46/50) | 16.0 % (8/50) | 36.0 % (18/50) | 4.0 % (2/50) |
| `Qwen/Qwen3-1.7B+think` | composition | easy | 96.0 % (48/50) | 96.0 % (48/50) | 96.0 % (48/50) | 8.0 % (4/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think` | composition | medium | 88.0 % (44/50) | 88.0 % (44/50) | 58.0 % (29/50) | 22.0 % (11/50) | 0.0 % (0/50) |
| `Qwen/Qwen3-1.7B+think` | composition | hard | 88.0 % (44/50) | 88.0 % (44/50) | 24.0 % (12/50) | 24.0 % (12/50) | 0.0 % (0/50) |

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
| `Qwen/Qwen3-1.7B+think` | tools | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | availability | medium | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | tools | availability | hard | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | tools | selection | easy | primera_sucursal 0.0 % | supera | primera_sucursal_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | selection | medium | primera_sucursal 0.0 % | supera | primera_sucursal_contada 20.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | selection | hard | primera_sucursal 10.0 % | no_distinguible | sucursal_azar_contada 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | tools | composition | easy | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | tools | composition | medium | todo_atendido 30.0 % | por_debajo | ignorar_reservas 30.0 % | por_debajo |
| `Qwen/Qwen3-1.7B+think` | tools | composition | hard | todo_atendido 30.0 % | por_debajo | ignorar_reservas 30.0 % | por_debajo |
| `Qwen/Qwen3-1.7B+think` | visible | availability | easy | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | visible | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | availability | hard | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | visible | selection | easy | primera_sucursal 0.0 % | supera | primera_sucursal_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | selection | medium | primera_sucursal 0.0 % | supera | primera_sucursal_contada 20.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | selection | hard | primera_sucursal 10.0 % | supera | sucursal_azar_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | composition | easy | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | composition | medium | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | visible | composition | hard | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | `ok` | 217 | 48.2 % |
| `Qwen/Qwen3-1.7B+think` | tools | `wrong_value` | 151 | 33.6 % |
| `Qwen/Qwen3-1.7B+think` | tools | `tool_limit_exceeded` | 50 | 11.1 % |
| `Qwen/Qwen3-1.7B+think` | tools | `no_answer_block` | 25 | 5.6 % |
| `Qwen/Qwen3-1.7B+think` | tools | `missing_evidence` | 4 | 0.9 % |
| `Qwen/Qwen3-1.7B+think` | tools | `invalid_value` | 3 | 0.7 % |
| `Qwen/Qwen3-1.7B+think` | visible | `ok` | 295 | 65.6 % |
| `Qwen/Qwen3-1.7B+think` | visible | `wrong_value` | 125 | 27.8 % |
| `Qwen/Qwen3-1.7B+think` | visible | `no_answer_block` | 22 | 4.9 % |
| `Qwen/Qwen3-1.7B+think` | visible | `ambiguous_value` | 4 | 0.9 % |
| `Qwen/Qwen3-1.7B+think` | visible | `invalid_value` | 3 | 0.7 % |
| `Qwen/Qwen3-1.7B+think` | visible | `multiple_answer_blocks` | 1 | 0.2 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | 450 | 17.3 % (78/450) | 0.0 % (0/450) |
| `Qwen/Qwen3-1.7B+think` | visible | 450 | 6.7 % (30/450) | 0.0 % (0/450) |

### Fallos cortados por el tope de tokens

Una muestra cortada por `max_new_tokens` recibe 0 aunque el razonamiento fuera bien encaminado. Se separa para no confundir truncamiento con error de razonamiento. Porcentajes sobre todas las muestras.

| Modelo | Condición | Nivel | Muestras | Fallos | Cortados por tokens | Otros fallos |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | easy | 150 | 32 (21.3 %) | 0 (0.0 %) | 32 (21.3 %) |
| `Qwen/Qwen3-1.7B+think` | tools | medium | 150 | 82 (54.7 %) | 1 (0.7 %) | 81 (54.0 %) |
| `Qwen/Qwen3-1.7B+think` | tools | hard | 150 | 119 (79.3 %) | 5 (3.3 %) | 114 (76.0 %) |
| `Qwen/Qwen3-1.7B+think` | tools | total | 450 | 233 (51.8 %) | 6 (1.3 %) | 227 (50.4 %) |
| `Qwen/Qwen3-1.7B+think` | visible | easy | 150 | 23 (15.3 %) | 0 (0.0 %) | 23 (15.3 %) |
| `Qwen/Qwen3-1.7B+think` | visible | medium | 150 | 46 (30.7 %) | 2 (1.3 %) | 44 (29.3 %) |
| `Qwen/Qwen3-1.7B+think` | visible | hard | 150 | 86 (57.3 %) | 20 (13.3 %) | 66 (44.0 %) |
| `Qwen/Qwen3-1.7B+think` | visible | total | 450 | 155 (34.4 %) | 22 (4.9 %) | 133 (29.6 %) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

**15 de 18 celdas tienen un IC muy ancho.** Hacen falta más instancias antes de sacar conclusiones de ellas.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | tools | availability | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | availability | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | selection | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | tools | selection | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | selection | hard | Acierto intermedio sin ganancia apreciable | IC muy ancho, no concluir | no_distinguible | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think` | tools | composition | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | composition | medium | pass@1 cercano a 0 %, pero pass@k mayor | IC muy ancho, no concluir | por_debajo | Señal escasa pero presente: candidata a SFT antes de RL |
| `Qwen/Qwen3-1.7B+think` | tools | composition | hard | Éxito cercano a 0 % incluso con k intentos | tentativa | por_debajo | Señal escasa: simplificar, SFT o reconsiderar |
| `Qwen/Qwen3-1.7B+think` | visible | availability | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | availability | medium | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | visible | availability | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | selection | easy | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | visible | selection | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | selection | hard | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | visible | composition | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | composition | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | composition | hard | Éxito cercano a 0 % incluso con k intentos | IC muy ancho, no concluir | no_distinguible | Señal escasa: simplificar, SFT o reconsiderar |

### Entre condiciones

| Modelo | Familia | Nivel | Lectura | Certeza | Acción sugerida |
|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | availability | easy | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think` | availability | hard | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think` | availability | medium | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think` | composition | easy | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think` | composition | hard | Mal en ambas condiciones | IC muy ancho, no concluir | Aislar operaciones y ajustar niveles |
| `Qwen/Qwen3-1.7B+think` | composition | medium | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think` | selection | easy | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |
| `Qwen/Qwen3-1.7B+think` | selection | hard | Bien con datos visibles, mal con herramientas | IC muy ancho, no concluir | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think` | selection | medium | Ningún patrón de §6 entre condiciones | IC muy ancho, no concluir | — |

## Costo

| Modelo | Condición | Muestras | Tokens nuevos por muestra | s por muestra | Horas (suma de `usage.seconds`) | Llegó al tope de tokens |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | 450 | 1793 | 0.26 | 0.03 | 1.3 % (6/450) |
| `Qwen/Qwen3-1.7B+think` | visible | 450 | 1401 | 0.13 | 0.02 | 4.9 % (22/450) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 5 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 101 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
