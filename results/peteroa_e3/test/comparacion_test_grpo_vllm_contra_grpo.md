# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:grpo_base` (results\peteroa_e3\test\test_grpo_base).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| GRPO | total | 90 | 49.8 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 46/90 (+0 −0, p 1.000) | 69/90 (+0 −0, p 1.000) | 6/450 |
|  | easy | 30 | 80.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 26/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 45.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 12/30 (+0 −0, p 1.000) | 21/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 23.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 8/30 (+0 −0, p 1.000) | 18/30 (+0 −0, p 1.000) | 5/150 |
| GRPO vLLM | total | 90 | 45.3 | -4.4 [-10.0, +1.2] | +18 / −33 | 0.144 | 41/90 (+7 −12, p 0.359) | 64/90 (+2 −7, p 0.180) | 2/450 |
|  | easy | 30 | 74.0 | -6.7 [-14.0, +0.7] | +4 / −12 | 0.123 | 23/30 (+0 −3, p 0.250) | 28/30 (+0 −2, p 0.500) | 0/150 |
|  | medium | 30 | 40.7 | -4.7 [-18.7, +9.4] | +8 / −12 | 0.579 | 13/30 (+6 −5, p 1.000) | 21/30 (+1 −1, p 1.000) | 0/150 |
|  | hard | 30 | 21.3 | -2.0 [-8.0, +4.0] | +6 / −9 | 0.668 | 5/30 (+1 −4, p 0.375) | 15/30 (+1 −4, p 0.375) | 2/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| GRPO | total | 90 | 70.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 59/90 (+0 −0, p 1.000) | 82/90 (+0 −0, p 1.000) | 16/450 |
|  | easy | 30 | 92.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 28/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 72.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 19/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 44.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 12/30 (+0 −0, p 1.000) | 22/30 (+0 −0, p 1.000) | 15/150 |
| GRPO vLLM | total | 90 | 61.6 | -8.4 [-13.0, -3.9] | +16 / −40 | <0,001 | 61/90 (+12 −10, p 0.832) | 80/90 (+0 −2, p 0.500) | 7/450 |
|  | easy | 30 | 82.0 | -10.7 [-16.8, -4.5] | +2 / −13 | 0.004 | 26/30 (+1 −3, p 0.625) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 60.0 | -12.7 [-20.3, -5.0] | +5 / −20 | 0.005 | 21/30 (+6 −4, p 0.754) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 42.7 | -2.0 [-11.3, +7.3] | +9 / −7 | 0.781 | 14/30 (+5 −3, p 0.727) | 20/30 (+0 −2, p 0.500) | 7/150 |

