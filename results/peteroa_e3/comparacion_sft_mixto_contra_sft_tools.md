# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:sft_tools` (results\sft_dpo_tools_peteroa\eval_sft_tools).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| SFT tools | total | 90 | 83.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 75/90 (+0 −0, p 1.000) | 82/90 (+0 −0, p 1.000) | 11/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 88.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 25/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 62.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 20/30 (+0 −0, p 1.000) | 22/30 (+0 −0, p 1.000) | 10/150 |
| SFT mixto | total | 90 | 86.0 | +2.7 [-0.7, +6.0] | +14 / −6 | 0.157 | 75/90 (+7 −7, p 1.000) | 85/90 (+4 −1, p 0.375) | 14/450 |
|  | easy | 30 | 99.3 | -0.7 [-2.0, +0.6] | +0 / −1 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 90.7 | +2.7 [-3.5, +8.8] | +7 / −3 | 0.533 | 26/30 (+4 −3, p 1.000) | 29/30 (+0 −1, p 1.000) | 1/150 |
|  | hard | 30 | 68.0 | +6.0 [-1.8, +13.8] | +7 / −2 | 0.195 | 19/30 (+3 −4, p 1.000) | 26/30 (+4 −0, p 0.125) | 13/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| SFT tools | total | 90 | 87.1 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 82/90 (+0 −0, p 1.000) | 82/90 (+0 −0, p 1.000) | 7/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 94.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 66.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 22/30 (+0 −0, p 1.000) | 22/30 (+0 −0, p 1.000) | 7/150 |
| SFT mixto | total | 90 | 90.9 | +3.8 [+0.3, +7.3] | +15 / −4 | 0.048 | 80/90 (+3 −5, p 0.727) | 86/90 (+5 −1, p 0.219) | 2/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 98.0 | +3.3 [-0.9, +7.6] | +6 / −2 | 0.234 | 28/30 (+0 −2, p 0.500) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 74.7 | +8.0 [-1.5, +17.5] | +9 / −2 | 0.146 | 22/30 (+3 −3, p 1.000) | 26/30 (+5 −1, p 0.219) | 2/150 |

