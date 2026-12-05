# Comparación pareada de la Entrega 2 con pass@1 insesgado

Recalcula las evaluaciones de Peteroa de noviembre (base, SFT y SFT → GRPO; `visible`, 90 instancias de `eval`, 5 muestras) con el **pass@1 insesgado**, que usa las 5 muestras de cada instancia (Chen et al., 2021). Lo pidió el ayudante en la corrección de la Entrega 2. No se volvió a correr ningún modelo: sale de los mismos rollouts.

```bash
python scripts/compare_models.py results/sft_peteroa/eval_base results/sft_peteroa/eval_sft \
    results/sft_grpo_peteroa/eval_sft_grpo --labels base sft sft_grpo --out results/comparacion_e2/contra_base.md
python scripts/compare_models.py results/sft_peteroa/eval_sft results/sft_grpo_peteroa/eval_sft_grpo \
    --labels sft sft_grpo --out results/comparacion_e2/grpo_contra_sft.md
```

| Modelo | pass@1 insesgado | Δ frente al base [IC95] | p (cambio de signo) | pass@1 muestra 0 (p McNemar) | Cortados por tokens |
|---|---:|---:|---:|---:|---:|
| Base | 63,6 % | — | — | 64/90 | 16/450 |
| SFT | 84,4 % | +20,9 pp [+15,5, +26,2] | < 0,001 | 76/90 (0,012) | 3/450 |
| SFT → GRPO | 85,3 % | +21,8 pp [+16,8, +26,8] | < 0,001 | 75/90 (0,007) | 5/450 |

**Hard (no entrenado):**

| Modelo | pass@1 insesgado | Δ frente al base | p insesgado | p con la muestra 0 |
|---|---:|---:|---:|---:|
| Base | 41,3 % | — | — | — |
| SFT | 56,7 % | +15,3 pp [+6,8, +23,9] | 0,002 | 0,344 |
| SFT → GRPO | 62,0 % | +20,7 pp [+11,8, +29,6] | < 0,001 | 0,219 |

**SFT → GRPO frente al SFT:** +0,9 pp [−1,9, +3,7], p = 0,64. Sigue sin diferencia.

**Qué cambia:** con la muestra 0 sola, la mejora en hard no era significativa (p = 0,34). Con las 5 muestras sí lo es (p = 0,002): el SFT generaliza a hard, que no vio al entrenar. El estimador insesgado tiene menos varianza, como anticipó el ayudante.

**Truncamiento:** de los fallos del base, 16 de 450 muestras se cortan por el tope de 4.096 tokens, y 15 de esas 16 son de hard. Esa parte de la diferencia en hard viene de que el base no termina de responder, no de que razone mal. El SFT y SFT → GRPO casi no se cortan (3 y 5 de 450).

Las tablas completas, por nivel y con McNemar de pass@5, están en `contra_base.md` y `grpo_contra_sft.md`, con sus `.json`.
