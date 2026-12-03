# Informe del piloto

- Etapa: `trazas`; split `train`; semilla base 2026; 130 por celda; 2 muestras.
- Entorno: GPU Tesla T4; torch 2.14.0+cu130; transformers 5.20.2.
- Código: `c0d1e2342820d4c2`; fecha 2026-12-03T07:42:14+00:00.
- Archivos leídos: 1. Rollouts válidos: 3108.
- Problemas de carga: ninguno.

## Estado por modelo

| Modelo | Estado | Rollouts | s/rollout (reloj) | Error |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | completo | 2340/2340 | 8.101 | — |

## Resultados por modelo, condición, familia y dificultad

pass@1 usa la muestra 0 de cada instancia. pass@2 cuenta las instancias con al menos un acierto entre las primeras 2 muestras. El IC95 es de Wilson sobre instancias. La tasa por muestra se da sin IC porque las muestras están correlacionadas.

**Esta corrida tiene 2 muestras por instancia, así que aquí no existe pass@5.** pass@2 no es comparable con pass@5.

### `Qwen/Qwen3-1.7B+think`

| Condición | Familia | Nivel | n inst. | pass@1 | pass@2 | Tasa por muestra | Incompletas k=2 |
|---|---|---|---|---|---|---|---|
| tools | availability | easy | 43 | 88.4 % (38/43; IC95 76–95) | 100.0 % (43/43; IC95 92–100) | 87.2 % | 0 |
| tools | availability | medium | 43 | 46.5 % (20/43; IC95 33–61) | 74.4 % (32/43; IC95 60–85) | 54.7 % | 0 |
| tools | availability | hard | 43 | 46.5 % (20/43; IC95 33–61) | 69.8 % (30/43; IC95 55–81) | 46.5 % | 0 |
| tools | selection | easy | 43 | 51.2 % (22/43; IC95 37–65) | 76.7 % (33/43; IC95 62–87) | 54.7 % | 0 |
| tools | selection | medium | 43 | 55.8 % (24/43; IC95 41–70) | 79.1 % (34/43; IC95 65–89) | 57.0 % | 0 |
| tools | selection | hard | 43 | 37.2 % (16/43; IC95 24–52) | 55.8 % (24/43; IC95 41–70) | 36.0 % | 0 |
| tools | composition | easy | 42 | 47.6 % (20/42; IC95 33–62) | 66.7 % (28/42; IC95 52–79) | 51.2 % | 0 |
| tools | composition | medium | 42 | 9.5 % (4/42; IC95 4–22) | 16.7 % (7/42; IC95 8–31) | 9.5 % | 0 |
| tools | composition | hard | 42 | 0.0 % (0/42; IC95 0–8) | 0.0 % (0/42; IC95 0–8) | 0.0 % | 0 |
| visible | availability | easy | 130 | 80.0 % (104/130; IC95 72–86) | 93.1 % (121/130; IC95 87–96) | 82.3 % | 0 |
| visible | availability | medium | 130 | 66.2 % (86/130; IC95 58–74) | 89.2 % (116/130; IC95 83–93) | 70.0 % | 0 |
| visible | availability | hard | 130 | 56.2 % (73/130; IC95 48–64) | 77.7 % (101/130; IC95 70–84) | 57.3 % | 0 |
| visible | selection | easy | 130 | 91.5 % (119/130; IC95 85–95) | 97.7 % (127/130; IC95 93–99) | 91.9 % | 0 |
| visible | selection | medium | 130 | 84.6 % (110/130; IC95 77–90) | 99.2 % (129/130; IC95 96–100) | 86.9 % | 0 |
| visible | selection | hard | 130 | 63.8 % (83/130; IC95 55–72) | 82.3 % (107/130; IC95 75–88) | 64.2 % | 0 |
| visible | composition | easy | 130 | 80.8 % (105/130; IC95 73–87) | 88.5 % (115/130; IC95 82–93) | 79.6 % | 0 |
| visible | composition | medium | 130 | 37.7 % (49/130; IC95 30–46) | 53.8 % (70/130; IC95 45–62) | 34.6 % | 0 |
| visible | composition | hard | 130 | 3.1 % (4/130; IC95 1–8) | 4.6 % (6/130; IC95 2–10) | 2.3 % | 0 |

## Comparación con y sin herramientas

| Modelo | Familia | Nivel | Visible pass@1 | Herramientas pass@1 | Dif. (h − v) | Visible pass@2 | Herramientas pass@2 |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | availability | easy | 80.0 % (104/130; IC95 72–86) | 88.4 % (38/43; IC95 76–95) | +8.4 pts | 93.1 % (121/130; IC95 87–96) | 100.0 % (43/43; IC95 92–100) |
| `Qwen/Qwen3-1.7B+think` | availability | hard | 56.2 % (73/130; IC95 48–64) | 46.5 % (20/43; IC95 33–61) | -9.6 pts | 77.7 % (101/130; IC95 70–84) | 69.8 % (30/43; IC95 55–81) |
| `Qwen/Qwen3-1.7B+think` | availability | medium | 66.2 % (86/130; IC95 58–74) | 46.5 % (20/43; IC95 33–61) | -19.6 pts | 89.2 % (116/130; IC95 83–93) | 74.4 % (32/43; IC95 60–85) |
| `Qwen/Qwen3-1.7B+think` | composition | easy | 80.8 % (105/130; IC95 73–87) | 47.6 % (20/42; IC95 33–62) | -33.2 pts | 88.5 % (115/130; IC95 82–93) | 66.7 % (28/42; IC95 52–79) |
| `Qwen/Qwen3-1.7B+think` | composition | hard | 3.1 % (4/130; IC95 1–8) | 0.0 % (0/42; IC95 0–8) | -3.1 pts | 4.6 % (6/130; IC95 2–10) | 0.0 % (0/42; IC95 0–8) |
| `Qwen/Qwen3-1.7B+think` | composition | medium | 37.7 % (49/130; IC95 30–46) | 9.5 % (4/42; IC95 4–22) | -28.2 pts | 53.8 % (70/130; IC95 45–62) | 16.7 % (7/42; IC95 8–31) |
| `Qwen/Qwen3-1.7B+think` | selection | easy | 91.5 % (119/130; IC95 85–95) | 51.2 % (22/43; IC95 37–65) | -40.4 pts | 97.7 % (127/130; IC95 93–99) | 76.7 % (33/43; IC95 62–87) |
| `Qwen/Qwen3-1.7B+think` | selection | hard | 63.8 % (83/130; IC95 55–72) | 37.2 % (16/43; IC95 24–52) | -26.6 pts | 82.3 % (107/130; IC95 75–88) | 55.8 % (24/43; IC95 41–70) |
| `Qwen/Qwen3-1.7B+think` | selection | medium | 84.6 % (110/130; IC95 77–90) | 55.8 % (24/43; IC95 41–70) | -28.8 pts | 99.2 % (129/130; IC95 96–100) | 79.1 % (34/43; IC95 65–89) |

### Diagnóstico de herramientas (por muestra)

| Modelo | Familia | Nivel | Llamadas válidas | Argumentos correctos | Datos requeridos | Límite excedido | Correcta sin recompensa |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | availability | easy | 100.0 % (86/86) | 100.0 % (86/86) | 100.0 % (86/86) | 0.0 % (0/86) | 0.0 % (0/86) |
| `Qwen/Qwen3-1.7B+think` | availability | medium | 95.3 % (82/86) | 95.3 % (82/86) | 87.2 % (75/86) | 0.0 % (0/86) | 3.5 % (3/86) |
| `Qwen/Qwen3-1.7B+think` | availability | hard | 96.5 % (83/86) | 96.5 % (83/86) | 73.3 % (63/86) | 8.1 % (7/86) | 2.3 % (2/86) |
| `Qwen/Qwen3-1.7B+think` | selection | easy | 100.0 % (86/86) | 100.0 % (86/86) | 89.5 % (77/86) | 2.3 % (2/86) | 1.2 % (1/86) |
| `Qwen/Qwen3-1.7B+think` | selection | medium | 98.8 % (85/86) | 96.5 % (83/86) | 90.7 % (78/86) | 1.2 % (1/86) | 3.5 % (3/86) |
| `Qwen/Qwen3-1.7B+think` | selection | hard | 96.5 % (83/86) | 95.3 % (82/86) | 83.7 % (72/86) | 2.3 % (2/86) | 2.3 % (2/86) |
| `Qwen/Qwen3-1.7B+think` | composition | easy | 98.8 % (83/84) | 98.8 % (83/84) | 98.8 % (83/84) | 0.0 % (0/84) | 0.0 % (0/84) |
| `Qwen/Qwen3-1.7B+think` | composition | medium | 91.7 % (77/84) | 91.7 % (77/84) | 82.1 % (69/84) | 1.2 % (1/84) | 0.0 % (0/84) |
| `Qwen/Qwen3-1.7B+think` | composition | hard | 76.2 % (64/84) | 76.2 % (64/84) | 25.0 % (21/84) | 1.2 % (1/84) | 0.0 % (0/84) |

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
| `Qwen/Qwen3-1.7B+think` | tools | availability | easy | siempre_alcanza 53.5 % | supera | ignorar_reservas 53.5 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | availability | medium | siempre_alcanza 55.8 % | no_distinguible | ignorar_reservas 55.8 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | tools | availability | hard | siempre_alcanza 51.2 % | no_distinguible | ignorar_reservas 51.2 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | tools | selection | easy | primera_sucursal 11.6 % | supera | primera_sucursal_contada 41.9 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | tools | selection | medium | primera_sucursal 14.0 % | supera | primera_sucursal_contada 37.2 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | selection | hard | primera_sucursal 9.3 % | supera | primera_sucursal_contada 30.2 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | tools | composition | easy | todo_atendido 14.3 % | supera | ignorar_reservas 14.3 % | supera |
| `Qwen/Qwen3-1.7B+think` | tools | composition | medium | todo_atendido 14.3 % | no_distinguible | ignorar_reservas 14.3 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | tools | composition | hard | todo_atendido 21.4 % | por_debajo | ignorar_reservas 21.4 % | por_debajo |
| `Qwen/Qwen3-1.7B+think` | visible | availability | easy | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | availability | medium | siempre_alcanza 50.0 % | supera | ignorar_reservas 50.0 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | availability | hard | siempre_alcanza 50.0 % | no_distinguible | ignorar_reservas 50.0 % | no_distinguible |
| `Qwen/Qwen3-1.7B+think` | visible | selection | easy | primera_sucursal 10.0 % | supera | sucursal_azar_contada 41.5 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | selection | medium | primera_sucursal 7.7 % | supera | sucursal_azar_contada 30.8 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | selection | hard | primera_sucursal 6.9 % | supera | primera_sucursal_contada 26.9 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | composition | easy | todo_atendido 13.1 % | supera | ignorar_reservas 13.1 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | composition | medium | todo_atendido 12.3 % | supera | ignorar_reservas 12.3 % | supera |
| `Qwen/Qwen3-1.7B+think` | visible | composition | hard | todo_atendido 16.9 % | por_debajo | ignorar_reservas 16.9 % | por_debajo |

## Distribución de errores

| Modelo | Condición | error_type | Muestras | Porcentaje |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | `ok` | 340 | 44.3 % |
| `Qwen/Qwen3-1.7B+think` | tools | `wrong_value` | 270 | 35.2 % |
| `Qwen/Qwen3-1.7B+think` | tools | `no_answer_block` | 58 | 7.6 % |
| `Qwen/Qwen3-1.7B+think` | tools | `unknown_field` | 46 | 6.0 % |
| `Qwen/Qwen3-1.7B+think` | tools | `invalid_value` | 22 | 2.9 % |
| `Qwen/Qwen3-1.7B+think` | tools | `tool_limit_exceeded` | 14 | 1.8 % |
| `Qwen/Qwen3-1.7B+think` | tools | `missing_evidence` | 11 | 1.4 % |
| `Qwen/Qwen3-1.7B+think` | tools | `ambiguous_value` | 4 | 0.5 % |
| `Qwen/Qwen3-1.7B+think` | tools | `missing_field` | 2 | 0.3 % |
| `Qwen/Qwen3-1.7B+think` | tools | `multiple_answer_blocks` | 1 | 0.1 % |
| `Qwen/Qwen3-1.7B+think` | visible | `ok` | 1480 | 63.2 % |
| `Qwen/Qwen3-1.7B+think` | visible | `wrong_value` | 711 | 30.4 % |
| `Qwen/Qwen3-1.7B+think` | visible | `no_answer_block` | 114 | 4.9 % |
| `Qwen/Qwen3-1.7B+think` | visible | `ambiguous_value` | 13 | 0.6 % |
| `Qwen/Qwen3-1.7B+think` | visible | `invalid_value` | 11 | 0.5 % |
| `Qwen/Qwen3-1.7B+think` | visible | `multiple_answer_blocks` | 8 | 0.3 % |
| `Qwen/Qwen3-1.7B+think` | visible | `unknown_field` | 3 | 0.1 % |

| Modelo | Condición | Muestras | parser_error | Contradicción |
|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | 768 | 19.1 % (147/768) | 0.0 % (0/768) |
| `Qwen/Qwen3-1.7B+think` | visible | 2340 | 6.4 % (149/2340) | 0.0 % (0/2340) |

## Clasificación según §6 de la propuesta (orientativa)

**Es una lectura orientativa, no una decisión ni un umbral del curso.** La propuesta define las categorías; los números son nuestros y están en `summary.json`. La certeza es `firme` solo si el IC completo cae en la categoría (y, si la categoría depende de la ganancia de pass@k sobre pass@1, también el IC de esa ganancia). Con un IC más ancho que 30 puntos se marca `IC muy ancho`: esa categoría es una lectura provisional y no debe usarse para decidir. `(solo pass@1)` indica que no hubo pass@k utilizable (sin muestras o con denominador distinto por instancias incompletas); el motivo está en `summary.json`.

| Modelo | Condición | Familia | Nivel | Lectura | Certeza | Frente a regla trivial | Acción sugerida |
|---|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | availability | easy | Acierto intermedio sin ganancia apreciable | tentativa | supera | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think` | tools | availability | medium | Acierto intermedio y pass@k mayor que pass@1 | firme | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | availability | hard | Acierto intermedio y pass@k mayor que pass@1 | tentativa | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | selection | easy | Acierto intermedio y pass@k mayor que pass@1 | tentativa | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | selection | medium | Acierto intermedio y pass@k mayor que pass@1 | tentativa | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | selection | hard | Acierto intermedio y pass@k mayor que pass@1 | tentativa | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | composition | easy | Acierto intermedio y pass@k mayor que pass@1 | tentativa | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | tools | composition | medium | Acierto intermedio sin ganancia apreciable | tentativa | no_distinguible | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think` | tools | composition | hard | Éxito cercano a 0 % incluso con k intentos | firme | por_debajo | Señal escasa: simplificar, SFT o reconsiderar |
| `Qwen/Qwen3-1.7B+think` | visible | availability | easy | Acierto intermedio sin ganancia apreciable | tentativa | supera | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think` | visible | availability | medium | Acierto intermedio y pass@k mayor que pass@1 | firme | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | availability | hard | Acierto intermedio y pass@k mayor que pass@1 | firme | no_distinguible | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | selection | easy | Éxito cercano a 100 % | tentativa | supera | Poco margen: aumentar composición o variedad |
| `Qwen/Qwen3-1.7B+think` | visible | selection | medium | Acierto intermedio sin ganancia apreciable | tentativa | supera | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think` | visible | selection | hard | Acierto intermedio y pass@k mayor que pass@1 | tentativa | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | composition | easy | Acierto intermedio sin ganancia apreciable | firme | supera | Fuera de la tabla de §6: revisar a mano |
| `Qwen/Qwen3-1.7B+think` | visible | composition | medium | Acierto intermedio y pass@k mayor que pass@1 | tentativa | supera | Posible zona aprendible: profundizar |
| `Qwen/Qwen3-1.7B+think` | visible | composition | hard | Éxito cercano a 0 % incluso con k intentos | firme | por_debajo | Señal escasa: simplificar, SFT o reconsiderar |

### Entre condiciones

| Modelo | Familia | Nivel | Lectura | Certeza | Acción sugerida |
|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | availability | easy | Ningún patrón de §6 entre condiciones | tentativa | — |
| `Qwen/Qwen3-1.7B+think` | availability | hard | Ningún patrón de §6 entre condiciones | tentativa | — |
| `Qwen/Qwen3-1.7B+think` | availability | medium | Ningún patrón de §6 entre condiciones | tentativa | — |
| `Qwen/Qwen3-1.7B+think` | composition | easy | Bien con datos visibles, mal con herramientas | tentativa | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think` | composition | hard | Mal en ambas condiciones | firme | Aislar operaciones y ajustar niveles |
| `Qwen/Qwen3-1.7B+think` | composition | medium | Ningún patrón de §6 entre condiciones | tentativa | — |
| `Qwen/Qwen3-1.7B+think` | selection | easy | Bien con datos visibles, mal con herramientas | tentativa | Priorizar harness y protocolo |
| `Qwen/Qwen3-1.7B+think` | selection | hard | Ningún patrón de §6 entre condiciones | tentativa | — |
| `Qwen/Qwen3-1.7B+think` | selection | medium | Ningún patrón de §6 entre condiciones | tentativa | — |

## Costo

| Modelo | Condición | Muestras | Tokens nuevos por muestra | s por muestra | Horas (suma de `usage.seconds`) | Llegó al tope de tokens |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-1.7B+think` | tools | 768 | 2089 | 12.06 | 2.57 | 4.7 % (36/768) |
| `Qwen/Qwen3-1.7B+think` | visible | 2340 | 1409 | 8.11 | 5.27 | 5.0 % (118/2340) |

`Llegó al tope de tokens` cuenta las muestras con alguna generación cortada por `max_new_tokens`, según `usage.stop_reasons`. En rollouts sin ese campo es una cota inferior. Un valor alto, sobre todo con thinking, indica respuestas cortadas.

## Instancias incompletas

Ninguna: todas las instancias vistas tienen 2 muestras.

## Revisión manual

`muestra_errores.jsonl` tiene 168 rollouts fallidos, estratificados por modelo, condición, familia, dificultad y error_type (hasta 3 por estrato). Sirve para verificar a mano si el verificador rechazó bien.
