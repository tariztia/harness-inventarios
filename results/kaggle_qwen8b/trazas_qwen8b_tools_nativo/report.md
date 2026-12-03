# Informe del piloto

- Etapa: `trazas`; split `train`; semilla base 2026; 130 por celda; 2 muestras.
- Entorno: GPU Tesla T4; torch 2.14.0+cu130; transformers 5.20.2.
- Código: `54653974271346ff`; fecha 2026-12-03T17:47:17+00:00.
- Archivos leídos: 1. Rollouts válidos: 2340.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-8B+think` | completo | 2340/2340 | 13.658 | — |

## Resultados por modelo, condición, familia y dificultad

pass@1 usa la muestra 0 de cada instancia. pass@2 cuenta las instancias con al menos un acierto entre las primeras 2 muestras. El IC95 es de Wilson sobre instancias. La tasa por muestra se da sin IC porque las muestras están correlacionadas.

**Esta corrida tiene 2 muestras por instancia, así que aquí no existe pass@5.** pass@2 no es comparable con pass@5.

### `Qwen/Qwen3-8B+think`

| Condición | Familia | Nivel | n inst. | pass@1 | pass@2 | Tasa por muestra | Incompletas k=2 |
|---|---|---|---|---|---|---|---|
| tools | availability | easy | 130 | 100.0 % (130/130; IC95 97–100) | 100.0 % (130/130; IC95 97–100) | 100.0 % | 0 |
| tools | availability | medium | 130 | 100.0 % (130/130; IC95 97–100) | 100.0 % (130/130; IC95 97–100) | 100.0 % | 0 |
| tools | availability | hard | 130 | 100.0 % (130/130; IC95 97–100) | 100.0 % (130/130; IC95 97–100) | 100.0 % | 0 |
| tools | selection | easy | 130 | 97.7 % (127/130; IC95 93–99) | 100.0 % (130/130; IC95 97–100) | 98.1 % | 0 |
| tools | selection | medium | 130 | 90.0 % (117/130; IC95 84–94) | 97.7 % (127/130; IC95 93–99) | 91.5 % | 0 |
| tools | selection | hard | 130 | 82.3 % (107/130; IC95 75–88) | 97.7 % (127/130; IC95 93–99) | 85.8 % | 0 |
| tools | composition | easy | 130 | 96.2 % (125/130; IC95 91–98) | 99.2 % (129/130; IC95 96–100) | 94.2 % | 0 |
| tools | composition | medium | 130 | 84.6 % (110/130; IC95 77–90) | 97.7 % (127/130; IC95 93–99) | 84.2 % | 0 |
| tools | composition | hard | 130 | 29.2 % (38/130; IC95 22–38) | 41.5 % (54/130; IC95 33–50) | 26.5 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@2 | Herramientas pass@2 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-8B+think` | availability | easy | ausente | 100.0 % (130/130; IC95 97–100) | n/d | — | 100.0 % (130/130; IC95 97–100) |
| `Qwen/Qwen3-8B+think` | availability | hard | ausente | 100.0 % (130/130; IC95 97–100) | n/d | — | 100.0 % (130/130; IC95 97–100) |
| `Qwen/Qwen3-8B+think` | availability | medium | ausente | 100.0 % (130/130; IC95 97–100) | n/d | — | 100.0 % (130/130; IC95 97–100) |
| `Qwen/Qwen3-8B+think` | composition | easy | ausente | 96.2 % (125/130; IC95 91–98) | n/d | — | 99.2 % (129/130; IC95 96–100) |
| `Qwen/Qwen3-8B+think` | composition | hard | ausente | 29.2 % (38/130; IC95 22–38) | n/d | — | 41.5 % (54/130; IC95 33–50) |
| `Qwen/Qwen3-8B+think` | composition | medium | ausente | 84.6 % (110/130; IC95 77–90) | n/d | — | 97.7 % (127/130; IC95 93–99) |
| `Qwen/Qwen3-8B+think` | selection | easy | ausente | 97.7 % (127/130; IC95 93–99) | n/d | — | 100.0 % (130/130; IC95 97–100) |
| `Qwen/Qwen3-8B+think` | selection | hard | ausente | 82.3 % (107/130; IC95 75–88) | n/d | — | 97.7 % (127/130; IC95 93–99) |
| `Qwen/Qwen3-8B+think` | selection | medium | ausente | 90.0 % (117/130; IC95 84–94) | n/d | — | 97.7 % (127/130; IC95 93–99) |

### Diagnóstico de herramientas (por muestra)

| Modelo | Familia | Nivel | Llamadas válidas | Argumentos correctos | Datos requeridos | Límite excedido | Correcta sin recompensa |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-8B+think` | availability | easy | 100.0 % (260/260) | 100.0 % (260/260) | 100.0 % (260/260) | 0.0 % (0/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-8B+think` | availability | medium | 100.0 % (260/260) | 100.0 % (260/260) | 100.0 % (260/260) | 0.0 % (0/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-8B+think` | availability | hard | 100.0 % (260/260) | 100.0 % (260/260) | 100.0 % (260/260) | 0.0 % (0/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-8B+think` | selection | easy | 100.0 % (260/260) | 100.0 % (260/260) | 100.0 % (260/260) | 0.4 % (1/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-8B+think` | selection | medium | 100.0 % (260/260) | 85.0 % (221/260) | 98.5 % (256/260) | 1.2 % (3/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-8B+think` | selection | hard | 95.8 % (249/260) | 77.7 % (202/260) | 94.2 % (245/260) | 2.7 % (7/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-8B+think` | composition | easy | 100.0 % (260/260) | 100.0 % (260/260) | 100.0 % (260/260) | 0.0 % (0/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-8B+think` | composition | medium | 99.6 % (259/260) | 97.7 % (254/260) | 99.6 % (259/260) | 0.4 % (1/260) | 0.0 % (0/260) |
| `Qwen/Qwen3-8B+think` | composition | hard | 73.5 % (191/260) | 66.5 % (173/260) | 73.5 % (191/260) | 3.8 % (10/260) | 0.0 % (0/260) |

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
| `Qwen/Qwen3-8B+think` | tools | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-8B+think` | tools | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-8B+think` | tools | availability | hard | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-8B+think` | tools | selection | easy | primera_sucursal 10.0 % | supera | sucursal_azar_contada 41.5 % | supera |
| `Qwen/Qwen3-8B+think` | tools | selection | medium | primera_sucursal 7.7 % | supera | sucursal_azar_contada 30.8 % | supera |
| `Qwen/Qwen3-8B+think` | tools | selection | hard | primera_sucursal 6.9 % | supera | primera_sucursal_contada 26.9 % | supera |
| `Qwen/Qwen3-8B+think` | tools | composition | easy | todo_atendido 13.1 % | supera | ignorar_reservas 13.1 % | supera |
| `Qwen/Qwen3-8B+think` | tools | composition | medium | todo_atendido 12.3 % | supera | ignorar_reservas 12.3 % | supera |
| `Qwen/Qwen3-8B+think` | tools | composition | hard | todo_atendido 16.9 % | supera | ignorar_reservas 16.9 % | supera |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-8B+think` | tools | `ok` | 2029 | 86.7 % |
| `Qwen/Qwen3-8B+think` | tools | `wrong_value` | 193 | 8.2 % |
| `Qwen/Qwen3-8B+think` | tools | `no_answer_block` | 95 | 4.1 % |
| `Qwen/Qwen3-8B+think` | tools | `tool_limit_exceeded` | 22 | 0.9 % |
| `Qwen/Qwen3-8B+think` | tools | `invalid_value` | 1 | 0.0 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-8B+think` | tools | 2340 | 5.0 % (118/2340) | 0.0 % (0/2340) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-8B+think` | tools | availability | easy | Éxito cercano a 100 % | firme | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-8B+think` | tools | availability | medium | Éxito cercano a 100 % | firme | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-8B+think` | tools | availability | hard | Éxito cercano a 100 % | firme | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-8B+think` | tools | selection | easy | Éxito cercano a 100 % | firme | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-8B+think` | tools | selection | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-8B+think` | tools | selection | hard | Acierto intermedio y pass@k mayor que pass@1 | tentativa | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-8B+think` | tools | composition | easy | Éxito cercano a 100 % | firme | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-8B+think` | tools | composition | medium | Acierto intermedio sin ganancia apreciable | tentativa | supera | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-8B+think` | tools | composition | hard | Acierto intermedio sin ganancia apreciable | tentativa | supera | Fuera de la tabla de §6: revisar a mano |

### Entre condiciones

| Modelo | Familia | Nivel | Lectura | Certeza | Acción sugerida |
|---|---|---|---|---|---|
| `Qwen/Qwen3-8B+think` | availability | easy | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-8B+think` | availability | hard | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-8B+think` | availability | medium | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-8B+think` | composition | easy | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-8B+think` | composition | hard | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-8B+think` | composition | medium | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-8B+think` | selection | easy | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-8B+think` | selection | hard | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-8B+think` | selection | medium | Falta una condición | sin datos | No comparable |

## Costo

| Modelo | Condición | Muestras | Tokens nuevos por muestra | s por muestra | Horas (suma de `usage.seconds`) | Llegó al tope de tokens |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-8B+think` | tools | 2340 | 1759 | 13.65 | 8.87 | 3.5 % (83/2340) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 2 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 38 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
