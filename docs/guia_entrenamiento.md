# Guía de entrenamiento: SFT, DPO y GRPO con LoRA

Los scripts de `scripts/train_*.py` entrenan a Qwen3-1.7B sobre el harness y `run_pilot.py --adapter` mide el resultado con el mismo protocolo de la línea base. El SFT y SFT → GRPO se corrieron en Peteroa con una H100 (sección 7); el piloto de GRPO desde el base y el DPO, en las T4 de Kaggle (sección 8 y [guía de Kaggle](guia_kaggle.md)).

## 1. Qué hay y para qué sirve cada cosa

| Script | Camino del proyecto | Entrada | Salida |
|---|---|---|---|
| `make_train_prompts.py` | (prepara GRPO) | el generador del harness | `data/train_extra.jsonl`: 360 instancias nuevas de `train` |
| `train_sft.py` | 2 (solo SFT) y primera parte del 3 | `sft.jsonl`, 4.664 trazas (4.655 del Qwen3-8B) | adaptador LoRA |
| `train_dpo.py` | 5 (DPO) | `dpo.jsonl`, 635 pares (529 con rechazada del Qwen3-1.7B) | adaptador LoRA |
| `train_grpo.py` | 4 (solo RL) y segunda parte del 3 | prompts `visible` y `reward()` del harness | adaptador, curvas de recompensa y respuestas |
| `run_pilot.py --stage eval_final --adapter ...` | mide cualquiera de los anteriores | el modelo base más el adaptador | rollouts y pass@k en `eval` |
| `plot_training.py` | (curvas) | `train_log.json` | PNG y CSV |

**LoRA** congela el modelo y entrena matrices pequeñas encima (rango 16, sobre todas las capas lineales; 17,4 millones de parámetros en el 1.7B, el 1 %). El resultado es un adaptador de decenas de MB. El modelo base no cambia, así que "base" y "entrenado" se comparan desde el mismo punto.

## 2. Preparar el entorno

```bash
git clone https://github.com/tariztia/harness-inventarios.git && cd harness-inventarios
pip install -r requirements-train.txt
python -m pytest -q tests/test_training_prep.py     # sin GPU
python scripts/make_train_prompts.py --n-per-cell 40 --out data/train_extra.jsonl
```

`requirements-train.txt` no trae `torch`: se usa el que viene en Kaggle o el que corresponda a la GPU. Peteroa corrió con Python 3.12, torch 2.15 y las versiones fijadas en ese archivo (quedan en el `manifest.json` de cada corrida).

El `pytest` completo, en Windows y con un pytest reciente, puede dar unos 47 errores de "environment variable is longer than 32767 characters". Vienen de nombres de prueba larguísimos en `test_verifier.py` y `test_reward.py`, no de los scripts de entrenamiento, y en Linux no aparecen.

El modelo (`Qwen/Qwen3-1.7B`, 3.4 GB) se descarga solo la primera vez. Los datos de SFT y DPO ya están en el repo: por omisión se usa el conjunto combinado (`results/datos_combinados/`). Los conjuntos anteriores siguen disponibles con `--data` (ver la sección "Datos derivados" del README).

## 3. Prueba de humo antes de una corrida larga

Cada script acepta `--max-steps` y `--limit` para probar en minutos. Los trabajos de Peteroa hacen primero una corrida de 2 o 3 pasos con la misma configuración, para que un error de memoria aparezca al inicio:

```bash
python scripts/train_sft.py  --out runs/humo_sft  --max-steps 3
python scripts/train_dpo.py  --out runs/humo_dpo  --max-steps 3
python scripts/train_grpo.py --out runs/humo_grpo --max-steps 3
```

Si falta memoria: baja `--batch-size` y sube `--grad-accum` (el producto es lo que importa), o agrega `--gradient-checkpointing`. Ejemplo: el SFT con 8 trazas por pasada y 8.192 tokens se quedó sin memoria en la H100; con `--batch-size 2 --grad-accum 8 --gradient-checkpointing` corrió bien.

Tiempos medidos:

| Corrida | Hardware | Tiempo |
|---|---|---|
| SFT, 1.666 trazas, 3 épocas (315 pasos) | H100 | 13 min |
| GRPO desde el SFT, 45 pasos de 16 respuestas | H100 | 47 min (~63 s por paso) |
| GRPO desde el base, 16 respuestas por paso | T4 | ~200 s por paso |
| DPO, 230 pares, 3 épocas (45 pasos) | T4 | 68 a 78 min |
| Evaluación en `eval`, 90 instancias × 5 muestras | H100 | 26 a 36 min por modelo |

## 4. Los cinco caminos

```bash
# 1. Modelo base: ya medido (results/kaggle_qwen17b/linea_base_qwen17b).

# 2. Solo SFT
python scripts/train_sft.py --out runs/sft

# 3. SFT y luego RL: GRPO partiendo del adaptador del SFT
python scripts/train_grpo.py --out runs/sft_grpo --init-adapter runs/sft/adapter

# 4. Solo RL: GRPO desde el modelo base
python scripts/train_grpo.py --out runs/grpo

# 5. DPO
python scripts/train_dpo.py --out runs/dpo
```

Estos son los valores por omisión. Las configuraciones de las corridas reportadas están en los `.sbatch` de Peteroa (sección 7) y en los cuadernos de Kaggle ([guía de Kaggle](guia_kaggle.md)).

Para comparar con **presupuesto comparable**, los dos GRPO (3 y 4) deben tener los mismos `--max-steps`, `--num-generations`, `--batch-size`, `--grad-accum` y `--max-completion-length`.

**Niveles no vistos.** Para medir hard sin haberlo visto, entrena cada camino con `--difficulties easy medium` y evalúa en los tres niveles. Funciona igual en los tres scripts.

**Qué hace cada uno de los argumentos importantes**

| Argumento | Scripts | Efecto | Valor por omisión |
|---|---|---|---|
| `--learning-rate` | todos | velocidad de aprendizaje | SFT 2e-4, DPO 2e-5, GRPO 1e-5 |
| `--epochs` | todos | vueltas sobre los datos | SFT y DPO 3, GRPO 1 |
| `--batch-size`, `--grad-accum` | todos | ejemplos por pasada y pasadas por paso | 4 y 4; GRPO 8 y 4 |
| `--difficulties` | todos | niveles con que se entrena | los tres |
| `--seed` | todos | semilla | 2026 |
| `--lora-r` | todos | tamaño del adaptador | 16 |
| `--condition` | SFT y DPO | `visible`, `tools` o `all` | all |
| `--max-length` | SFT y DPO | tokens por ejemplo; en SFT los más largos se descartan | 4096 |
| `--beta` | DPO y GRPO | fuerza de la restricción al modelo de referencia (KL) | DPO 0.1, GRPO 0.0 |
| `--max-minutes` | DPO y GRPO | detiene el entrenamiento y guarda lo hecho | sin tope |
| `--num-generations` | GRPO | respuestas por prompt (tamaño del grupo) | 8 |
| `--max-completion-length` | GRPO | tokens por respuesta; una respuesta cortada recibe 0 | 3072 |
| `--loss-type` | GRPO | pérdida de TRL (`grpo`, `dapo`, `dr_grpo`, ...) | dapo |
| `--init-adapter` | GRPO | adaptador de partida (camino 3) | ninguno |

`--loss-type` se fija explícito porque el valor por omisión de TRL cambió entre versiones; `dapo` es lo que usó el piloto de Kaggle. Los valores por omisión son de partida, **no valores ajustados**. Las corridas de GRPO reportadas usaron tasa 2e-5 y 2.048 tokens por respuesta. Son los candidatos para el estudio de sensibilidad (tamaño de grupo, KL, forma de la recompensa).

**Límites que conviene tener presentes**

- **GRPO solo en `visible`.** El trainer de TRL genera un mensaje por prompt y `tools` necesita varias rondas con la herramienta en medio. Por eso el RL se entrena en `visible` y se evalúa también en `tools`.
- **SFT por ronda.** Cada mensaje del asistente es un ejemplo aparte con la pérdida solo en ese mensaje. Así el modelo aprende exactamente lo que verá al generar: la plantilla de Qwen3 borra el `<think>` de los mensajes anteriores, y entrenar la conversación entera enseñaría una primera ronda sin razonamiento.
- **DPO con herramientas.** En los pares `tools` la pérdida cubre también el mensaje con los resultados de la herramienta. Con `--condition visible` el problema no existe, pero quedan 262 de los 635 pares del conjunto combinado. `--drop-longer` descarta los pares que no caben en `--max-length` en vez de truncarlos, porque truncar puede cortar el `<answer>` de ambos lados.
- **Generación lenta.** GRPO genera con `transformers`, sin vLLM, a menos que se instale y se pase `--use-vllm` (no probado). Es lo que más pesa en el tiempo.

## 5. Medir un modelo entrenado

Con el mismo protocolo de la línea base: 90 instancias de `eval`, 5 muestras, mismas semillas y muestreo. El conjunto es idéntico al de la línea base (hay un test que compara su huella).

```bash
python scripts/run_pilot.py --stage eval_final --models Qwen/Qwen3-1.7B --thinking on \
    --conditions visible --max-new-tokens 4096 --n-samples 5 --batch-size 16 \
    --adapter runs/sft/adapter --adapter-name sft --out results/entrenados/sft
python scripts/analyze_results.py results/entrenados/sft
```

Sin `--conditions` evalúa `visible` y `tools`. Para comparar contra el base, conviene medirlo en el mismo trabajo y la misma GPU (la misma orden sin `--adapter`): el pass@1 del base varió entre 53/90 y 64/90 según la corrida. Para una medición rápida durante el entrenamiento, `--n-samples 1` (solo pass@1) cuesta una quinta parte. Los rollouts del adaptador quedan en un archivo con su propia etiqueta (`...+think+lora:sft`), así que varias corridas pueden convivir en una carpeta. Si el verificador cambia, `scripts/reevaluate.py` vuelve a calificar lo guardado sin correr los modelos otra vez.

## 6. Curvas y auditoría

```bash
python scripts/plot_training.py runs/grpo runs/sft_grpo --out runs/curvas_recompensa.png
python scripts/plot_training.py runs/grpo --metric frac_reward_zero_std --smooth 3 --out runs/curva_senal.png
python scripts/plot_training.py runs/sft runs/dpo --metric loss --out runs/curvas_perdida.png
```

`train_log.json` guarda por paso la recompensa media (`reward`), su desviación (`reward_std`), el largo medio de las respuestas (`completions/mean_length`), la fracción cortada por el tope (`completions/clipped_ratio`) y la fracción de grupos sin variación (`frac_reward_zero_std`). Esta última es la medida directa de "falta de señal": si es cercana a 1, el grupo no enseña nada. En DPO, las curvas útiles son `loss`, `rewards/margins` y `rewards/accuracies`.

**Reward hacking.** GRPO deja en cada carpeta:

- `reward_errors.jsonl`: tipos de error acumulados de la recompensa en cada paso. Un cambio brusco en la mezcla (por ejemplo, que `wrong_value` caiga y `ok` suba mientras el largo se desploma) merece una revisión.
- `completions.jsonl`: 1 de cada 4 respuestas (`--trace-every`), con su recompensa y su tipo de error. Es una de las fuentes de la **auditoría manual de trazas exitosas**: se toman unas 50 con recompensa 1 y se revisa si los datos son los correctos y si el razonamiento es coherente. `scripts/audit_sample.py <carpeta o completions.jsonl> --n 50 --out auditoria.csv` arma la hoja.

Señales a vigilar (ver la sección 4.5 de la propuesta): respuestas casi idénticas entre prompts distintos, `visible` con acierto parejo cercano al 50 % en disponibilidad (el atajo "siempre alcanza"), largo de respuesta que se desploma, y razonamiento que contradice al bloque.

## 7. Peteroa

Peteroa es un cluster con H100; los trabajos se lanzan con SLURM. Los dos trabajos corridos son la referencia: [`results/sft_peteroa/sft_y_eval.sbatch`](../results/sft_peteroa/sft_y_eval.sbatch) (SFT y evaluación del SFT y del base) y [`results/sft_grpo_peteroa/grpo_desde_sft.sbatch`](../results/sft_grpo_peteroa/grpo_desde_sft.sbatch) (GRPO desde el SFT y su evaluación). Para un trabajo nuevo, copia el más parecido y cambia el nombre, las órdenes y las carpetas de salida. Para GRPO desde el base (camino 4), el segundo sin `--init-adapter`.

**Espacio.** El `/home` de la cuenta tiene 50 GB y está casi lleno. El repo, el entorno virtual, la caché de Hugging Face y los temporales van en `/workspace1/grupo5-iagenerativa` (200 GB): `harness/`, `venv/`, `hf_cache/`, `tmp/` y `pip_cache/`, con las variables de entorno que fija cada `.sbatch`.

**Cabecera.** `sbatch` exige `--comment` (una descripción del trabajo) y `--qos=regular`, que permite como máximo 1 día. Ejemplo mínimo:

```bash
#!/usr/bin/env bash
#SBATCH --job-name=grpo-desde-base
#SBATCH --comment="Curso Inteligencia Artificial Generativa (IIC3694), profesor Alvaro Soto: GRPO con LoRA de Qwen3-1.7B"
#SBATCH --qos=regular
#SBATCH --partition=peteroa-default
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=1-00:00:00
#SBATCH --output=/workspace1/grupo5-iagenerativa/harness/logs/%x-%j.log
set -euo pipefail
W=/workspace1/grupo5-iagenerativa
cd $W/harness
source $W/venv/bin/activate
export HF_HOME=$W/hf_cache TMPDIR=$W/tmp PIP_CACHE_DIR=$W/pip_cache PYTHONIOENCODING=utf-8 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
python scripts/train_grpo.py --max-steps 2 --out runs/humo_grpo_base ...   # humo
python scripts/train_grpo.py --max-steps 45 --max-minutes 600 --out runs/grpo_base ...
```

**Lanzar y seguir.**

```bash
sbatch mi_trabajo.sbatch          # devuelve el número del trabajo
squeue -u $USER                   # estado en la cola
tail -f /workspace1/grupo5-iagenerativa/harness/logs/<nombre>-<numero>.log
scancel <numero>                  # cancelar
```

**DPO sobre el SFT.** `train_dpo.py --init-adapter runs/<sft>/adapter` funde el SFT con el base (en `MERGED_DIR`, por omisión `/tmp/inventory_harness_fundidos`; en Peteroa conviene `$W/tmp/fundidos`) y entrena el DPO encima, con el SFT como referencia. Para evaluarlo: `run_pilot.py --init-adapter runs/<sft>/adapter --adapter runs/<dpo>/adapter`. Con `--backend vllm`, cada evaluación con adaptador debe mostrar en el log `adaptador fundido en ...`.

**vLLM en Peteroa.** Va en un entorno aparte, `/workspace1/grupo5-iagenerativa/venv_vllm` (vLLM 0.34.0, torch 2.14), para no cambiar las versiones del entorno de entrenamiento (`venv`). En un `.sbatch`, la evaluación se corre en un subshell: `( source $W/venv_vllm/bin/activate && python scripts/run_pilot.py --backend vllm ... )`.

**Evaluación final.** `--stage eval_final` mide las 90 instancias de `eval` y `--stage test_final` las 90 de `test`, ambas con 5 muestras. `test` se corre una sola vez, al final, con todo congelado.

Los adaptadores quedan en `runs/` y las evaluaciones en `results/eval_peteroa/`, dentro del cluster. Lo que se reporta se copia al repo en una carpeta de `results/`, con el `.sbatch`, el log y el adaptador en zip (Git LFS), como en `results/sft_peteroa/`.

## 8. Kaggle

Los cuadernos de Kaggle están en la [guía de Kaggle](guia_kaggle.md): GRPO desde el base (`grpo_curva_kaggle.ipynb`, sección 6), DPO (`dpo_kaggle.ipynb`, sección 8) y la evaluación de esos adaptadores en `eval` (`evaluar_grpo_kaggle.ipynb`, sección 9). En la T4 no hay bf16, así que entrenan en fp16, con dos semillas en paralelo, una por GPU.
