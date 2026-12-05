# Informe del piloto

- Etapa: `trazas`; split `train`; semilla base 2026; 130 por celda; 2 muestras.
- Entorno: GPU Tesla T4; torch 2.14.0+cu130; transformers 5.20.2.
- Código: `54653974271346ff`; fecha 2026-12-05T03:54:05+00:00.
- Archivos leídos: 1. Rollouts válidos: 2340.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | completo | 2340/2340 | 14.129 | — |

## Resultados por modelo, condición, familia y dificultad

pass@1 usa la muestra 0 de cada instancia. pass@2 cuenta las instancias con al menos un acierto entre las primeras 2 muestras. El IC95 es de Wilson sobre instancias. La tasa por muestra se da sin IC porque las muestras están correlacionadas.

**Esta corrida tiene 2 muestras por instancia, así que aquí no existe pass@5.** pass@2 no es comparable con pass@5.

### `Qwen/Qwen3-1.7B+think`

| Condición | Familia | Nivel | n inst. | pass@1 | pass@2 | Tasa por muestra | Incompletas k=2 |
|---|---|---|---|---|---|---|---|
| tools | availability | easy | 130 | 89.2 % (116/130; IC95 83–93) | 98.5 % (128/130; IC95 95–100) | 88.8 % | 0 |
| tools | availability | medium | 130 | 73.8 % (96/130; IC95 66–81) | 87.7 % (114/130; IC95 81–92) | 70.0 % | 0 |
| tools | availability | hard | 130 | 50.0 % (65/130; IC95 42–58) | 73.1 % (95/130; IC95 65–80) | 50.4 % | 0 |
| tools | selection | easy | 130 | 90.8 % (118/130; IC95 85–95) | 98.5 % (128/130; IC95 95–100) | 90.4 % | 0 |
| tools | selection | medium | 130 | 64.6 % (84/130; IC95 56–72) | 83.1 % (108/130; IC95 76–89) | 59.2 % | 0 |
| tools | selection | hard | 130 | 6.9 % (9/130; IC95 4–13) | 12.3 % (16/130; IC95 8–19) | 6.2 % | 0 |
| tools | composition | easy | 130 | 33.1 % (43/130; IC95 26–42) | 63.8 % (83/130; IC95 55–72) | 40.4 % | 0 |
| tools | composition | medium | 130 | 4.6 % (6/130; IC95 2–10) | 8.5 % (11/130; IC95 5–15) | 4.6 % | 0 |
| tools | composition | hard | 130 | 0.0 % (0/130; IC95 0–3) | 0.0 % (0/130; IC95 0–3) | 0.0 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@2 | Herramientas pass@2 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | availability | easy | ausente | 89.2 % (116/130; IC95 83–93) | n/d | — | 98.5 % (128/130; IC95 95–100) |
| `Qwen/Qwen3-1.7B+think` | availability | hard | ausente | 50.0 % (65/130; IC95 42–58) | n/d | — | 73.1 % (95/130; IC95 65–80) |
| `Qwen/Qwen3-1.7B+think` | availability | medium | ausente | 73.8 % (96/130; IC95 66–81) | n/d | — | 87.7 % (114/130; IC95 81–92) |
| `Qwen/Qwen3-1.7B+think` | composition | easy | ausente | 33.1 % (43/130; IC95 26–42) | n/d | — | 63.8 % (83/130; IC95 55–72) |
| `Qwen/Qwen3-1.7B+think` | composition | hard | ausente | 0.0 % (0/130; IC95 0–3) | n/d | — | 0.0 % (0/130; IC95 0–3) |
| `Qwen/Qwen3-1.7B+think` | composition | medium | ausente | 4.6 % (6/130; IC95 2–10) | n/d | — | 8.5 % (11/130; IC95 5–15) |
| `Qwen/Qwen3-1.7B+think` | selection | easy | ausente | 90.8 % (118/130; IC95 85–95) | n/d | — | 98.5 % (128/130; IC95 95–100) |
| `Qwen/Qwen3-1.7B+think` | selection | hard | ausente | 6.9 % (9/130; IC95 4–13) | n/d | — | 12.3 % (16/130; IC95 8–19) |
| `Qwen/Qwen3-1.7B+think` | selection | medium | ausente | 64.6 % (84/130; IC95 56–72) | n/d | — | 83.1 % (108/130; IC95 76–89) |

### Diagnóstico de herramientas (por muestra)

| Modelo | Familia | Nivel | Llamadas válidas | Argumentos correctos | Datos requeridos | Límite excedido | Correcta sin recompensa |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | availability | easy | 100.0 % (260/260) | 100.0 % (260/260) | 100.0 % (260/260) | 3.1 % (8/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-1.7B+think` | availability | medium | 99.2 % (258/260) | 99.2 % (258/260) | 99.2 % (258/260) | 0.0 % (0/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-1.7B+think` | availability | hard | 94.6 % (246/260) | 94.2 % (245/260) | 93.8 % (244/260) | 0.4 % (1/260) | 1.5 % (4/260) |
| `Qwen/Qwen3-1.7B+think` | selection | easy | 100.0 % (260/260) | 98.8 % (257/260) | 98.8 % (257/260) | 0.8 % (2/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-1.7B+think` | selection | medium | 92.3 % (240/260) | 88.8 % (231/260) | 78.5 % (204/260) | 7.7 % (20/260) | 1.5 % (4/260) |
| `Qwen/Qwen3-1.7B+think` | selection | hard | 90.8 % (236/260) | 85.4 % (222/260) | 12.7 % (33/260) | 35.4 % (92/260) | 2.7 % (7/260) |
| `Qwen/Qwen3-1.7B+think` | composition | easy | 94.6 % (246/260) | 94.6 % (246/260) | 95.8 % (249/260) | 14.6 % (38/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-1.7B+think` | composition | medium | 92.3 % (240/260) | 92.3 % (240/260) | 82.3 % (214/260) | 28.1 % (73/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-1.7B+think` | composition | hard | 85.8 % (223/260) | 84.6 % (220/260) | 12.3 % (32/260) | 20.4 % (53/260) | 0.0 % (0/260) |

`Correcta sin recompensa` cuenta respuestas finales correctas que no recibieron recompensa, por ejemplo sin haber obtenido los datos: una señal de adivinación.

## Comparación con líneas base

Cada regla se evalúa con `verify_final_text` sobre las mismas instancias que los rollouts. Las triviales y de azar no leen el inventario. Las marcadas como `error_razonable` o azar contado sí lo leen: son errores plausibles, no azar. El control usa `expected` y solo valida el formato; no se compara con los modelos. Las reglas miden solo el texto final; en `tools` el modelo necesita además evidencia.

| Regla | Clase | avail/easy | avail/medium | avail/hard | selec/easy | selec/medium | selec/hard | compo/easy | compo/medium | compo/hard |
|---|---|---|---|---|---|---|---|---|---|---|
| `control_expected` | control | 130/130 | 130/130 | 130/130 | 130/130 | 130/130 | 130/130 | 130/130 | 130/130 | 130/130 |
| `ignorar_reservas` | error_razonable | 65/130 | 65/130 | 65/130 | 14/130 | 12/130 | 9/130 | 17/130 | 16/130 | 22/130 |
| `no_descontar_stock` | error_razonable | — | — | — | — | — | — | 17/130 | 16/130 | 22/130 |
| `nunca_alcanza` | trivial | 4/130 | 0/130 | 0/130 | — | — | — | — | — | — |
| `primera_sucursal` | trivial | — | — | — | 13/130 | 10/130 | 9/130 | — | — | — |
| `primera_sucursal_contada` | error_razonable | — | — | — | 51/130 | 37/130 | 35/130 | — | — | — |
| `siempre_alcanza` | trivial | 65/130 | 65/130 | 65/130 | — | — | — | — | — | — |
| `sucursal_azar` | azar | — | — | — | 13/130 | 9/130 | 4/130 | — | — | — |
| `sucursal_azar_contada` | azar | — | — | — | 54/130 | 40/130 | 29/130 | — | — | — |
| `todo_atendido` | trivial | — | — | — | — | — | — | 17/130 | 16/130 | 22/130 |

Cada fila se compara con la tasa de la regla sobre las mismas instancias de ese modelo y condición. `supera` significa que el límite inferior del IC de pass@1 queda sobre la tasa de la regla; `no_distinguible`, que la regla cae dentro del IC. Son muchas comparaciones con IC95 sin corrección por multiplicidad: algún `supera` puede ser casual.

| Modelo | Condición | Familia | Nivel | Mejor sin inventario | pass@1 frente a ella | Mejor con inventario | pass@1 frente a ella |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | availability | hard | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | tools | selection | easy | primera_sucursal 10.0 % | supera | sucursal_azar_contada 41.5 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | selection | medium | primera_sucursal 7.7 % | supera | sucursal_azar_contada 30.8 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | selection | hard | primera_sucursal 6.9 % | no_distinguible | primera_sucursal_contada 26.9 % | por_debajo |
| `Qwen/Qwen3-1.7B+think` | tools | composition | easy | todo_atendido 13.1 % | supera | ignorar_reservas 13.1 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | composition | medium | todo_atendido 12.3 % | por_debajo | ignorar_reservas 12.3 % | por_debajo |
| `Qwen/Qwen3-1.7B+think` | tools | composition | hard | todo_atendido 16.9 % | por_debajo | ignorar_reservas 16.9 % | por_debajo |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | `ok` | 1066 | 45.6 % |
| `Qwen/Qwen3-1.7B+think` | tools | `wrong_value` | 844 | 36.1 % |
| `Qwen/Qwen3-1.7B+think` | tools | `tool_limit_exceeded` | 287 | 12.3 % |
| `Qwen/Qwen3-1.7B+think` | tools | `no_answer_block` | 120 | 5.1 % |
| `Qwen/Qwen3-1.7B+think` | tools | `missing_evidence` | 15 | 0.6 % |
| `Qwen/Qwen3-1.7B+think` | tools | `invalid_value` | 4 | 0.2 % |
| `Qwen/Qwen3-1.7B+think` | tools | `ambiguous_value` | 3 | 0.1 % |
| `Qwen/Qwen3-1.7B+think` | tools | `multiple_answer_blocks` | 1 | 0.0 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | 2340 | 17.7 % (415/2340) | 0.0 % (0/2340) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | availability | easy | Acierto intermedio sin ganancia apreciable | tentativa | supera | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think` | tools | availability | medium | Acierto intermedio sin ganancia apreciable | tentativa | supera | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think` | tools | availability | hard | Acierto intermedio y pass@k mayor que pass@1 | firme | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | selection | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | tools | selection | medium | Acierto intermedio y pass@k mayor que pass@1 | tentativa | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | selection | hard | Acierto intermedio sin ganancia apreciable | tentativa | no_distinguible | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think` | tools | composition | easy | Acierto intermedio y pass@k mayor que pass@1 | firme | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | composition | medium | Éxito cercano a 0 % incluso con k intentos | tentativa | por_debajo | Señal escasa: simplificar, SFT o reconsiderar |
| `Qwen/Qwen3-1.7B+think` | tools | composition | hard | Éxito cercano a 0 % incluso con k intentos | firme | por_debajo | Señal escasa: simplificar, SFT o reconsiderar |

### Entre condiciones

| Modelo | Familia | Nivel | Lectura | Certeza | Acción sugerida |
|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | availability | easy | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think` | availability | hard | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think` | availability | medium | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think` | composition | easy | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think` | composition | hard | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think` | composition | medium | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think` | selection | easy | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think` | selection | hard | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think` | selection | medium | Falta una condición | sin datos | No comparable |

## Costo

| Modelo | Condición | Muestras | Tokens nuevos por muestra | s por muestra | Horas (suma de `usage.seconds`) | Llegó al tope de tokens |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | 2340 | 1761 | 14.18 | 9.22 | 1.4 % (33/2340) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 2 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 83 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
