# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think` (results\peteroa_e3\eval_base).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| Base | total | 90 | 48.2 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 46/90 (+0 −0, p 1.000) | 64/90 (+0 −0, p 1.000) | 6/450 |
|  | easy | 30 | 78.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 25/30 (+0 −0, p 1.000) | 29/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 45.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 13/30 (+0 −0, p 1.000) | 22/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 20.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 8/30 (+0 −0, p 1.000) | 13/30 (+0 −0, p 1.000) | 5/150 |
| SFT mixto | total | 90 | 86.0 | +37.8 [+30.6, +44.9] | +63 / −1 | <0,001 | 75/90 (+32 −3, p <0,001) | 85/90 (+22 −1, p <0,001) | 14/450 |
|  | easy | 30 | 99.3 | +20.7 [+10.3, +31.0] | +13 / −0 | <0,001 | 30/30 (+5 −0, p 0.062) | 30/30 (+1 −0, p 1.000) | 0/150 |
|  | medium | 30 | 90.7 | +45.3 [+32.6, +58.1] | +25 / −1 | <0,001 | 26/30 (+15 −2, p 0.002) | 29/30 (+8 −1, p 0.039) | 1/150 |
|  | hard | 30 | 68.0 | +47.3 [+35.5, +59.1] | +25 / −0 | <0,001 | 19/30 (+12 −1, p 0.003) | 26/30 (+13 −0, p <0,001) | 13/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| Base | total | 90 | 65.6 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 61/90 (+0 −0, p 1.000) | 79/90 (+0 −0, p 1.000) | 22/450 |
|  | easy | 30 | 84.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 23/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 69.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 20/30 (+0 −0, p 1.000) | 28/30 (+0 −0, p 1.000) | 2/150 |
|  | hard | 30 | 42.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 18/30 (+0 −0, p 1.000) | 21/30 (+0 −0, p 1.000) | 20/150 |
| SFT mixto | total | 90 | 90.9 | +25.3 [+19.5, +31.2] | +55 / −1 | <0,001 | 80/90 (+20 −1, p <0,001) | 86/90 (+8 −1, p 0.039) | 2/450 |
|  | easy | 30 | 100.0 | +15.3 [+7.7, +23.0] | +13 / −0 | <0,001 | 30/30 (+7 −0, p 0.016) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 98.0 | +28.7 [+17.8, +39.6] | +19 / −0 | <0,001 | 28/30 (+8 −0, p 0.008) | 30/30 (+2 −0, p 0.500) | 0/150 |
|  | hard | 30 | 74.7 | +32.0 [+21.3, +42.7] | +23 / −1 | <0,001 | 22/30 (+5 −1, p 0.219) | 26/30 (+6 −1, p 0.125) | 2/150 |

