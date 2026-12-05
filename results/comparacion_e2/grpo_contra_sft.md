# Comparación pareada contra la referencia

Referencia: `Qwen/Qwen3-1.7B+think+lora:sft_visible_em` (results\sft_peteroa\eval_sft).

- **pass@1 (todas)**: aciertos de cada instancia sobre sus muestras, promediado (estimador insesgado). Δ en puntos porcentuales con IC95 pareado; p exacto de la prueba de cambio de signo por instancia. `+`/`−`: instancias en que el modelo mejora o empeora su tasa.
- **pass@1 (muestra 0)** y **pass@5**: instancias ganadas y perdidas frente a la referencia, con McNemar exacto.
- **Cortados**: fallos por llegar al tope de tokens, sobre todas las muestras. No son errores de razonamiento.
- Sin corrección por multiplicidad.

## Condición `visible`

| Modelo | Nivel | Inst. | pass@1 (todas) % | Δ pp [IC95] | +/− | p | pass@1 (muestra 0) | pass@5 | Cortados |
|---|---|---|---|---|---|---|---|---|---|
| sft | total | 90 | 84.4 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 76/90 (+0 −0, p 1.000) | 81/90 (+0 −0, p 1.000) | 3/450 |
|  | easy | 30 | 99.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 29/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 1/150 |
|  | medium | 30 | 97.3 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 30/30 (+0 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 56.7 | +0.0 [+0.0, +0.0] | +0 / −0 | 1.000 | 17/30 (+0 −0, p 1.000) | 21/30 (+0 −0, p 1.000) | 2/150 |
| sft_grpo | total | 90 | 85.3 | +0.9 [-1.9, +3.7] | +8 / −6 | 0.644 | 75/90 (+3 −4, p 1.000) | 81/90 (+0 −0, p 1.000) | 5/450 |
|  | easy | 30 | 100.0 | +0.7 [-0.6, +2.0] | +1 / −0 | 1.000 | 30/30 (+1 −0, p 1.000) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | medium | 30 | 94.0 | -3.3 [-8.0, +1.3] | +1 / −4 | 0.312 | 28/30 (+0 −2, p 0.500) | 30/30 (+0 −0, p 1.000) | 0/150 |
|  | hard | 30 | 62.0 | +5.3 [-1.2, +11.8] | +6 / −2 | 0.172 | 17/30 (+2 −2, p 1.000) | 21/30 (+0 −0, p 1.000) | 5/150 |

