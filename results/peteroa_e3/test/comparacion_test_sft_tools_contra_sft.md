# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` (results\peteroa_e3\test\test_sft_visible_em).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft | total | 90 | 49.6 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 44/90 (+0 −0, p 1.000) | 65/90 (+0 −0, p 1.000) | 22/450 |
|  | easy | 30 | 74.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 21/30 (+0 −0, p 1.000) | 29/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 48.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 14/30 (+0 −0, p 1.000) | 24/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 26.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 9/30 (+0 −0, p 1.000) | 12/30 (+0 −0, p 1.000) | 21/150 |
| sft_tools | total | 90 | 80.9 | +31.3 [+24.3, +38.4] | +54 / −1 | <0,001 | 72/90 (+29 −1, p <0,001) | 80/90 (+15 −0, p <0,001) | 9/450 |
|  | easy | 30 | 96.7 | +22.7 [+11.4, +33.9] | +16 / −1 | <0,001 | 30/30 (+9 −0, p 0.004) | 30/30 (+1 −0, p 1.000) | 0/150 |
|  | medium | 30 | 90.0 | +41.3 [+28.6, +54.1] | +21 / −0 | <0,001 | 26/30 (+12 −0, p <0,001) | 30/30 (+6 −0, p 0.031) | 0/150 |
|  | hard | 30 | 56.0 | +30.0 [+17.9, +42.1] | +17 / −0 | <0,001 | 16/30 (+8 −1, p 0.039) | 20/30 (+8 −0, p 0.008) | 9/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft | total | 90 | 85.1 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 79/90 (+0 −0, p 1.000) | 81/90 (+0 −0, p 1.000) | 4/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 94.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 61.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 19/30 (+0 −0, p 1.000) | 21/30 (+0 −0, p 1.000) | 4/150 |
| sft_tools | total | 90 | 85.6 | +0.4 [-2.0, +2.8] | +11 / −7 | 0.858 | 77/90 (+1 −3, p 0.625) | 81/90 (+1 −1, p 1.000) | 7/450 |
|  | easy | 30 | 99.3 | -0.7 [-2.0, +0.6] | +0 / −1 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 97.3 | +3.3 [-0.5, +7.1] | +5 / −1 | 0.188 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 60.0 | -1.3 [-7.3, +4.6] | +6 / −5 | 0.828 | 17/30 (+1 −3, p 0.625) | 21/30 (+1 −1, p 1.000) | 7/150 |

