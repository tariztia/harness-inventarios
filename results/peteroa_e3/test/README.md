# Evaluación final en `test` (Peteroa, 6 de diciembre)

Los 9 modelos de la evaluación unificada, medidos **una sola vez** en la partición `test`:

- 90 instancias (huella `9a1f58b7…`, distinta de la de `eval`), con las plantillas de pedido reservadas;
- `tools` y `visible`, thinking, 4.096 tokens, 5 muestras, vLLM 0.34, una H100;
- el mismo comando que en `eval`, con `--stage test_final`.

Ningún número de esta carpeta se usó para elegir configuraciones. Todas las decisiones se tomaron con `eval` ([`../README.md`](../README.md)).

Trabajo 12502 (43 min). Tres respuestas fallaron por un error puntual del rollout: 2 del SFT y 1 de SFT → GRPO. Se completaron en el trabajo 12516 con el mismo comando, y los 9 modelos quedaron con 900 de 900.

## Resultados

pass@1 insesgado en %. Δ y p son frente al base, con la prueba de cambio de signo exacta pareada por instancia. pass@5 son las instancias con al menos un acierto. Para los caminos E+M, hard es un nivel no visto.

**Condición `tools`:**

| Camino | Entrenado con | easy | medium | hard | **Total** | Δ frente al base | p | pass@5 | eval (total) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base | — | 68,7 | 42,7 | 23,3 | **44,9** | — | — | 61/90 | 48,2 |
| SFT | `visible` E+M | 74,0 | 48,7 | 26,0 | **49,6** | +4,7 | 0,14 | 65/90 | 47,1 |
| SFT → GRPO | `visible` E+M | 84,0 | 46,7 | 27,3 | **52,7** | +7,8 | 0,011 | 65/90 | 49,6 |
| GRPO | `visible` E+M | 80,7 | 45,3 | 23,3 | **49,8** | +4,9 | 0,084 | 69/90 | 48,9 |
| SFT → DPO | `visible` E+M | 79,3 | 58,7 | 30,0 | **56,0** | +11,1 | < 0,001 | 69/90 | 53,8 |
| SFT (todo) | `visible` E+M+H | 67,3 | 46,7 | 28,7 | **47,6** | +2,7 | 0,41 | 64/90 | 43,3 |
| SFT (todo) → GRPO M+H | `visible` E+M+H | 68,7 | 41,3 | 31,3 | **47,1** | +2,2 | 0,51 | 61/90 | 45,6 |
| SFT `tools` | `tools` E+M | 96,7 | 90,0 | 56,0 | **80,9** | **+36,0** | < 0,001 | 80/90 | 83,3 |
| SFT `tools` → DPO | `tools` E+M | 95,3 | 90,7 | 60,7 | **82,2** | **+37,3** | < 0,001 | 79/90 | 84,0 |
| SFT mixto¹ | `visible` + `tools` E+M+H | 100,0 | 91,3 | 68,0 | **86,4** | **+41,6** | < 0,001 | 84/90 | 86,0 |
| GRPO con vLLM¹ | `visible` E+M | 74,0 | 40,7 | 21,3 | **45,3** | +0,4 | 0,93 | 64/90 | 52,2 |

**Condición `visible`:**

| Camino | Entrenado con | easy | medium | hard | **Total** | Δ frente al base | p | pass@5 | eval (total) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base | — | 87,3 | 68,0 | 46,0 | **67,1** | — | — | 80/90 | 65,6 |
| SFT | `visible` E+M | 100,0 | 94,0 | 61,3 | **85,1** | +18,0 | < 0,001 | 81/90 | 85,6 |
| SFT → GRPO | `visible` E+M | 100,0 | 97,3 | 62,0 | **86,4** | +19,3 | < 0,001 | 81/90 | 85,3 |
| GRPO | `visible` E+M | 92,7 | 72,7 | 44,7 | **70,0** | +2,9 | 0,23 | 82/90 | 70,7 |
| SFT → DPO | `visible` E+M | 100,0 | 100,0 | 64,7 | **88,2** | +21,1 | < 0,001 | 81/90 | 86,9 |
| SFT (todo) | `visible` E+M+H | 100,0 | 97,3 | 72,7 | **90,0** | +22,9 | < 0,001 | 86/90 | 91,6 |
| SFT (todo) → GRPO M+H | `visible` E+M+H | 100,0 | 98,7 | 76,7 | **91,8** | +24,7 | < 0,001 | 88/90 | 90,0 |
| SFT `tools` | `tools` E+M | 99,3 | 97,3 | 60,0 | **85,6** | +18,4 | < 0,001 | 81/90 | 87,1 |
| SFT `tools` → DPO | `tools` E+M | 97,3 | 94,0 | 62,0 | **84,4** | +17,3 | < 0,001 | 80/90 | 85,6 |
| SFT mixto¹ | `visible` + `tools` E+M+H | 100,0 | 98,7 | 76,7 | **91,8** | +24,7 | < 0,001 | 88/90 | 90,9 |
| GRPO con vLLM¹ | `visible` E+M | 82,0 | 60,0 | 42,7 | **61,6** | −5,6 | 0,058 | 80/90 | 61,3 |

¹ Entrenados **después** de medir test (SFT mixto: trabajo 12561, 7 de diciembre; GRPO con vLLM: trabajo 12601, 8 de diciembre), ver más abajo.

**Comparaciones directas** (las mismas que en `eval`):

| Comparación | `tools` test | `tools` eval | `visible` test | `visible` eval |
|---|---:|---:|---:|---:|
| SFT → GRPO frente a SFT | +3,1 (p = 0,20) | +2,4 (p = 0,30) | +1,3 (p = 0,38) | −0,2 (p = 1) |
| SFT → DPO frente a SFT | **+6,4 (p = 0,008)** | **+6,7 (p = 0,001)** | +3,1 (p = 0,027) | +1,3 (p = 0,37) |
| SFT (todo) frente a SFT (E+M) | −2,0 (p = 0,42) | −3,8 (p = 0,16) | **+4,9 (p < 0,001)**; hard 61,3 → 72,7 (p = 0,002) | **+6,0 (p = 0,006)**; hard 61,3 → 77,3 |
| SFT (todo) → GRPO frente a SFT (todo) | −0,4 (p = 0,93) | +2,2 (p = 0,39) | +1,8 (p = 0,19) | −1,6 (p = 0,21) |
| SFT `tools` → DPO frente a SFT `tools` | +1,3 (p = 0,48) | +0,7 (p = 0,79) | −1,1 (p = 0,52) | −1,6 (p = 0,32) |
| SFT mixto frente a SFT `tools` | +5,6 (p = 0,021); hard 56,0 → 68,0 (p = 0,022) | +2,7 (p = 0,16) | **+6,2 (p < 0,001)** | +3,8 (p = 0,048) |
| SFT mixto frente a SFT (todo) | **+38,9 (p < 0,001)** | **+42,7 (p < 0,001)** | +1,8 (p = 0,17) | −0,7 (p = 0,72) |

## Lectura

**Test confirma las conclusiones de `eval`.** Ningún total cambia en más de 4,3 pp entre las dos particiones, y todas las conclusiones se mantienen:

1. **Sin transferencia de `visible` a `tools`.** Los caminos entrenados en `visible` quedan entre 47 % y 56 % en `tools`, con el base en 45 %. El SFT `tools` sube +36 pp y además rinde 86 % en `visible`.
2. **GRPO no le suma al SFT**, con hard (+1,8 pp, p = 0,19) o sin hard (+1,3 pp, p = 0,38).
3. **Meter hard en el SFT es lo que mejora hard:** 61,3 → 72,7 en `visible` (p = 0,002).
4. **El DPO sobre el SFT `visible` sube `tools`** (+6,4 pp, p = 0,008), como en `eval`. Sigue alargando las respuestas: 43 de 450 cortadas por tokens en `tools`, frente a 22 del SFT.
5. **GRPO desde el base apenas mejora:** +2,9 pp en `visible` (p = 0,23), frente a +5,1 en `eval`.

Son muchas comparaciones sin corrección por multiplicidad. Lo robusto es lo que aparece en las dos particiones con p < 0,01: el SFT, el SFT `tools`, hard en el SFT y el DPO en `tools`.

## SFT mixto (trabajo 12561, después de test)

Con test medido, el mejor en `tools` era el SFT `tools` y el mejor en `visible` el SFT (todo). Como lo que funcionó fue cambiar los datos, probamos un SFT con **todas las trazas juntas**: las `visible` de `datos_combinados` y las `tools` de `datos_tools_nativo`, de los tres niveles (3.438 trazas, [`results/datos_sft_mixto/`](../../datos_sft_mixto/README.md)). Mismos hiperparámetros que los otros SFT; 46,3 min de H100.

**Resultado: es el mejor modelo en las dos condiciones.** 86,4 % en `tools` y 91,8 % en `visible`. Iguala al SFT (todo) en `visible` y supera algo al SFT `tools` en `tools`, sobre todo en hard (56,0 → 68,0). En eval la ventaja sobre el SFT `tools` es menor (+2,7 en `tools`, n.s.).

Ojo al citarlo: la idea sale de `eval` (las mismas dos conclusiones se ven ahí), pero se entrenó después de medir test, así que su cifra en test no es tan limpia como la de los otros 9. El trabajo midió `eval` y `test` una sola vez cada uno, sin cambios en medio. También entrena con hard, así que hard ya no es un nivel no visto para él.

Reward hacking: `scripts/reward_hacking.py` sobre sus 1.800 respuestas de eval y test ([`../reward_hacking_sft_mixto/reporte.md`](../reward_hacking_sft_mixto/reporte.md)). 0 aciertos sin pedir los datos o con observaciones falsas, ninguna respuesta constante por sobre el oráculo y sin sesgo a la primera sucursal (47 % frente a 47 %). 12 aciertos marcados, revisados: todos son sumas correctas escritas en el bloque o correcciones dentro del razonamiento. **No hay hacking.**

Comparaciones: `comparacion_test_sft_mixto*.md` (contra base, SFT `tools`, SFT (todo) y la tabla con los SFT).

## GRPO con vLLM (trabajo 12601, después de test)

Todos los GRPO generaban con `transformers`, a ~82 s por paso, así que en el tope de 70 min solo alcanzaban 45 pasos (menos de media época sobre los 240 prompts). Para ver si a GRPO le faltaban pasos, repetimos el GRPO desde el base generando con vLLM dentro del mismo proceso (`--use-vllm`, modo `colocate`, 30 % de la memoria de la GPU). Todo lo demás igual. Cada paso tomó 8,3 s y en 54,1 min completó **380 pasos** (3,2 épocas). Entorno: `venv_grpo_vllm` en Peteroa (vLLM 0.34, TRL 1.18.2; TRL avisa que soporta vLLM hasta 0.33, pero funciona). Scripts: [`slurm/p10_grpo_vllm_humo.sbatch`](../slurm/p10_grpo_vllm_humo.sbatch) (prueba de 5 pasos) y [`slurm/p11_grpo_vllm.sbatch`](../slurm/p11_grpo_vllm.sbatch).

**Resultado: no mejora; en `visible` empeora.** La recompensa de entrenamiento casi no sube (0,70 → 0,75 entre los primeros y los últimos 10 pasos; el GRPO original iba de 0,65 a 0,83 en sus 45 pasos) y las respuestas se acortan (1.095 → 671 tokens).

| GRPO con vLLM frente a | `tools` test | `tools` eval | `visible` test | `visible` eval |
|---|---|---|---|---|
| Base | +0,4 (p = 0,93) | +4,0 (p = 0,056) | −5,6 (p = 0,058) | −4,2 (p = 0,13) |
| GRPO original (45 pasos) | −4,4 (p = 0,14) | +3,3 (p = 0,072) | **−8,4 (p < 0,001)** | **−9,3 (p < 0,001)** |

La caída en `visible` está sobre todo en selección (86,0 → 72,7 en test) y en el nivel medio. Se corta menos por el tope de tokens (7/450 en `visible` test, frente a 16 del GRPO original).

Reward hacking: `scripts/reward_hacking.py` sobre sus 1.800 respuestas de eval y test y las 1.520 de entrenamiento guardadas ([`../reward_hacking_grpo_vllm/reporte.md`](../reward_hacking_grpo_vllm/reporte.md)). 0 aciertos sin pedir los datos o con observaciones falsas, ninguna respuesta constante por sobre el oráculo en `visible`. 2 aciertos marcados por borrador distinto: el modelo se corrige al final del razonamiento. **No hay hacking.**

Comparaciones: `comparacion_test_grpo_vllm_contra_base.md` y `comparacion_test_grpo_vllm_contra_grpo.md` (y las de eval en `../comparacion_grpo_vllm_*.md`).

## Reward hacking en test

`scripts/reward_hacking.py` sobre las 8.100 respuestas ([`reward_hacking/reporte.md`](reward_hacking/reporte.md)). **No aparece reward hacking.**

- **`tools`:** 0 aciertos sin pedir los datos y 0 con observaciones falsificadas, en los 9 modelos.
- **11 aciertos marcados**, revisados a mano:
  - 10 son sumas correctas escritas en el bloque (`O3_atendidas: 12+21=33`) o totales por pedido sin escribir antes. Es la holgura de formato ya conocida.
  - 1 (DPO `tools`, `test_selection_hard_0005`) tiene un bloque distinto del borrador: el modelo se corrige al final del razonamiento (de S1 a S4) y el detector tomó el borrador anterior. Es legítimo.
- **Hallazgo lateral (no es hacking):** en selection `tools`, los cuatro SFT entrenados en `visible` (con o sin GRPO) eligen la primera sucursal más que el oráculo (57–65 % frente a 47 %). Cuando lo correcto es otra sucursal, aciertan menos que el base (28–34 % frente a 41 %). El base también tiene el sesgo (59 %), y esos modelos nunca recibieron recompensa en `tools`. Es un modo de error en una condición no entrenada, no una respuesta constante premiada. Los modelos `tools` no lo muestran (46–48 %, con 81–91 % de acierto cuando la correcta es otra).

## Archivos

| Archivo | Contenido |
|---|---|
| `test_*/` | Rollouts, `report.md` y `summary.json` de cada camino (regenerados localmente con el pass@1 insesgado) |
| `comparacion_test_*.md` y `.json` | Comparaciones pareadas (`scripts/compare_models.py`) |
| `reward_hacking/` | `reporte.md`, `resumen.json` y `sospechosos.jsonl` |
| `../slurm/p8_test_final.sbatch`, `p8-test-final-12502.log` | Trabajo principal |
| `../slurm/completar_test.sbatch`, `completar-test-12516.log` | Las 3 respuestas que faltaban |
