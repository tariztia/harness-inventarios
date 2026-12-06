# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` (results\peteroa_e3\eval_sft_visible_em).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| SFT visible | total | 90 | 47.1 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 47/89 (+0 −0, p 1.000) | 66/89 (+0 −0, p 1.000) | 16/449 |
|  | easy | 30 | 69.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 23/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 45.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 14/30 (+0 −0, p 1.000) | 23/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 26.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 10/29 (+0 −0, p 1.000) | 13/29 (+0 −0, p 1.000) | 15/149 |
| SFT tools | total | 90 | 83.3 | +36.2 [+29.6, +42.9] | +62 / −0 | <0,001 | 75/89 (+30 −2, p <0,001) | 82/89 (+16 −0, p <0,001) | 11/450 |
|  | easy | 30 | 100.0 | +30.7 [+20.1, +41.3] | +19 / −0 | <0,001 | 30/30 (+7 −0, p 0.016) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 88.0 | +42.7 [+31.3, +54.1] | +23 / −0 | <0,001 | 25/30 (+12 −1, p 0.003) | 30/30 (+7 −0, p 0.016) | 1/150 |
|  | hard | 30 | 62.0 | +35.3 [+22.9, +47.8] | +20 / −0 | <0,001 | 20/29 (+11 −1, p 0.006) | 22/29 (+9 −0, p 0.004) | 10/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| SFT visible | total | 90 | 85.6 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 76/90 (+0 −0, p 1.000) | 82/90 (+0 −0, p 1.000) | 2/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 95.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 29/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 61.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 17/30 (+0 −0, p 1.000) | 22/30 (+0 −0, p 1.000) | 2/150 |
| SFT tools | total | 90 | 87.1 | +1.6 [-1.1, +4.2] | +12 / −8 | 0.332 | 82/90 (+6 −0, p 0.031) | 82/90 (+0 −0, p 1.000) | 7/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 94.7 | -0.7 [-6.5, +5.1] | +3 / −5 | 1.000 | 30/30 (+1 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 66.7 | +5.3 [+0.0, +10.6] | +9 / −3 | 0.097 | 22/30 (+5 −0, p 0.062) | 22/30 (+0 −0, p 1.000) | 7/150 |

