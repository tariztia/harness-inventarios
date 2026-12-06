# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:sft_tools` (results\sft_dpo_tools_peteroa\eval_sft_tools).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `tools`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft_tools | total | 90 | 83.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 75/90 (+0 −0, p 1.000) | 82/90 (+0 −0, p 1.000) | 11/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 88.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 25/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 62.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 20/30 (+0 −0, p 1.000) | 22/30 (+0 −0, p 1.000) | 10/150 |
| dpo_tools | total | 90 | 84.0 | +0.7 [-2.6, +4.0] | +14 / −11 | 0.794 | 75/90 (+6 −6, p 1.000) | 82/90 (+1 −1, p 1.000) | 38/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 92.0 | +4.0 [-3.8, +11.8] | +9 / −4 | 0.416 | 29/30 (+5 −1, p 0.219) | 30/30 (+0 −0, p 1.000) | 4/150 |
|  | hard | 30 | 60.0 | -2.0 [-8.0, +4.0] | +5 / −7 | 0.670 | 16/30 (+1 −5, p 0.219) | 22/30 (+1 −1, p 1.000) | 34/150 |

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft_tools | total | 90 | 87.1 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 82/90 (+0 −0, p 1.000) | 82/90 (+0 −0, p 1.000) | 7/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 94.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 66.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 22/30 (+0 −0, p 1.000) | 22/30 (+0 −0, p 1.000) | 7/150 |
| dpo_tools | total | 90 | 85.6 | -1.6 [-4.1, +1.0] | +8 / −11 | 0.322 | 80/90 (+0 −2, p 0.500) | 82/90 (+0 −0, p 1.000) | 16/450 |
|  | easy | 30 | 100.0 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 93.3 | -1.3 [-5.5, +2.8] | +4 / −6 | 0.754 | 29/30 (+0 −1, p 1.000) | 30/30 (+0 −0, p 1.000) | 1/150 |
|  | hard | 30 | 63.3 | -3.3 [-9.9, +3.2] | +4 / −5 | 0.449 | 21/30 (+0 −1, p 1.000) | 22/30 (+0 −0, p 1.000) | 15/150 |

