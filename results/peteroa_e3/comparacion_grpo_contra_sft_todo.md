# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:sft_visible_todo` (results\peteroa_e3\eval_sft_visible_todo).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft_todo | total | 90 | 43.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 41/90 (+0 −0, p 1.000) | 60/90 (+0 −0, p 1.000) | 25/450 |
|  | easy | 30 | 58.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 19/30 (+0 −0, p 1.000) | 27/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 41.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 13/30 (+0 −0, p 1.000) | 18/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 30.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 9/30 (+0 −0, p 1.000) | 15/30 (+0 −0, p 1.000) | 24/150 |
| sft_todo_grpo | total | 90 | 45.6 | +2.2 [-2.3, +6.8] | +27 / −21 | 0.391 | 40/90 (+10 −11, p 1.000) | 60/90 (+8 −8, p 1.000) | 20/450 |
|  | easy | 30 | 58.0 | -0.0 [-7.7, +7.7] | +10 / −9 | 1.000 | 17/30 (+3 −5, p 0.727) | 25/30 (+1 −3, p 0.625) | 1/150 |
|  | medium | 30 | 44.7 | +3.3 [-5.9, +12.6] | +9 / −6 | 0.585 | 13/30 (+3 −3, p 1.000) | 20/30 (+4 −2, p 0.688) | 2/150 |
|  | hard | 30 | 34.0 | +3.3 [-3.2, +9.9] | +8 / −6 | 0.441 | 10/30 (+4 −3, p 1.000) | 15/30 (+3 −3, p 1.000) | 17/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft_todo | total | 90 | 91.6 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 85/90 (+0 −0, p 1.000) | 88/90 (+0 −0, p 1.000) | 1/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 97.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 77.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 25/30 (+0 −0, p 1.000) | 28/30 (+0 −0, p 1.000) | 1/150 |
| sft_todo_grpo | total | 90 | 90.0 | -1.6 [-3.6, +0.5] | +5 / −12 | 0.213 | 80/90 (+1 −6, p 0.125) | 87/90 (+1 −2, p 1.000) | 3/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 97.3 | +0.0 [-2.7, +2.7] | +2 / −2 | 1.000 | 28/30 (+0 −2, p 0.500) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 72.7 | -4.7 [-10.2, +0.9] | +3 / −10 | 0.170 | 22/30 (+1 −4, p 0.375) | 27/30 (+1 −2, p 1.000) | 3/150 |

