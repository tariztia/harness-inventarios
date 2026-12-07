# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think` (results\peteroa_e3\test\test_base).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| Base | total | 90 | 44.9 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 38/90 (+0 −0, p 1.000) | 61/90 (+0 −0, p 1.000) | 7/450 |
|  | easy | 30 | 68.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 20/30 (+0 −0, p 1.000) | 28/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 42.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 15/30 (+0 −0, p 1.000) | 20/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 23.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 3/30 (+0 −0, p 1.000) | 13/30 (+0 −0, p 1.000) | 6/150 |
| SFT mixto | total | 90 | 86.4 | +41.6 [+34.4, +48.8] | +69 / −1 | <0,001 | 77/90 (+40 −1, p <0,001) | 84/90 (+23 −0, p <0,001) | 13/450 |
|  | easy | 30 | 100.0 | +31.3 [+19.8, +42.9] | +20 / −0 | <0,001 | 30/30 (+10 −0, p 0.002) | 30/30 (+2 −0, p 0.500) | 0/150 |
|  | medium | 30 | 91.3 | +48.7 [+36.7, +60.7] | +26 / −1 | <0,001 | 27/30 (+13 −1, p 0.002) | 30/30 (+10 −0, p 0.002) | 0/150 |
|  | hard | 30 | 68.0 | +44.7 [+31.3, +58.0] | +23 / −0 | <0,001 | 20/30 (+17 −0, p <0,001) | 24/30 (+11 −0, p <0,001) | 13/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| Base | total | 90 | 67.1 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 60/90 (+0 −0, p 1.000) | 80/90 (+0 −0, p 1.000) | 20/450 |
|  | easy | 30 | 87.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 24/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 68.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 22/30 (+0 −0, p 1.000) | 29/30 (+0 −0, p 1.000) | 5/150 |
|  | hard | 30 | 46.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 14/30 (+0 −0, p 1.000) | 21/30 (+0 −0, p 1.000) | 15/150 |
| SFT mixto | total | 90 | 91.8 | +24.7 [+19.1, +30.3] | +53 / −0 | <0,001 | 81/90 (+24 −3, p <0,001) | 88/90 (+8 −0, p 0.008) | 4/450 |
|  | easy | 30 | 100.0 | +12.7 [+5.8, +19.6] | +11 / −0 | <0,001 | 30/30 (+6 −0, p 0.031) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 98.7 | +30.7 [+19.6, +41.7] | +19 / −0 | <0,001 | 28/30 (+7 −1, p 0.070) | 30/30 (+1 −0, p 1.000) | 0/150 |
|  | hard | 30 | 76.7 | +30.7 [+21.1, +40.2] | +23 / −0 | <0,001 | 23/30 (+11 −2, p 0.022) | 28/30 (+7 −0, p 0.016) | 4/150 |

