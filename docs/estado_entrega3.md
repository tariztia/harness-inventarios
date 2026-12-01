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
| 4. Solo GRPO | Piloto con dos semillas: pass@1 69/90 y 67/90 ([resultados](../results/grpo_kaggle/README.md)) | Kaggle T4, 1 muestra | **Correrlo en Peteroa** con la configuración del camino 3 y 5 muestras |
| 5. DPO | pass@1 51/90 y 56/90, sin mejora sobre el base (p = 0,83 y 0,68) ([resultados](../results/dpo_kaggle/README.md)) | Kaggle T4, 1 muestra | pass@5. Los adaptadores siguen en el Output de Kaggle, no en el repo |

Otros pendientes:

- **Partición `test`:** no se ha medido nada. `run_pilot.py` solo tiene la etapa `eval_final` (`split: "eval"`); hay que agregar una etapa `test_final`.
- **Auditoría manual:** no empezada. `scripts/audit_sample.py` ya arma la hoja.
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
- **Formato nativo de herramientas** (`tools=` en el chat template). Exige adaptar `reward.py`, `rollout.py`, `prompts.py` y las trazas; ver `docs/auditoria_tool_calling.md`.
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
