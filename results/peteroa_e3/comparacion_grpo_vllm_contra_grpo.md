# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:grpo_base` (results\peteroa_e3\eval_grpo_base).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| GRPO | total | 90 | 48.9 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 41/90 (+0 −0, p 1.000) | 61/90 (+0 −0, p 1.000) | 11/450 |
|  | easy | 30 | 82.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 24/30 (+0 −0, p 1.000) | 29/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 42.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 9/30 (+0 −0, p 1.000) | 19/30 (+0 −0, p 1.000) | 3/150 |
|  | hard | 30 | 22.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 8/30 (+0 −0, p 1.000) | 13/30 (+0 −0, p 1.000) | 8/150 |
| GRPO vLLM | total | 90 | 52.2 | +3.3 [-0.0, +6.7] | +24 / −11 | 0.072 | 45/90 (+11 −7, p 0.481) | 65/90 (+6 −2, p 0.289) | 4/450 |
|  | easy | 30 | 83.3 | +1.3 [-4.9, +7.5] | +5 / −3 | 0.844 | 25/30 (+1 −0, p 1.000) | 29/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 51.3 | +8.7 [+2.2, +15.1] | +14 / −3 | 0.022 | 14/30 (+7 −2, p 0.180) | 23/30 (+4 −0, p 0.125) | 2/150 |
|  | hard | 30 | 22.0 | +0.0 [-4.2, +4.2] | +5 / −5 | 1.000 | 6/30 (+3 −5, p 0.727) | 13/30 (+2 −2, p 1.000) | 2/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| GRPO | total | 90 | 70.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 61/90 (+0 −0, p 1.000) | 81/90 (+0 −0, p 1.000) | 15/450 |
|  | easy | 30 | 91.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 27/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 72.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 20/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 3/150 |
|  | hard | 30 | 48.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 14/30 (+0 −0, p 1.000) | 21/30 (+0 −0, p 1.000) | 12/150 |
| GRPO vLLM | total | 90 | 61.3 | -9.3 [-14.4, -4.2] | +14 / −38 | <0,001 | 50/90 (+8 −19, p 0.052) | 80/90 (+1 −2, p 1.000) | 12/450 |
|  | easy | 30 | 87.3 | -4.0 [-11.8, +3.8] | +5 / −7 | 0.434 | 26/30 (+3 −4, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 58.0 | -14.7 [-23.5, -5.9] | +4 / −16 | 0.003 | 14/30 (+3 −9, p 0.146) | 29/30 (+0 −1, p 1.000) | 0/150 |
|  | hard | 30 | 38.7 | -9.3 [-19.1, +0.4] | +5 / −15 | 0.093 | 10/30 (+2 −6, p 0.289) | 21/30 (+1 −1, p 1.000) | 12/150 |

