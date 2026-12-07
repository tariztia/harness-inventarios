# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:sft_tools` (results\peteroa_e3\test\test_sft_tools).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft_tools | total | 90 | 80.9 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 72/90 (+0 −0, p 1.000) | 80/90 (+0 −0, p 1.000) | 9/450 |
|  | easy | 30 | 96.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 90.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 26/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 56.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 16/30 (+0 −0, p 1.000) | 20/30 (+0 −0, p 1.000) | 9/150 |
| dpo_tools | total | 90 | 82.2 | +1.3 [-1.7, +4.4] | +14 / −11 | 0.477 | 73/90 (+5 −4, p 1.000) | 79/90 (+0 −1, p 1.000) | 21/450 |
|  | easy | 30 | 95.3 | -1.3 [-5.1, +2.4] | +2 / −3 | 0.750 | 29/30 (+0 −1, p 1.000) | 29/30 (+0 −1, p 1.000) | 0/150 |
|  | medium | 30 | 90.7 | +0.7 [-5.7, +7.0] | +4 / −5 | 1.000 | 27/30 (+3 −2, p 1.000) | 30/30 (+0 −0, p 1.000) | 2/150 |
|  | hard | 30 | 60.7 | +4.7 [-0.5, +9.9] | +8 / −3 | 0.146 | 17/30 (+2 −1, p 1.000) | 20/30 (+0 −0, p 1.000) | 19/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft_tools | total | 90 | 85.6 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 77/90 (+0 −0, p 1.000) | 81/90 (+0 −0, p 1.000) | 7/450 |
|  | easy | 30 | 99.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 97.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 60.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 17/30 (+0 −0, p 1.000) | 21/30 (+0 −0, p 1.000) | 7/150 |
| dpo_tools | total | 90 | 84.4 | -1.1 [-3.8, +1.5] | +7 / −11 | 0.523 | 77/90 (+3 −3, p 1.000) | 80/90 (+0 −1, p 1.000) | 24/450 |
|  | easy | 30 | 97.3 | -2.0 [-4.2, +0.2] | +0 / −3 | 0.250 | 29/30 (+0 −1, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 94.0 | -3.3 [-8.3, +1.7] | +2 / −5 | 0.344 | 29/30 (+0 −1, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 62.0 | +2.0 [-3.7, +7.7] | +5 / −3 | 0.672 | 19/30 (+3 −1, p 0.625) | 20/30 (+0 −1, p 1.000) | 24/150 |

