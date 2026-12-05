# Informe del piloto

- Etapa: `eval_final`; split `eval`; semilla base 2026; 10 por celda; 5 muestras.
- Entorno: GPU NVIDIA H100 80GB HBM3; torch 2.15.0+cu132; transformers 5.24.0.
- Código: `e88b640815588c41`; fecha 2026-11-26T00:16:39+00:00.
- Archivos leídos: 1. Rollouts válidos: 450.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | completo | 450/450 | 4.826 | — |

## Resultados por modelo, condición, familia y dificultad

**pass@1 (todas las muestras)** es el estimador insesgado: los aciertos de cada instancia divididos por sus muestras, promediados sobre instancias (Chen et al., 2021). Es la cifra principal: usa todas las muestras y varía menos entre corridas. Su IC95 es normal sobre instancias. **pass@1 (muestra 0)** usa solo la primera muestra, con IC de Wilson; se conserva para comparar con corridas anteriores. pass@5 cuenta las instancias con al menos un acierto entre las primeras 5 muestras (IC de Wilson).

### `Qwen/Qwen3-1.7B+think`

| Condición | Familia | Nivel | n inst. | pass@1 (todas las muestras) | pass@1 (muestra 0) | pass@5 | Tasa por muestra | Incompletas k=5 |
|---|---|---|---|---|---|---|---|---|
| visible | availability | easy | 10 | 86.0 % (8.6/10; IC95 76–96) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 86.0 % | 0 |
| visible | availability | medium | 10 | 90.0 % (9.0/10; IC95 81–99) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 90.0 % | 0 |
| visible | availability | hard | 10 | 60.0 % (6.0/10; IC95 45–75) | 60.0 % (6/10; IC95 31–83) | 100.0 % (10/10; IC95 72–100) | 60.0 % | 0 |
| visible | selection | easy | 10 | 92.0 % (9.2/10; IC95 86–98) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 92.0 % | 0 |
| visible | selection | medium | 10 | 78.0 % (7.8/10; IC95 66–90) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 78.0 % | 0 |
| visible | selection | hard | 10 | 60.0 % (6.0/10; IC95 47–73) | 60.0 % (6/10; IC95 31–83) | 100.0 % (10/10; IC95 72–100) | 60.0 % | 0 |
| visible | composition | easy | 10 | 72.0 % (7.2/10; IC95 59–85) | 60.0 % (6/10; IC95 31–83) | 100.0 % (10/10; IC95 72–100) | 72.0 % | 0 |
| visible | composition | medium | 10 | 30.0 % (3.0/10; IC95 15–45) | 60.0 % (6/10; IC95 31–83) | 80.0 % (8/10; IC95 49–94) | 30.0 % | 0 |
| visible | composition | hard | 10 | 4.0 % (0.4/10; IC95 0–9) | 10.0 % (1/10; IC95 2–40) | 20.0 % (2/10; IC95 6–51) | 4.0 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@5 | Herramientas pass@5 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | availability | easy | 100.0 % (10/10; IC95 72–100) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think` | availability | hard | 60.0 % (6/10; IC95 31–83) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think` | availability | medium | 90.0 % (9/10; IC95 60–98) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think` | composition | easy | 60.0 % (6/10; IC95 31–83) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think` | composition | hard | 10.0 % (1/10; IC95 2–40) | ausente | n/d | 20.0 % (2/10; IC95 6–51) | — |
| `Qwen/Qwen3-1.7B+think` | composition | medium | 60.0 % (6/10; IC95 31–83) | ausente | n/d | 80.0 % (8/10; IC95 49–94) | — |
| `Qwen/Qwen3-1.7B+think` | selection | easy | 100.0 % (10/10; IC95 72–100) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think` | selection | hard | 60.0 % (6/10; IC95 31–83) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think` | selection | medium | 100.0 % (10/10; IC95 72–100) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |

### Diagnóstico de herramientas (por muestra)

No hay rollouts en condición `tools`.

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
| `Qwen/Qwen3-1.7B+think` | visible | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | availability | hard | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | visible | selection | easy | primera_sucursal 0.0 % | supera | primera_sucursal_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | selection | medium | primera_sucursal 0.0 % | supera | primera_sucursal_contada 20.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | selection | hard | primera_sucursal 10.0 % | supera | sucursal_azar_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | composition | easy | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | composition | medium | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | composition | hard | todo_atendido 30.0 % | no_distinguible | ignorar_reservas 30.0 % | no_distinguible |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | visible | `ok` | 286 | 63.6 % |
| `Qwen/Qwen3-1.7B+think` | visible | `wrong_value` | 138 | 30.7 % |
| `Qwen/Qwen3-1.7B+think` | visible | `no_answer_block` | 15 | 3.3 % |
| `Qwen/Qwen3-1.7B+think` | visible | `invalid_value` | 4 | 0.9 % |
| `Qwen/Qwen3-1.7B+think` | visible | `unknown_field` | 3 | 0.7 % |
| `Qwen/Qwen3-1.7B+think` | visible | `ambiguous_value` | 3 | 0.7 % |
| `Qwen/Qwen3-1.7B+think` | visible | `multiple_answer_blocks` | 1 | 0.2 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | visible | 450 | 5.8 % (26/450) | 0.0 % (0/450) |

### Fallos cortados por el tope de tokens

Una muestra cortada por `max_new_tokens` recibe 0 aunque el razonamiento fuera bien encaminado. Se separa para no confundir truncamiento con error de razonamiento. Porcentajes sobre todas las muestras.

| Modelo | Condición | Nivel | Muestras | Fallos | Cortados por tokens | Otros fallos |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | visible | easy | 150 | 25 (16.7 %) | 0 (0.0 %) | 25 (16.7 %) |
| `Qwen/Qwen3-1.7B+think` | visible | medium | 150 | 51 (34.0 %) | 1 (0.7 %) | 50 (33.3 %) |
| `Qwen/Qwen3-1.7B+think` | visible | hard | 150 | 88 (58.7 %) | 15 (10.0 %) | 73 (48.7 %) |
| `Qwen/Qwen3-1.7B+think` | visible | total | 450 | 164 (36.4 %) | 16 (3.6 %) | 148 (32.9 %) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

**6 de 9 celdas tienen un IC muy ancho.** Hacen falta más instancias antes de sacar conclusiones de ellas.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | visible | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | visible | availability | medium | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | visible | availability | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | selection | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | visible | selection | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | visible | selection | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | composition | easy | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | composition | medium | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | composition | hard | Acierto intermedio sin ganancia apreciable | IC muy ancho, no concluir | no_distinguible | Fuera de la tabla de §6: revisar a mano |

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
| `Qwen/Qwen3-1.7B+think` | visible | 450 | 1297 | 4.82 | 0.60 | 3.6 % (16/450) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 5 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 45 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
