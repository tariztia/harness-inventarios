# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:sft_visible_todo` (results\peteroa_e3\eval_sft_visible_todo).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| SFT todo | total | 90 | 43.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 41/90 (+0 −0, p 1.000) | 60/90 (+0 −0, p 1.000) | 25/450 |
|  | easy | 30 | 58.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 19/30 (+0 −0, p 1.000) | 27/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 41.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 13/30 (+0 −0, p 1.000) | 18/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 30.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 9/30 (+0 −0, p 1.000) | 15/30 (+0 −0, p 1.000) | 24/150 |
| SFT mixto | total | 90 | 86.0 | +42.7 [+35.2, +50.1] | +66 / −0 | <0,001 | 75/90 (+35 −1, p <0,001) | 85/90 (+25 −0, p <0,001) | 14/450 |
|  | easy | 30 | 99.3 | +41.3 [+29.0, +53.6] | +22 / −0 | <0,001 | 30/30 (+11 −0, p <0,001) | 30/30 (+3 −0, p 0.250) | 0/150 |
|  | medium | 30 | 90.7 | +49.3 [+34.8, +63.9] | +22 / −0 | <0,001 | 26/30 (+14 −1, p <0,001) | 29/30 (+11 −0, p <0,001) | 1/150 |
|  | hard | 30 | 68.0 | +37.3 [+25.6, +49.0] | +22 / −0 | <0,001 | 19/30 (+10 −0, p 0.002) | 26/30 (+11 −0, p <0,001) | 13/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| SFT todo | total | 90 | 91.6 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 85/90 (+0 −0, p 1.000) | 88/90 (+0 −0, p 1.000) | 1/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 97.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 77.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 25/30 (+0 −0, p 1.000) | 28/30 (+0 −0, p 1.000) | 1/150 |
| SFT mixto | total | 90 | 90.9 | -0.7 [-3.0, +1.7] | +6 / −8 | 0.716 | 80/90 (+0 −5, p 0.062) | 86/90 (+0 −2, p 0.500) | 2/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 98.0 | +0.7 [-2.8, +4.2] | +2 / −2 | 1.000 | 28/30 (+0 −2, p 0.500) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 74.7 | -2.7 [-8.8, +3.5] | +4 / −6 | 0.533 | 22/30 (+0 −3, p 0.250) | 26/30 (+0 −2, p 0.500) | 2/150 |

