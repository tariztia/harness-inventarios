# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:sft_visible_todo` (results\peteroa_e3\test\test_sft_visible_todo).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft_todo | total | 90 | 47.6 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 43/90 (+0 −0, p 1.000) | 64/90 (+0 −0, p 1.000) | 31/450 |
|  | easy | 30 | 67.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 19/30 (+0 −0, p 1.000) | 28/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 46.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 16/30 (+0 −0, p 1.000) | 21/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 28.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 8/30 (+0 −0, p 1.000) | 15/30 (+0 −0, p 1.000) | 31/150 |
| sft_todo_grpo | total | 90 | 47.1 | -0.4 [-5.1, +4.2] | +24 / −24 | 0.926 | 44/90 (+12 −11, p 1.000) | 61/90 (+5 −8, p 0.581) | 29/450 |
|  | easy | 30 | 68.7 | +1.3 [-8.4, +11.1] | +11 / −10 | 0.894 | 22/30 (+6 −3, p 0.508) | 26/30 (+2 −4, p 0.688) | 0/150 |
|  | medium | 30 | 41.3 | -5.3 [-13.3, +2.6] | +6 / −10 | 0.265 | 13/30 (+3 −6, p 0.508) | 21/30 (+1 −1, p 1.000) | 0/150 |
|  | hard | 30 | 31.3 | +2.7 [-3.5, +8.8] | +7 / −4 | 0.546 | 9/30 (+3 −2, p 1.000) | 14/30 (+2 −3, p 1.000) | 29/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft_todo | total | 90 | 90.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 85/90 (+0 −0, p 1.000) | 86/90 (+0 −0, p 1.000) | 3/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 97.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 72.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 25/30 (+0 −0, p 1.000) | 26/30 (+0 −0, p 1.000) | 3/150 |
| sft_todo_grpo | total | 90 | 91.8 | +1.8 [-0.5, +4.1] | +9 / −4 | 0.189 | 79/90 (+0 −6, p 0.031) | 88/90 (+3 −1, p 0.625) | 0/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 98.7 | +1.3 [-1.9, +4.6] | +2 / −1 | 0.750 | 29/30 (+0 −1, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 76.7 | +4.0 [-2.1, +10.1] | +7 / −3 | 0.295 | 20/30 (+0 −5, p 0.062) | 28/30 (+3 −1, p 0.625) | 0/150 |

