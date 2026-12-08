# Estado y plan para la Entrega 3

Corte: lunes 30 de noviembre de 2026. Entrega final: **miércoles 9 de diciembre, 23:59. No se acepta atraso.** Vale el 25 % del curso.

## Qué pide el enunciado

De [ProyectoCurso-2026.pdf](propuesta/ProyectoCurso-2026.pdf):

- **Paper** de 7 páginas como máximo, a doble columna y sin contar las referencias, con la plantilla del curso (LaTeX o Word, en la página del curso). Secciones obligatorias: introducción, revisión bibliográfica (al menos 2 trabajos), descripción del proyecto con **diagrama de bloques**, resultados, **ciclo de iteración**, conclusiones y referencias.
- **Poster** y un **video** con la presentación oral del poster.
- Los cinco caminos sobre el mismo entorno y con un **presupuesto de cómputo comparable**: base, solo SFT, SFT seguido de GRPO, solo GRPO y DPO.
- pass@1 y pass@k **por nivel de dificultad**, con varias semillas si se puede.
- Todos los resultados finales con la **versión final del verificador**.
- **Auditoría manual** de una muestra de trazas exitosas, como en SWE-Bench+, para estimar cuántos aciertos son genuinos.
- Somos del nivel 1 (métodos con código público, TRL). El enunciado pide para ese nivel un **estudio de sensibilidad (ablación)**, casos de prueba y visualizaciones.

## Dónde estamos

| Camino | Qué hay | Protocolo | Falta |
|---|---|---|---|
| 1. Base | Medido varias veces: 53/90 (Kaggle), 58/90 (línea base), 64/90 (Peteroa) | Varía | Un solo número de referencia, medido junto a los demás |
| 2. Solo SFT | pass@1 76/90, pass@5 81/90 ([resultados](../results/sft_peteroa/README.md)) | Peteroa, 5 muestras | Segunda semilla |
| 3. SFT → GRPO | pass@1 75/90, pass@5 81/90; sin diferencia con el SFT. El 82 % de los grupos no tiene señal ([resultados](../results/sft_grpo_peteroa/README.md)) | Peteroa, 5 muestras | Es el caso del ciclo de iteración (abajo) |
| 4. Solo GRPO | Piloto con dos semillas: pass@1 69/90 y 67/90 ([resultados](../results/grpo_kaggle/README.md)) | Kaggle T4, 1 muestra | En cola en Peteroa (trabajo 12464, 5-dic), easy + medium, 5 muestras |
| 5. DPO | pass@1 51/90 y 56/90, sin mejora sobre el base (p = 0,83 y 0,68) ([resultados](../results/dpo_kaggle/README.md)) | Kaggle T4, 1 muestra | DPO nuevo **sobre el SFT**, sin hard, en cola en Peteroa (trabajo 12464, 5-dic) |

## Resultados de la evaluación unificada (6 de diciembre)

Todos los caminos están entrenados y evaluados en `eval`, en `tools` y en `visible`: [`results/peteroa_e3/`](../results/peteroa_e3/README.md). pass@1 insesgado:

| Camino | `tools` | `visible` |
|---|---:|---:|
| Base | 48,2 | 65,6 |
| SFT (`visible` E+M) | 47,1 | 85,6 |
| SFT → GRPO | 49,6 | 85,3 |
| GRPO | 48,9 | 70,7 |
| SFT → DPO | 53,8 | 86,9 |
| SFT (todo) | 43,3 | 91,6 |
| SFT (todo) → GRPO M+H | 45,6 | 90,0 |
| SFT `tools` | **83,3** | 87,1 |
| SFT `tools` → DPO | **84,0** | 85,6 |

**Hallazgos:**

- Lo aprendido en `visible` no se transfiere a `tools`; al revés, sí.
- GRPO no le suma al SFT ni siquiera con hard: la señal sube, el resultado no.
- Agregar hard al SFT mejora hard en `visible` (61 → 77).
- Sin reward hacking.

**`test_final` (6-dic), hecho** ([`results/peteroa_e3/test/`](../results/peteroa_e3/test/README.md)): los 9 modelos, medidos una sola vez en las 90 instancias de `test` (trabajos 12502 y 12516). **Test confirma todo lo de `eval`**: ningún total se mueve más de 4,3 pp y las cinco conclusiones se mantienen.

| Camino | `tools` test (eval) | `visible` test (eval) |
|---|---:|---:|
| Base | 44,9 (48,2) | 67,1 (65,6) |
| SFT | 49,6 (47,1) | 85,1 (85,6) |
| SFT → GRPO | 52,7 (49,6) | 86,4 (85,3) |
| GRPO | 49,8 (48,9) | 70,0 (70,7) |
| SFT → DPO | 56,0 (53,8) | 88,2 (86,9) |
| SFT (todo) | 47,6 (43,3) | 90,0 (91,6) |
| SFT (todo) → GRPO | 47,1 (45,6) | 91,8 (90,0) |
| SFT `tools` | 80,9 (83,3) | 85,6 (87,1) |
| SFT `tools` → DPO | 82,2 (84,0) | 84,4 (85,6) |

Tampoco aparece reward hacking en las 8.100 respuestas de test.

**SFT mixto (7-dic, trabajo 12561, terminado):** un solo SFT con trazas `visible` y `tools` de los tres niveles (3.438 trazas, [`results/datos_sft_mixto/`](../results/datos_sft_mixto/README.md)). Se decidió con `eval`: entrenar con `tools` es lo único que sirve en `tools`, y meter hard en el SFT es lo que mejora hard. El trabajo entrena, evalúa en `eval` y luego mide `test` una sola vez, sin cambiar nada en medio. Son ~40 min de H100, dentro del tope de 70. **Resultado: el mejor modelo en las dos condiciones.** Test: 86,4 % en `tools` y 91,8 % en `visible` (eval: 86,0 y 90,9). Iguala al SFT (todo) en `visible` y supera algo al SFT `tools` en `tools` (+5,6 en test, p = 0,021; +2,7 en eval, n.s.), sobre todo en hard (56 → 68). 46,3 min de H100. Sin reward hacking. Detalle en [`results/peteroa_e3/test/README.md`](../results/peteroa_e3/test/README.md#sft-mixto-trabajo-12561-después-de-test). Ya está en el paper.

**GRPO con vLLM (8-dic, trabajos 12600 y 12601, terminado):** el GRPO desde el base, igual que antes pero generando con vLLM (`--use-vllm`). Pasa de ~82 s a 8,3 s por paso, así que en 54 min hace 380 pasos en vez de 45. **Resultado: no mejora; en `visible` empeora.** Test: 45,3 % en `tools` (igual al base) y 61,6 % en `visible` (−8,4 frente al GRPO original, p < 0,001; en eval −9,3). Sin reward hacking. Detalle en [`results/peteroa_e3/test/README.md`](../results/peteroa_e3/test/README.md#grpo-con-vllm-trabajo-12601-después-de-test). Ya está en el paper (episodio 8).

**Regla para lo que venga:** si se entrena algo más, se decide **solo con `eval`**. Ningún número de `test` se usa para elegir configuraciones. Un modelo nuevo se mide en `test` una vez, cuando ya está decidido, con el mismo comando.

## Actualización del 5 de diciembre (noche): qué se entrena en Peteroa

Esta sección manda sobre las dos de más abajo donde se contradicen.

**Decisión: todo se entrena solo con easy y medium. Hard se usa solo en la evaluación**, para medir si lo aprendido generaliza a un nivel no visto. Se descartan las ramas SFT H y SFT Todo y el GRPO desde el SFT(Todo) con medium + hard (P1 y P3). El problema del GRPO sin señal (82 % de los grupos) queda pendiente de otra corrección que no use hard, por ejemplo filtrar los prompts que el SFT ya resuelve 8/8.

### Modelos y cómo se entrenan

| Camino | Condición | Cómo se entrena (siempre easy + medium) | Estado |
|---|---|---|---|
| Base | — | No se entrena | Evaluación en el trabajo 12465 |
| SFT | `visible` | SFT de noviembre (`runs/sft_visible_em`, datos combinados) | Entrenado; evaluación en 12465 |
| SFT → GRPO | `visible` | GRPO de 45 pasos sobre ese SFT (`runs/grpo_desde_sft`) | Entrenado; evaluación en 12465 |
| GRPO | `visible` | GRPO desde el base, 45 pasos, misma configuración que SFT → GRPO (`runs/grpo_base`) | En cola, 12464 |
| DPO | `visible` | DPO sobre el SFT de noviembre, `datos_visible_k1/dpo.jsonl`, 1 época, β 0,3, `--drop-longer`, 4.096 tokens (`runs/dpo_visible`) | En cola, 12464 |
| SFT | `tools` | SFT desde el base con `datos_tools_nativo/sft.jsonl`, 6.144 tokens (`runs/sft_tools`) | En cola, 12466 |
| DPO | `tools` | DPO sobre el SFT `tools`, `datos_tools_nativo/dpo.jsonl`, 1 época, β 0,3, `--drop-longer`, 6.144 tokens, resultados de la herramienta fuera de la pérdida (`runs/dpo_tools`) | En cola, 12466 |

- **GRPO y SFT → GRPO no se entrenan en `tools`**: el GRPO de TRL genera un solo mensaje por prompt y las herramientas necesitan varias rondas (ver la decisión del 2 y 3 de diciembre). Igual se **evalúan en `tools`**, así que la tabla `tools` tiene los cinco caminos. Se declara como limitación.
- Entrenamiento con LoRA r = 16 y 16 ejemplos por paso (2 por pasada × 8 de acumulación) con gradient checkpointing, como el SFT de noviembre.
- El DPO tools parte con una prueba de 2 pasos. El trabajo se detiene si el log no dice `Adaptador inicial fundido en` y `'mascara_tool': True`.

### Evaluación (P6)

Cada modelo se mide en `tools` y en `visible`, con las 90 instancias de `eval`, thinking, 5 muestras (pass@1 y pass@5) y vLLM:

```bash
python scripts/run_pilot.py --stage eval_final --backend vllm --models Qwen/Qwen3-1.7B --thinking on --conditions tools visible \
    [--init-adapter runs/<sft>/adapter] [--adapter runs/<modelo>/adapter] --out results/eval_peteroa/eval_<camino>
```

Cada evaluación con adaptador revisa que el log diga `adaptador fundido en`. Si no lo dice, estaría midiendo el base. `test` (`--stage test_final`) se corre **una sola vez, al final**, con todo congelado.

### Trabajos en Peteroa

Lanzados el 5-dic a las 19:30 con el código de `6674f67`. Al lanzarlos, las 7 H100 estaban ocupadas y había unos 55 trabajos en cola.

| Trabajo | `.sbatch` | Qué hace |
|---|---|---|
| 12464 | `p2_p4_visible.sbatch` | GRPO desde el base y DPO `visible`, y la evaluación de ambos |
| 12465 | `p6_eval_existentes.sbatch` | Evaluación del base, del SFT y de SFT → GRPO |
| 12466 | `p5_tools.sbatch` | SFT `tools` y DPO `tools`, y la evaluación de ambos |

Los `.sbatch` están en `/workspace1/grupo5-iagenerativa/harness/` y los logs en `harness/logs/`. Al terminar, cada corrida se sube a `results/` con su `.sbatch`, su log y el adaptador en zip (Git LFS), como `results/sft_peteroa/`.

**Entorno.** vLLM no estaba en el entorno de entrenamiento. Se instaló aparte, en `/workspace1/grupo5-iagenerativa/venv_vllm`, con vLLM 0.34.0, torch 2.14+cu130 y transformers 5.22.2 (las mismas versiones de vLLM y torch que Kaggle). Las evaluaciones usan ese entorno y el entrenamiento sigue en `venv`. La cuenta permite como máximo 4 trabajos corriendo a la vez (QOS `regular`).

### Avance del 5-dic, 22:30

| Trabajo | Estado |
|---|---|
| 12464 GRPO desde el base y DPO `visible` | **Entrenamiento listo**: GRPO 45 pasos en 61,8 min de H100 y DPO 19 pasos en 2,2 min (291 pares). Las evaluaciones **fallaron** (abajo) y se repiten en 12469 |
| 12465 evaluación del base, SFT y SFT → GRPO | **Falló** al arrancar vLLM. Se repite en 12469 |
| 12466 SFT `tools` y DPO `tools` | **Listo y subido** a [`results/sft_dpo_tools_peteroa/`](../results/sft_dpo_tools_peteroa/README.md). SFT `tools`: 83,3 % en `tools` y 87,1 % en `visible` (pass@1 insesgado). El DPO no cambia nada medible y alarga las respuestas |
| 12467 SFT con los tres niveles → GRPO medium + hard | Corriendo (ver abajo) |
| 12469 evaluación del base, SFT, SFT → GRPO, GRPO y DPO `visible` | En cola |

**Falla de vLLM en Peteroa.** vLLM 0.34 usa flashinfer para el muestreo top-p/top-k y lo compila al arrancar. En Peteroa esa compilación falla con los headers del sistema (`_Float64 does not name a type`). Se desactivó con `VLLM_USE_FLASHINFER_SAMPLER=0`, puesto en `venv_vllm/bin/activate` y en los `.sbatch`. vLLM pasa a usar el muestreador de PyTorch. La atención sigue en FLASH_ATTN, que no compila nada. Se probó con el trabajo 12468: funde el adaptador y genera a 0,44 s por respuesta.

**Nuevo (12467): SFT con easy + medium + hard y GRPO medium + hard encima.** Es una corrida del ciclo de iteración, decidida el 5-dic:

- **Hipótesis:** SFT → GRPO no ayudó porque sin hard el 82 % de los grupos no tenía señal.
- **Datos:** el SFT usa `datos_combinados`, con las mismas 1.666 trazas E+M del SFT de noviembre más 696 de hard. Así lo único que cambia respecto de ese SFT es agregar hard.
- **GRPO:** misma configuración y 45 pasos.
- **Ojo:** en este camino hard deja de ser un nivel no visto.

**Presupuesto (decidido el 5-dic).**

- **Unidad principal:** minutos de H100 de entrenamiento (`train_runtime`), con un tope de 70 min por camino y sin contar la evaluación.
- **Unidad secundaria:** FLOPs estimados a partir de los tokens: 6N por token entrenado, 2N por token generado y 8N por token en DPO, con N ≈ 1.400 millones sin embeddings y sin el término de atención.
- **Datos:** el costo de las trazas del 8B (Kaggle) se reporta aparte.
- **Tiempos hasta ahora:** SFT 13,6 min; SFT → GRPO 13,6 + 47,7; GRPO 61,8; DPO `visible` 13,6 + 2,2; SFT `tools` 15,1; DPO `tools` 15,1 + 4,3.

## Comentarios del ayudante a la Entrega 2 y cómo se abordan

La Entrega 2 sacó 6,8. Estos son los comentarios y su estado al 5-dic:

| Comentario | Estado | Dónde |
|---|---|---|
| **Cerrar al menos un ciclo con la corrección aplicada y su efecto medido** (afecta la nota) | En curso. El DPO cierra uno: memorizaba y no superaba al base; la corrección es DPO sobre el SFT, sin hard, 1 época y β 0,3, y se mide en el trabajo 12464. El ciclo del GRPO sin señal sigue abierto (falta una corrección sin hard, por ejemplo filtrar los prompts ya resueltos) | Esta sección y la de arriba |
| **Buscar reward hacking de forma sistemática**, empezando por las respuestas constantes en `visible` y la prosa que contradice el bloque (afecta la nota) | Hecho para todo lo que existe: 1.980 respuestas, incluidas las de entrenamiento del GRPO. **No aparece hacking.** Se repite sobre las corridas nuevas y en `tools` | [`results/reward_hacking/`](../results/reward_hacking/README.md), `scripts/reward_hacking.py` |
| Fijar `loss_type` y β explícitamente | Hecho. GRPO: `--loss-type dapo --beta 0`. DPO: `--loss-type sigmoid` (nuevo, mismo valor que ya usaba TRL) y `--beta 0,3` | `scripts/train_dpo.py`, `scripts/train_grpo.py` |
| pass@1 insesgado con las 5 muestras, no solo la primera | Hecho. Es la cifra principal de `analyze_results.py`; `compare_models.py` agrega pruebas pareadas exactas (cambio de signo para pass@1, McNemar para la muestra 0 y pass@5). Con él, la mejora del SFT en hard pasa a ser significativa (p = 0,002; con la muestra 0, p = 0,34) | [`results/comparacion_e2/`](../results/comparacion_e2/README.md) |
| Reportar aparte las respuestas truncadas | Hecho. `analyze_results.py` separa los fallos cortados por el tope de tokens y `compare_models.py` los cuenta por modelo. En el base, 15 de sus 16 cortes son de hard | Los mismos |
| Igualar el presupuesto, con una unidad definida, y evaluar todo igual | Hecho. La evaluación es la misma para todos. Presupuesto: tope de 70 min de H100 de entrenamiento por camino, más FLOPs estimados a partir de los tokens | «Presupuesto» en el avance del 5-dic, 22:30 |

**Para el paper:** usar el pass@1 insesgado como cifra principal y `compare_models.py` contra el base para las pruebas. Reportar los cortes por tokens en una columna aparte y citar `results/reward_hacking/` en la sección de verificación.

## Actualización del 2 y 3 de diciembre: herramientas nativas y plan revisado

Esta sección reemplaza al plan por día de más abajo donde se contradicen. Lo de antes se deja como registro.

### Qué se entrenó en la Entrega 2

Todo en `visible`, y todo evaluado solo en `visible`. Nada se entrenó ni se midió en `tools`.

### Decisiones

| Decisión | Por qué |
|---|---|
| `tools` pasa al **formato nativo de Qwen3** (variante C de [auditoria_tool_calling.md](auditoria_tool_calling.md)): esquema en `apply_chat_template(tools=...)`, resultados como mensajes `tool`, sin `user` entre rondas. El formato de respuesta va en el primer prompt. Implementado en la rama `tools-nativo` | Con el formato anterior (y con la variante B) la plantilla borra el `<think>` de la ronda 1 al responder; comprobado con la plantilla real en `tests/test_qwen_template.py`. Es el formato con que Qwen3 fue entrenado para usar herramientas |
| El prompt `visible` **no cambia** (huella fija en `tests/test_prompts.py`) y `tools` tiene la misma estructura: solo cambia el bloque de datos (tabla o instrucción de pedirlos) | Todo lo entrenado y medido en `visible` sigue valiendo, y la comparación entre condiciones aísla de dónde salen los datos |
| **Métrica principal: `tools`.** Todo modelo se evalúa en `tools` y en `visible` | El uso real es con herramientas. `visible` sirve de diagnóstico: si acierta en `visible` y falla en `tools`, el problema es pedir los datos, no razonar |
| Entrenar **por separado** con trazas `visible` y con trazas `tools`, y comparar en `tools`. Mezclar después, si conviene | Responde si lo aprendido con los datos a la vista se transfiere al uso de herramientas |
| **GRPO solo en `visible`.** GRPO con herramientas en varios turnos (`environment_factory` de TRL) queda como trabajo futuro | Exige la variante C ya validada, es experimental en TRL y no cabe antes del sábado. La recompensa es 0/1 por la respuesta final; no se agrega recompensa por paso |
| ~~Ramas de SFT en `visible`: **E+M** (existe), **H** (solo hard) y **Todo**. GRPO desde el SFT(Todo) con **medium + hard**~~ **Reemplazada el 5-dic: todo solo easy + medium** | Tras el SFT de E+M, easy y medium casi no fallan y el 82 % de los grupos no tenía señal. Las ramas E+M y H responden la pregunta de generalización |
| **DPO después del SFT, sin hard**, con pares cruzados (elegida del 8B, rechazada del 1.7B), 1 época, β 0,3–0,5 | El DPO de E2 partió del base, con hard, y memorizó. La receta estándar (DPO, Zephyr) parte de un SFT. Desde el 5-dic: `train_dpo.py --init-adapter <SFT>` funde el SFT con el base y entrena un LoRA nuevo encima, así la referencia es el SFT; se evalúa con `run_pilot.py --init-adapter <SFT> --adapter <DPO>` |
| DPO en `tools` con los mensajes `tool` **fuera de la pérdida** (5-dic) | El `DPOTrainer` de TRL calcula la pérdida sobre toda la respuesta, incluidos los resultados de la herramienta, que no escribe el modelo. `train_dpo.py` tokeniza los pares `tools` con `training_prep.dpo_tokenize` (esquema de la herramienta en el contexto, como al generar) y usa un collator que multiplica la `completion_mask` de TRL por una máscara con 1 solo en los mensajes del asistente. Los resultados quedan en el contexto, pero no suman log-probabilidad ni en el modelo ni en la referencia. Los pares `visible` siguen el camino de siempre |
| **vLLM** para generar y evaluar (2,3–2,6 veces más rápido que `transformers` en T4) | **Adaptadores con vLLM (resuelto el 5-dic):** con `--backend vllm --adapter`, `run_pilot.py` funde el adaptador con el base en CPU (`backends.merge_adapter`, igual que `merge_and_unload` en HF), lo guarda en `/tmp/inventory_harness_fundidos/<huella>` (`MERGED_DIR` lo cambia) y carga esa carpeta. La huella del adaptador va en la configuración de generación, así que una carpeta no se reanuda con otro adaptador. Antes medía el base sin avisar. Mismo motor para todos los modelos comparados, incluido el base |

### Corridas

**Kaggle (T4):**

| ID | Corrida | Rollouts | Estado |
|---|---|---:|---|
| K1 | 1.7B `visible`, completa la corrida parcial de 1.536 (rechazadas para DPO `visible`) | 1.572 | Terminada el 3-dic (~3,7 h). En `results/kaggle_qwen17b/trazas_qwen1.7b_vllm/`: 2.340 `visible` (1.480 correctas) más 768 `tools` del formato anterior, que no sirven para el formato nativo |
| K2 | Prueba corta del formato nativo: 8B, `PASO = 0`, `CONDICIONES = ["tools"]`, 18 instancias × 4 | 72 | Terminada el 3-dic: pasa (ver abajo). Cuaderno `k2-tools-nativo-humo-8b` |
| K3 | 8B `tools` nativo, todo `train`, k = 2 (trazas SFT y elegidas DPO) | 2.340 | Terminada el 3-dic (~9,1 h, cuaderno `k3-tools-nativo-8b`). En `results/kaggle_qwen8b/trazas_qwen8b_tools_nativo/`: 2.029 de 2.340 correctas (86,7 %); composition hard 29 % en pass@1 |
| K4 | 1.7B `tools` nativo, todo `train`, k = 2 (rechazadas DPO y diagnóstico) | 2.340 | Terminada el 5-dic (~9,3 h, 14,6 s por rollout). En `results/kaggle_qwen17b/trazas_qwen17b_tools_nativo/`: 1.066 de 2.340 correctas (45,6 %), 0 observaciones falsificadas. Un primer intento del 4-dic usó un zip de código anterior al formato nativo y se descartó (ver abajo) |

Criterio de K2 frente al formato anterior en las mismas 18 instancias (33/36 correctas con el formato anterior): llamadas válidas en al menos el 95 %, fallos de formato en no más del 5 % y al menos ~80 % de aciertos. Si falla por formato, el recordatorio del formato pasa al resultado de la herramienta y se repite K2.

**Resultado de K2 (3-dic, 32 min de T4):**

| | Formato anterior (k = 2) | Nativo (k = 4) |
|---|---:|---:|
| Llamadas válidas | 100 % | 98,6 % (71/72) |
| Fallos de formato (`parser_error`) | 0 % | 5,6 % (4/72) |
| Correctas | 92 % (33/36) | 83 % (60/72); pass@4 18/18 |
| Errores de cálculo (`wrong_value`) | 8 % (3/36) | 11 % (8/72) |

Los 4 fallos de formato son 2 sin bloque `<answer>` (uno por llegar al tope de tokens) y 2 `tool_limit_exceeded`: el modelo pidió una tercera ronda en vez de responder. Decisión: **pasa**, por una respuesta sobre el umbral de formato y sin un patrón sistemático; para las trazas del profesor esos casos simplemente no se usan. La tercera ronda es el modo de fallo a vigilar en el 1.7B. K3 se lanzó en un solo cuaderno (`k3-tools-nativo-8b`).

**DPO en `tools` con TRL 1.18.2:** `DataCollatorForPreference` marca como completion todo lo que sigue al prompt (`dpo_trainer.py`, líneas 150–153). Resuelto con un collator propio en `scripts/train_dpo.py` (`masked_classes`). Probado con la plantilla real de Qwen3 (`tests/test_qwen_template.py`) y con dos pasos de entrenamiento en CPU con TRL 1.18.2 y un Qwen3 diminuto: de 717 tokens de respuesta se aprenden 668, y ninguno de los resultados de la herramienta entra en la pérdida.

**Resultado de K4 (5-dic).** En total el 1.7B queda igual que con el formato anterior (45,6 % frente a 42 % en las mismas instancias), pero cambia por celda:

| Celda | 1.7B formato anterior | 1.7B nativo (K4) | 8B nativo (K3) |
|---|---:|---:|---:|
| selection hard | 44 % | 7 % | 82 % |
| composition easy | 45 % | 33 % | 96 % |
| availability medium | 55 % | 74 % | 100 % |
| selection easy | 45 % | 91 % | 98 % |

En selection hard el 1.7B pide una sucursal por ronda (producto y sucursal en cada llamada) en vez de omitir `location_id`, que entrega todas las sucursales de una vez. Con 3 productos y 5 sucursales no le alcanzan 2 rondas: el 35 % de esas respuestas pide una tercera ronda (`tool_limit_exceeded`) y solo el 13 % reúne los datos. El formato anterior decía en el prompt que sin `location_id` llegan todas las sucursales; ahora eso va solo en la descripción del esquema, que el 8B aprovecha y el 1.7B no. **Decisión:** no se cambia el prompt (habría que repetir K3, ~9 h, a 4 días de la entrega). Se reporta como hallazgo del formato nativo y es una de las cosas que SFT y DPO `tools` pueden corregir. En todo `train`, 12,3 % de las respuestas termina en `tool_limit_exceeded` y 5,1 % sin bloque `<answer>`.

**Datos `visible` para P4** en `results/datos_visible_k1/` (`build_training_data.py` sobre las dos partes del 8B con vLLM y K1 completo, profesor `Qwen/Qwen3-8B+think`; armado el 5-dic). Reemplaza a `results/kaggle_qwen17b/datos_derivados_dpo17b/`, hecho el 25-nov con K1 a medias:

- `dpo.jsonl`: 526 pares `visible`, 296 sin hard (antes 110). 291 de los 296 son cruzados (elegida del 8B, rechazada del 1.7B). Las rechazadas sin hard son 282 `wrong_value` y 14 de otros tipos. Con `--max-length 4096 --drop-longer` caben 291 de 296.
- `sft.jsonl`: 1.133 trazas `visible` del 8B.
- Las 3.108 respuestas `tools` del formato anterior que traen esas carpetas se descartan solas (`prompt_desconocido`): el prompt `tools` cambió.
- Orden para P4: `python scripts/train_dpo.py --init-adapter <SFT visible>/adapter --data results/datos_visible_k1/dpo.jsonl --condition visible --difficulties easy medium --drop-longer --epochs 1 --beta 0.3 --out runs/dpo_visible`.

**Datos `tools` para P5** en `results/datos_tools_nativo/` (`build_training_data.py` sobre K3 y K4, profesor `Qwen/Qwen3-8B+think`):

- `sft.jsonl`: 1.076 trazas `tools` del 8B.
- `dpo.jsonl`: 704 pares `tools`, 439 sin hard. 687 son cruzados (elegida del 8B, rechazada del 1.7B). Las rechazadas sin hard son 363 `wrong_value`, 58 `tool_limit_exceeded`, 13 `no_answer_block` y 5 de otros tipos.
- Largo con la plantilla de Qwen3 y el esquema de la herramienta: con `--max-length 4096 --drop-longer` quedan 391 de los 439 pares sin hard (y 128 de 265 en hard). En la H100 de Peteroa conviene `--max-length 6144` u 8192 para no perder pares.
- Orden para P5 (necesita la PR del collator): `python scripts/train_dpo.py --data results/datos_tools_nativo/dpo.jsonl --condition tools --difficulties easy medium --drop-longer --out runs/dpo_tools ...`; partir con `--max-steps 2`.

**Primer intento de K4 (4-dic), descartado.** El dataset de Kaggle traía un zip de código anterior al formato nativo: el prompt describía la herramienta en el texto, los resultados volvían en mensajes `user`, el manifest no tenía `tool_format` y la huella era `3e3d9b2781726ed6` en vez de `54653974271346ff`. Antes de lanzar una corrida conviene comprobar en el cuaderno que `tools.py` tenga `TOOL_FORMAT = "qwen3_nativo"` y que el dataset tenga un solo zip de código.

**Peteroa (H100)** (plan original; P1 y P3 se descartaron el 5-dic, ver la actualización de arriba): P1 SFT `visible` ramas H y Todo; P2 GRPO desde el base en `visible` E+M (camino 4 comparable); P3 SFT(Todo) → GRPO medium + hard; P4 DPO `visible` sobre el SFT, sin hard (necesita K1); P5 SFT `tools` y DPO `tools` (necesitan K3 y K4); P6 evaluación unificada en `tools` y `visible`, `eval` y `test`, 5 muestras. P6 es el cuello de botella.

### Limitaciones nuevas

- Los pedidos traen los identificadores de producto y sucursal (`P01`, `S1`): la herramienta mide si el modelo pide los datos correctos, no si los descubre. Pedidos en lenguaje natural, herramientas de búsqueda y aclaraciones con el usuario quedan como trabajo futuro.
- Los resultados `tools` de la línea base y de E2 se midieron con el formato anterior y no son comparables con los nuevos; se vuelven a medir. Esas trayectorias se evalúan con el código de su época: el verificador nuevo las rechaza como observaciones falsificadas.

Otros pendientes:

- **Partición `test`:** etapa `test_final` agregada el 5-dic (`run_pilot.py --stage test_final`): las 90 instancias de `test` con 10 por celda, semilla 2026 y 5 muestras, como `eval_final`. Su huella (`9a1f58b7…`) queda fija en `tests/test_vllm_adapter.py`. Trae las plantillas de pedido reservadas. Se mide una sola vez, con todo congelado.
- **Auditoría manual:** no empezada. `scripts/audit_sample.py` ya arma la hoja. La búsqueda automática de reward hacking ya está hecha ([`results/reward_hacking/`](../results/reward_hacking/README.md)).
- **Ablación:** no corrida. `train_grpo.py` no filtra los grupos sin señal; lo que sí tiene es `--difficulties` (incluir hard) e `--init-adapter`.
- **Presupuesto comparable:** sigue sin fijarse.

## Plan por día

### Lunes 30 nov y martes 1 dic: completar los caminos

| Tarea | Quién | Detalle |
|---|---|---|
| GRPO desde el base en Peteroa (camino 4) | | Copiar `results/sft_grpo_peteroa/grpo_desde_sft.sbatch` sin `--init-adapter`: 45 pasos, 8 respuestas por prompt, 2 prompts por paso, 2.048 tokens, tasa 2e-5, `--loss-type dapo`, β = 0, easy y medium, semilla 2026. Si alcanza, también la 2027 |
| Traer los adaptadores DPO | | Descargar `resultados_dpo.zip` del Output de Kaggle y subirlo con Git LFS a `results/dpo_kaggle/` |
| Etapa `test_final` en `run_pilot.py` | | Igual a `eval_final` con `split: "test"`, más un test que fije la huella de las instancias, como el de `eval` |
| Hojas de auditoría | | Con las respuestas que ya existen (ver la sección de auditoría) |
| Plantilla y formato | | Bajar la plantilla del paper. Preguntar al ayudante el formato del poster y la duración del video |

### Miércoles 2 y jueves 3 dic: ciclo de iteración y ablación

Una misma corrida sirve para el ciclo de iteración y para la ablación: observamos un problema, lo corregimos y volvemos a entrenar.

| Tarea | Quién | Detalle |
|---|---|---|
| GRPO con señal desde el SFT | | Problema observado: el 82 % de los grupos sin señal. Elegir una corrección: (a) `--difficulties easy medium hard`, con la desventaja de que hard deja de ser un nivel no visto; (b) quitar los prompts que el SFT ya resuelve 8/8, con un filtro previo sobre sus respuestas. La (b) es la ablación tipo DAPO de la propuesta. Mismos 45 pasos |
| DPO corregido | | Problemas observados: memoriza (exactitud de 1 desde la 2.ª época) y puede estar separando el estilo del 8B del estilo del 1.7B. Corrección: 1 época, β entre 0,3 y 0,5, sin hard (`--difficulties easy medium`), guardando el adaptador por época |
| Segunda semilla del SFT | | Mismo `sft_y_eval.sbatch` con `--seed 2027` |
| Revisar reward hacking | | Leer las respuestas con recompensa 1 en `completions.jsonl` de cada GRPO: varias respuestas en el bloque, formato explotado, respuestas sin razonamiento. Si no aparece, el paper también lo reporta |

### Jueves 3 dic, en la tarde: congelar y evaluar todo junto

1. **Congelar el verificador.** Después de este punto, cualquier cambio obliga a volver a correr el paso 3.
2. **Evaluación unificada:** un solo trabajo de Peteroa con base, SFT, SFT → GRPO, GRPO, DPO y las variantes de la ablación, en `eval` y en `test`, con 5 muestras, 4.096 tokens y las mismas instancias. Así todos se comparan con el mismo base y la tabla del paper sale de una sola corrida.
3. `scripts/reevaluate.py` sobre todos los rollouts, por si el verificador cambió desde que se corrieron.
4. pass@1 y pass@5 por dificultad y por familia, con IC95 y McNemar pareado contra el base.

### Viernes 4 dic: auditoría, tablas y figuras

- Completar la auditoría (abajo).
- Figuras: curvas de recompensa de GRPO (desde el base y desde el SFT, en el mismo gráfico), fracción de grupos sin señal, pass@1 y pass@5 por dificultad para los cinco caminos y curvas de DPO.
- Diagrama de bloques: generador → prompt (`visible`/`tools`) → modelo → parser → verificador → recompensa, y de ahí a las trazas SFT, los pares DPO y la recompensa GRPO.

### Sábado 5 a lunes 7 dic: paper

Repartir las secciones. De dónde sale cada una:

| Sección | Fuente en el repo |
|---|---|
| Introducción | `docs/propuesta_proyecto.md`, sección 1 |
| Revisión bibliográfica | `docs/propuesta_proyecto.md`, 10 referencias ya verificadas |
| Descripción del proyecto | Informe del Desafío (Word), `docs/contrato.md`, `docs/reglas_negocio.md`, `docs/guia_entrenamiento.md` |
| Resultados | Evaluación unificada del jueves 3 |
| Ciclo de iteración | Lista de abajo |
| Conclusiones y limitaciones | Lista de abajo |

### Martes 8 dic: poster y video

Poster a partir del paper. Grabar el video y revisarlo antes del miércoles.

### Miércoles 9 dic

Revisión final y entrega **antes de mediodía**, sin esperar a la noche.

## Auditoría manual

Una hoja por camino, con unas 50 respuestas exitosas de la evaluación unificada. Mientras tanto, se puede empezar con las respuestas que ya existen:

```bash
python scripts/audit_sample.py results/sft_peteroa/eval_sft --n 50 --out auditoria_sft.csv
python scripts/audit_sample.py results/sft_grpo_peteroa/eval_sft_grpo --n 50 --out auditoria_sft_grpo.csv
python scripts/audit_sample.py results/sft_peteroa/eval_base --n 50 --out auditoria_base.csv
```

Cada fila indica el archivo y la línea. Se completan `datos_ok`, `razon_ok`, `genuino` y `comentario`. Conviene que dos personas revisen las mismas 10 filas para medir el acuerdo. En el paper se reporta el porcentaje de aciertos genuinos por camino, con su intervalo.

## Ciclo de iteración: episodios ya documentados

Material para la sección del paper. Cada uno tiene problema, corrección y efecto:

1. **El verificador rechazaba varios pares en una línea** (`O1_atendidas: 33O1_pendientes: 6...`). 56 respuestas correctas puntuaban 0. Se corrigió el parser y se reevaluaron los rollouts: herramientas pasó de 27/90 a 37/90 en pass@1. Ver `docs/contrato.md` y la columna `verdict_anterior`.
2. **`loss_type` implícito en GRPO.** El piloto no lo fijaba y TRL 1.18.2 usó `dapo` con β = 0. Se fijó explícitamente con `--loss-type` (commit `82ec0eb`).
3. **Respuestas cortadas por el tope de tokens.** En el piloto GRPO, el 10–11 % de las respuestas de entrenamiento llegaba al tope. En `eval`, la semilla 2027 lo alcanza en 13 de 90, y 12 fallan solo por no cerrar el bloque `<answer>`.
4. **GRPO sin señal tras el SFT.** El 82 % de los grupos no tenía señal y no hubo cambio en `eval`. La corrección y su efecto son la corrida del miércoles 2.
5. **DPO que memoriza.** Exactitud de preferencia de 1 y ninguna mejora en `eval`. La corrección y su efecto son la corrida del miércoles 2.

## Limitaciones que se declaran

- El RL se entrenó solo en `visible`. `tools` no se entrenó con GRPO porque el GRPO de TRL genera un mensaje por prompt.
- El DPO de la primera corrida entrenó con hard, así que para DPO hard no es un nivel no visto.
- Composición hard no se resuelve con ningún camino (0 o 1 de 10).
- El presupuesto no es idéntico entre caminos (ver la decisión abierta).
- Con 30 instancias por dificultad, los intervalos por celda son anchos.

## Material para el paper

### Trabajos relacionados sobre verificadores

Revisados el 13 de noviembre para el informe del Desafío. Sirven para la revisión bibliográfica:

| Trabajo | Cómo verifica | Relación con lo nuestro |
|---|---|---|
| Reasoning Gym (Stojanovski et al., NeurIPS 2025), repo `open-thought/reasoning-gym` | `score_answer` en Python, sin LLM. Igualdad exacta con crédito parcial si el oráculo aparece dentro de la respuesta. Toma el último `<answer>` | Mismo enfoque procedural. El nuestro es más estricto (0/1, un solo bloque, rechaza lo ambiguo) y más permisivo en cómo se escriben los números |
| Tülu 3 / RLVR (Lambert et al., 2024, arXiv 2411.15124) | Recompensa solo si la respuesta se verifica en código. En `open_instruct/ground_truth_utils.py`, `GSM8KVerifier` toma el último número y convive con un `LMJudgeVerifier` | Es el marco del trabajo |
| DeepSeek-R1 (DeepSeek-AI, 2025, arXiv 2501.12948) | Dos recompensas por reglas, exactitud y formato. Evita los reward models neuronales por reward hacking | Respalda no usar un LLM juez |
| Open-R1 (`huggingface/open-r1`, `src/open_r1/rewards.py`) | `accuracy_reward` con `math-verify`, binaria, y `format_reward` aparte | Modelo para separar exactitud y formato |
| Huang et al., 2025 (arXiv 2505.22203) | Los verificadores por reglas tienen falsos negativos; los basados en modelos se hackean durante RL | Es el trade-off de nuestro diseño |
| Zhao et al., 2025 (arXiv 2507.08794) | Respuestas triviales logran hasta 80 % de falsos positivos en jueces LLM | Argumento contra un LLM juez como recompensa |
| AgentGym (Xi et al., 2025) | En entornos con herramientas, la recompensa sale del estado del entorno | Nuestra re-ejecución de las llamadas va en esa línea |

### Ideas que quedaron del Desafío

Anotadas al cerrar el informe del Desafío. Ninguna está en el plan; sirven como alternativas de ablación o como trabajo futuro:

- **Recompensa parcial por campo** para composición hard, que hoy da 0 casi siempre. El enunciado la nombra como mejora posible.
- **Recompensa de exactitud más un término pequeño de formato** (valor canónico, `8` en vez de `2+6`), como Open-R1. Hoy `2+6` vale 1; pasó 1 vez en 1.918 aciertos de la línea base.
- **Recompensa estricta con `<tool_call>`** frente a la flexible actual. Solo aplica si se entrena en `tools`.
- **Formato nativo de herramientas** (`tools=` en el chat template). Hecho en la rama `tools-nativo` (ver la actualización del 2 y 3 de diciembre).
- **Herramientas distractoras** en el prompt, para medir si el modelo elige la herramienta correcta.

## Decisiones abiertas

- **Presupuesto comparable.** Propuesta: fijarlo en pasos de entrenamiento y reportar también los minutos de H100 de cada camino. Hasta ahora: SFT 13 min y SFT → GRPO 47 min (45 pasos). Hay que decidirlo antes del miércoles 2.
- **Corrección del GRPO desde el SFT:** incluir hard, filtrar los prompts resueltos o ambas, si alcanza el cómputo.
- **Cuántas semillas:** dos por camino como mínimo, si la cola de Peteroa lo permite.

## Riesgos

- **Cola de Peteroa.** Si se llena el miércoles 2 o el jueves 3, no hay evaluación unificada. Mandar los trabajos temprano y dejar la evaluación como un solo `sbatch` listo para lanzar.
- **Adaptadores DPO en Kaggle.** Si el Output ya no está disponible, hay que volver a entrenar (unos 80 minutos en dos T4).
- **Tiempo de escritura.** El paper, el poster y el video ocupan los últimos cuatro días. Si los experimentos se atrasan, se recorta la ablación, no la escritura.
- **Sin atraso posible.** Entregar el miércoles 9 antes de mediodía.
