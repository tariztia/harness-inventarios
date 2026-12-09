# Evaluación unificada de la Entrega 3 (Peteroa, 5 y 6 de diciembre)

Todos los caminos, evaluados con el mismo comando: las 90 instancias de `eval` (huella `efb77852…`), en `tools` y en `visible`, thinking, 4.096 tokens, 5 muestras, vLLM 0.34 y una H100. La cifra principal es el **pass@1 insesgado** (aciertos sobre las 5 muestras, promediado por instancia). Las pruebas son pareadas por instancia contra el base: cambio de signo exacta para pass@1 y McNemar para pass@5.

**Resultados en `test`:** [`test/README.md`](test/README.md). Los 9 modelos se midieron una sola vez, y test confirma todas las conclusiones de abajo.

## Resultados

**Condición `tools`** (la métrica principal del proyecto):

| Camino | Entrenado con | easy | medium | hard | **Total** | Δ frente al base | p | pass@5 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Base | — | 78,7 | 45,3 | 20,7 | **48,2** | — | — | 64/90 |
| SFT | `visible` E+M | 69,3 | 45,3 | 26,7 | **47,1** | −1,1 | 0,74 | 66/90 |
| SFT → GRPO | `visible` E+M | 75,3 | 45,3 | 28,0 | **49,6** | +1,3 | 0,70 | 64/90 |
| GRPO | `visible` E+M | 82,0 | 42,7 | 22,0 | **48,9** | +0,7 | 0,82 | 61/90 |
| SFT → DPO | `visible` E+M | 80,0 | 50,7 | 30,7 | **53,8** | +5,6 | 0,054 | 66/90 |
| SFT (todo) | `visible` E+M+H | 58,0 | 41,3 | 30,7 | **43,3** | −4,9 | 0,13 | 60/90 |
| SFT (todo) → GRPO M+H | `visible` E+M+H | 58,0 | 44,7 | 34,0 | **45,6** | −2,7 | 0,43 | 60/90 |
| SFT `tools` | `tools` E+M | 100,0 | 88,0 | 62,0 | **83,3** | **+35,1** | < 0,001 | 82/90 |
| SFT `tools` → DPO | `tools` E+M | 100,0 | 92,0 | 60,0 | **84,0** | **+35,8** | < 0,001 | 82/90 |
| SFT mixto¹ | `visible` + `tools` E+M+H | 99,3 | 90,7 | 68,0 | **86,0** | **+37,8** | < 0,001 | 85/90 |
| GRPO con vLLM² | `visible` E+M | 83,3 | 51,3 | 22,0 | **52,2** | +4,0 | 0,056 | 65/90 |

**Condición `visible`:**

| Camino | Entrenado con | easy | medium | hard | **Total** | Δ frente al base | p | pass@5 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Base | — | 84,7 | 69,3 | 42,7 | **65,6** | — | — | 79/90 |
| SFT | `visible` E+M | 100,0 | 95,3 | 61,3 | **85,6** | +20,0 | < 0,001 | 82/90 |
| SFT → GRPO | `visible` E+M | 100,0 | 96,0 | 60,0 | **85,3** | +19,8 | < 0,001 | 82/90 |
| GRPO | `visible` E+M | 91,3 | 72,7 | 48,0 | **70,7** | +5,1 | 0,079 | 81/90 |
| SFT → DPO | `visible` E+M | 100,0 | 97,3 | 63,3 | **86,9** | +21,3 | < 0,001 | 82/90 |
| SFT (todo) | `visible` E+M+H | 100,0 | 97,3 | 77,3 | **91,6** | +26,0 | < 0,001 | 88/90 |
| SFT (todo) → GRPO M+H | `visible` E+M+H | 100,0 | 97,3 | 72,7 | **90,0** | +24,4 | < 0,001 | 87/90 |
| SFT `tools` | `tools` E+M | 100,0 | 94,7 | 66,7 | **87,1** | +21,6 | < 0,001 | 82/90 |
| SFT `tools` → DPO | `tools` E+M | 100,0 | 93,3 | 63,3 | **85,6** | +20,0 | < 0,001 | 82/90 |
| SFT mixto¹ | `visible` + `tools` E+M+H | 100,0 | 98,0 | 74,7 | **90,9** | +25,3 | < 0,001 | 86/90 |
| GRPO con vLLM² | `visible` E+M | 87,3 | 58,0 | 38,7 | **61,3** | −4,2 | 0,13 | 80/90 |

¹ Trabajo 12561, entrenado después de medir test. Detalle en [`test/README.md`](test/README.md#sft-mixto-trabajo-12561-después-de-test).

² Trabajo 12601, el mismo GRPO desde el base pero generando con vLLM: 380 pasos en vez de 45. Entrenado después de medir test. Detalle en [`test/README.md`](test/README.md#grpo-con-vllm-trabajo-12601-después-de-test).

pass@1 insesgado en %. Para los caminos E+M, hard es un nivel no visto.

**Comparaciones directas** (`comparacion_contra_sft.md`, `comparacion_grpo_contra_sft_todo.md`):

| Comparación | `tools` | `visible` |
|---|---:|---:|
| SFT → GRPO frente a SFT | +2,4 pp (p = 0,30) | −0,2 pp (p = 1) |
| SFT → DPO frente a SFT | **+6,7 pp (p = 0,001)** | +1,3 pp (p = 0,37) |
| SFT (todo) frente a SFT (E+M) | −3,8 pp (p = 0,16) | **+6,0 pp (p = 0,006)**; hard 61,3 → 77,3 |
| SFT (todo) → GRPO frente a SFT (todo) | +2,2 pp (p = 0,39) | −1,6 pp (p = 0,21) |
| SFT `tools` → DPO frente a SFT `tools` | +0,7 pp (p = 0,79) | −1,6 pp (p = 0,32) |

## Lectura

1. **Lo aprendido en `visible` no se transfiere a `tools`.** Ningún camino entrenado en `visible` mejora en `tools`: todos quedan entre 43 % y 54 %, con el base en 48 %. El SFT con hard incluso empeora en `tools` easy (58 % frente a 79 %). Para usar herramientas hay que entrenar con trazas de herramientas: el SFT `tools` sube +35 pp y además rinde 87 % en `visible`. **La transferencia funciona de `tools` a `visible`, pero no al revés.**
2. **GRPO no le suma al SFT, ni siquiera con hard.** La hipótesis del ciclo de iteración era que SFT → GRPO no ayudaba porque, sin hard, el 82 % de los grupos no tenía señal. Con SFT (todo) y GRPO medium + hard, los grupos sin señal bajan a ~61 % y la recompensa de entrenamiento sube de 0,71 a 0,80, pero en `eval` no hay ganancia (−1,6 pp en `visible`, p = 0,21). **La señal mejoró, pero el efecto no apareció: la hipótesis queda refutada con este presupuesto.** Lo que sí funcionó fue meter hard en el **SFT**: +16 pp en hard `visible` frente al SFT E+M.
3. **GRPO desde el base mejora poco:** +5,1 pp en `visible` (p = 0,079), lejos de los +20 pp del SFT con un presupuesto parecido.
4. **El DPO sobre el SFT** no cambia `visible` (+1,3 pp), pero sube `tools` en +6,7 pp frente al SFT (p = 0,001). Ojo: también alarga las respuestas (47 de 450 cortadas por tokens en `tools`, frente a 16 del SFT).
5. **Reward hacking:** no aparece en ninguna corrida, ni en las respuestas de entrenamiento de los GRPO ([`results/reward_hacking/`](../reward_hacking/README.md)).

## Presupuesto (minutos de H100 de entrenamiento)

| Camino | Minutos | Dentro del tope de 70 |
|---|---:|---|
| SFT | 13,6 | Sí |
| SFT → GRPO | 13,6 + 47,7 = 61,3 | Sí |
| GRPO | 61,8 | Sí |
| SFT → DPO | 13,6 + 2,2 = 15,8 | Sí |
| SFT (todo) | 21,4 | Sí |
| SFT (todo) → GRPO M+H | 21,4 + 65,2 = 86,6 | **No, se pasa 17 min** (corrida del ciclo de iteración) |
| SFT `tools` | 15,1 | Sí |
| SFT `tools` → DPO | 15,1 + 4,3 = 19,4 | Sí |
| SFT mixto | 46,3 | Sí |
| GRPO con vLLM (380 pasos) | 54,1 | Sí |

## Trabajos

| Trabajo | Qué hizo |
|---|---|
| 12464 | GRPO desde el base y DPO `visible`. Sus evaluaciones fallaron al arrancar vLLM (flashinfer) |
| 12465 | Evaluación del base, SFT y SFT → GRPO. Falló por lo mismo |
| 12466 | SFT `tools` y DPO `tools` ([`results/sft_dpo_tools_peteroa/`](../sft_dpo_tools_peteroa/README.md)) |
| 12467 | SFT con los tres niveles (`datos_combinados`: las mismas 1.666 trazas E+M del SFT de noviembre más 696 de hard) y GRPO medium + hard, 45 pasos |
| 12469 | Evaluación del base, SFT, SFT → GRPO, GRPO y DPO, con `VLLM_USE_FLASHINFER_SAMPLER=0` |
| 12502 y 12516 | `test_final` de los 9 modelos ([`test/`](test/README.md)) |
| 12501 | Completa la única respuesta que faltaba del SFT en `tools` (900/900). Las cifras no cambian |
| 12561 | SFT mixto (`visible` + `tools`, tres niveles): entrenamiento, eval y test (`eval_sft_mixto/`, `test/test_sft_mixto/`, `entrenamiento/sft_mixto/`, `reward_hacking_sft_mixto/`) |
| 12600 | Prueba corta de GRPO con vLLM (5 pasos): 9,8 s por paso, frente a ~82 con `transformers` |
| 12601 | GRPO desde el base con vLLM, 380 pasos: entrenamiento, eval y test (`eval_grpo_base_vllm/`, `test/test_grpo_base_vllm/`, `entrenamiento/grpo_base_vllm/`, `reward_hacking_grpo_vllm/`) |

## Archivos

| Archivo | Contenido |
|---|---|
| `eval_*/` | Rollouts, `report.md` y `summary.json` de cada camino (los de `tools` están en `results/sft_dpo_tools_peteroa/`) |
| `comparacion_*.md` y `.json` | Comparaciones pareadas (`scripts/compare_models.py`) |
| `entrenamiento/<camino>/` | Curvas, `log.jsonl`, `train_log.json` y `manifest.json`. Los GRPO incluyen `completions.jsonl` (1 de cada 4 respuestas de entrenamiento) |
| `adaptador_*.zip` (Git LFS) | Adaptadores de GRPO, DPO `visible`, SFT (todo) y SFT (todo) → GRPO. DPO se usa con `--init-adapter` del SFT E+M ([`results/sft_peteroa/`](../sft_peteroa/README.md)) |
| `slurm/` | `.sbatch` y logs de los trabajos 12464, 12465, 12467 y 12469 |
