# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think` (results\sft_peteroa\eval_base).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| base | total | 90 | 63.6 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 64/90 (+0 −0, p 1.000) | 80/90 (+0 −0, p 1.000) | 16/450 |
|  | easy | 30 | 83.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 26/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 66.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 25/30 (+0 −0, p 1.000) | 28/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 41.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 13/30 (+0 −0, p 1.000) | 22/30 (+0 −0, p 1.000) | 15/150 |
| sft | total | 90 | 84.4 | +20.9 [+15.5, +26.2] | +53 / −5 | <0,001 | 76/90 (+16 −4, p 0.012) | 81/90 (+2 −1, p 1.000) | 3/450 |
|  | easy | 30 | 99.3 | +16.0 [+9.1, +22.9] | +16 / −1 | <0,001 | 29/30 (+4 −1, p 0.375) | 30/30 (+0 −0, p 1.000) | 1/150 |
|  | medium | 30 | 97.3 | +31.3 [+20.3, +42.4] | +21 / −0 | <0,001 | 30/30 (+5 −0, p 0.062) | 30/30 (+2 −0, p 0.500) | 0/150 |
|  | hard | 30 | 56.7 | +15.3 [+6.8, +23.9] | +16 / −4 | 0.002 | 17/30 (+7 −3, p 0.344) | 21/30 (+0 −1, p 1.000) | 2/150 |
| sft_grpo | total | 90 | 85.3 | +21.8 [+16.8, +26.8] | +53 / −2 | <0,001 | 75/90 (+13 −2, p 0.007) | 81/90 (+2 −1, p 1.000) | 5/450 |
|  | easy | 30 | 100.0 | +16.7 [+10.1, +23.2] | +16 / −0 | <0,001 | 30/30 (+4 −0, p 0.125) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 94.0 | +28.0 [+18.1, +37.9] | +20 / −0 | <0,001 | 28/30 (+4 −1, p 0.375) | 30/30 (+2 −0, p 0.500) | 0/150 |
|  | hard | 30 | 62.0 | +20.7 [+11.8, +29.6] | +17 / −2 | <0,001 | 17/30 (+5 −1, p 0.219) | 21/30 (+0 −1, p 1.000) | 5/150 |

