# Informe del piloto

- Etapa: `eval_final`; split `eval`; semilla base 2026; 10 por celda; 5 muestras.
- Entorno: GPU NVIDIA H100 80GB HBM3; torch 2.15.0+cu132; transformers 5.24.0.
- Código: `714b6a967a499641`; fecha 2026-11-26T02:10:33+00:00.
- Archivos leídos: 1. Rollouts válidos: 450.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | completo | 450/450 | 3.817 | — |

## Resultados por modelo, condición, familia y dificultad

**pass@1 (todas las muestras)** es el estimador insesgado: los aciertos de cada instancia divididos por sus muestras, promediados sobre instancias (Chen et al., 2021). Es la cifra principal: usa todas las muestras y varía menos entre corridas. Su IC95 es normal sobre instancias. **pass@1 (muestra 0)** usa solo la primera muestra, con IC de Wilson; se conserva para comparar con corridas anteriores. pass@5 cuenta las instancias con al menos un acierto entre las primeras 5 muestras (IC de Wilson).

### `Qwen/Qwen3-1.7B+think+lora:sft_grpo`

| Condición | Familia | Nivel | n inst. | pass@1 (todas las muestras) | pass@1 (muestra 0) | pass@5 | Tasa por muestra | Incompletas k=5 |
|---|---|---|---|---|---|---|---|---|
| visible | availability | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | availability | medium | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | availability | hard | 10 | 96.0 % (9.6/10; IC95 88–100) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 96.0 % | 0 |
| visible | selection | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | selection | medium | 10 | 96.0 % (9.6/10; IC95 91–100) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 96.0 % | 0 |
| visible | selection | hard | 10 | 84.0 % (8.4/10; IC95 71–97) | 80.0 % (8/10; IC95 49–94) | 100.0 % (10/10; IC95 72–100) | 84.0 % | 0 |
| visible | composition | easy | 10 | 100.0 % (10.0/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % (10/10; IC95 72–100) | 100.0 % | 0 |
| visible | composition | medium | 10 | 86.0 % (8.6/10; IC95 74–98) | 90.0 % (9/10; IC95 60–98) | 100.0 % (10/10; IC95 72–100) | 86.0 % | 0 |
| visible | composition | hard | 10 | 6.0 % (0.6/10; IC95 0–18) | 0.0 % (0/10; IC95 0–28) | 10.0 % (1/10; IC95 2–40) | 6.0 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@5 | Herramientas pass@5 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | availability | easy | 100.0 % (10/10; IC95 72–100) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | availability | hard | 90.0 % (9/10; IC95 60–98) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | availability | medium | 100.0 % (10/10; IC95 72–100) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | composition | easy | 100.0 % (10/10; IC95 72–100) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | composition | hard | 0.0 % (0/10; IC95 0–28) | ausente | n/d | 10.0 % (1/10; IC95 2–40) | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | composition | medium | 90.0 % (9/10; IC95 60–98) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | selection | easy | 100.0 % (10/10; IC95 72–100) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | selection | hard | 80.0 % (8/10; IC95 49–94) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | selection | medium | 90.0 % (9/10; IC95 60–98) | ausente | n/d | 100.0 % (10/10; IC95 72–100) | — |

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
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | availability | hard | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | selection | easy | primera_sucursal 0.0 % | supera | primera_sucursal_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | selection | medium | primera_sucursal 0.0 % | supera | primera_sucursal_contada 20.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | selection | hard | primera_sucursal 10.0 % | supera | sucursal_azar_contada 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | composition | easy | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | composition | medium | todo_atendido 30.0 % | supera | ignorar_reservas 30.0 % | supera |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | composition | hard | todo_atendido 30.0 % | por_debajo | ignorar_reservas 30.0 % | por_debajo |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | `ok` | 384 | 85.3 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | `wrong_value` | 61 | 13.6 % |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | `no_answer_block` | 5 | 1.1 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | 450 | 1.1 % (5/450) | 0.0 % (0/450) |

### Fallos cortados por el tope de tokens

Una muestra cortada por `max_new_tokens` recibe 0 aunque el razonamiento fuera bien encaminado. Se separa para no confundir truncamiento con error de razonamiento. Porcentajes sobre todas las muestras.

| Modelo | Condición | Nivel | Muestras | Fallos | Cortados por tokens | Otros fallos |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | easy | 150 | 0 (0.0 %) | 0 (0.0 %) | 0 (0.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | medium | 150 | 9 (6.0 %) | 0 (0.0 %) | 9 (6.0 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | hard | 150 | 57 (38.0 %) | 5 (3.3 %) | 52 (34.7 %) |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | total | 450 | 66 (14.7 %) | 5 (1.1 %) | 61 (13.6 %) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

**5 de 9 celdas tienen un IC muy ancho.** Hacen falta más instancias antes de sacar conclusiones de ellas.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | availability | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | availability | medium | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | availability | hard | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | selection | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | selection | medium | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | selection | hard | Acierto intermedio y pass@k mayor que pass@1 | IC muy ancho, no concluir | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | composition | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | composition | medium | Éxito cercano a 100 % | IC muy ancho, no concluir | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | composition | hard | Éxito cercano a 0 % incluso con k intentos | IC muy ancho, no concluir | por_debajo | Señal escasa: simplificar, SFT o reconsiderar |

### Entre condiciones

| Modelo | Familia | Nivel | Lectura | Certeza | Acción sugerida |
|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | availability | easy | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | availability | hard | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | availability | medium | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | composition | easy | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | composition | hard | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | composition | medium | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | selection | easy | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | selection | hard | Falta una condición | sin datos | No comparable |
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | selection | medium | Falta una condición | sin datos | No comparable |

## Costo

| Modelo | Condición | Muestras | Tokens nuevos por muestra | s por muestra | Horas (suma de `usage.seconds`) | Llegó al tope de tokens |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think+lora:sft_grpo` | visible | 450 | 1077 | 3.82 | 0.48 | 1.1 % (5/450) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 5 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 17 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
