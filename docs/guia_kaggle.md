# Guía para correr en Kaggle

Kaggle da 30 horas de GPU por semana y una versión guardada corre en segundo plano hasta 12 horas, aunque el computador esté apagado. Todos los cuadernos de esta guía usan **GPU T4 x2**: casi siempre una corrida por GPU. Para correr en Peteroa, ver la [guía de entrenamiento](guia_entrenamiento.md#7-peteroa).

| Cuaderno | Qué hace | Sección |
|---|---|---|
| `qwen_objetivo_kaggle.ipynb` | Línea base de Qwen3-1.7B en `eval` y respuestas en `train` | 3 |
| `qwen_profesor_kaggle.ipynb` | Trazas del Qwen3-8B y datos SFT/DPO | 4 |
| `linea_base_otros_kaggle.ipynb` | Línea base de otros modelos | 5 |
| `grpo_curva_kaggle.ipynb` | GRPO desde el base, dos semillas (camino 4) | 6 |
| `sft_grpo_kaggle.ipynb` | GRPO desde el adaptador del SFT (camino 3) | 7 |
| `dpo_kaggle.ipynb` | DPO, dos semillas (camino 5) | 8 |
| `evaluar_grpo_kaggle.ipynb` | pass@1 o pass@5 en `eval` de los adaptadores GRPO o DPO | 9 |

## 1. Cuenta

Crea una cuenta en kaggle.com y verifica tu teléfono (*Settings > Phone verification*). Sin eso no se habilitan la GPU ni el acceso a Internet, que hace falta para descargar el modelo.

## 2. Pasos comunes

**Zip del código.** En la carpeta del repo:

```bash
python scripts/package_for_colab.py        # o: uv run python scripts/package_for_colab.py
```

Crea `dist/inventory_harness_colab.zip` (sin `data/` ni `results/`) y lo prueba en una carpeta vacía; debe terminar con `Comprobado desde una carpeta vacia.` El zip está en el repo, pero hay que regenerarlo cuando cambia el código. `--out` le pone otro nombre.

**Dataset.** *Create > New Dataset*, privado, con el zip del código y lo que pida cada cuaderno. Kaggle descomprime los zip; los cuadernos encuentran el código igual.

**Cuaderno.** *Create > New Notebook > File > Import Notebook* con el `.ipynb` de `notebooks/`. *Add Input* con el dataset. *Settings*: **Accelerator: GPU T4 x2** e **Internet: On**. *Save Version > Save & Run All (Commit)* y ya puedes cerrar la página.

**Resultados.** En la página del cuaderno, *Version history*, la versión guardada y su pestaña **Output**.

**Si una corrida no termina.** Los cuadernos que generan con `run_pilot.py` (secciones 3 a 5) continúan donde quedaron: agrega la salida anterior como entrada (*Add Input > Your Work*, el mismo cuaderno, o un dataset con esas carpetas) y guarda otra versión, sin cambiar la configuración. Si el log dice `ya contiene otra corrida` u `OMITIDO`, cambiaste la configuración de esa tanda: vuelve a los valores anteriores y no borres rollouts. Un modelo con estado `no_cargo` no detiene a los demás; el mensaje de error dice por qué. Los cuadernos de entrenamiento (6 a 8) no continúan: `MINUTOS` los detiene antes del tope y guarda el adaptador con lo hecho.

## 3. Modelo objetivo (`qwen_objetivo_kaggle.ipynb`)

Línea base de Qwen3-1.7B sobre `eval` y respuestas sobre `train` para SFT/DPO. Con dos GPU, las dos tandas corren al mismo tiempo, una en cada GPU. El cuaderno se detiene a las 11 horas (`LIMITE_HORAS`) para guardar antes del tope de Kaggle.

**Dataset.** Si no hay corrida anterior, basta con el zip del código. Para continuar una corrida que empezó en Colab: la carpeta `Mi unidad/inventory_harness/` de Google Drive tiene el zip del código y los `results/` que guardaron los cuadernos de Colab. Clic derecho en la carpeta > *Descargar*, y sube a Kaggle el zip que entrega Drive.

Opcional: ejecuta las celdas 1 y 2 a mano antes de guardar la versión. La 2 debe decir `linea_base_qwen17b: copiada ... se continua`.

**Salida:** `resultados_qwen17b.zip`, con `linea_base_qwen17b`, `trazas_qwen17b` y `datos_derivados_qwen17b`. Para continuar, crea un dataset nuevo con esas carpetas, que reemplace al anterior como entrada, y guarda otra versión.

## 4. Profesor Qwen3-8B (`qwen_profesor_kaggle.ipynb`)

Corre Qwen3-8B sobre las tareas de `train` para dar respuestas correctas donde Qwen3-1.7B no las tiene, y arma los datos SFT/DPO con ambos modelos. En float16 pesa 16 GB: se reparte entre las dos T4.

1. **Dataset** con dos archivos: el zip del código actualizado (trae `scripts/pending_prompts.py`) y `resultados_qwen17b.zip`, la salida de la corrida del 1.7B.
2. **Paso 1, prueba** (`PASO = 1`, ya viene así): corre 9 prompts donde el 1.7B nunca acertó, con 2 muestras. La sección 6 del log dice cuántos resolvió el 8B y cuánto tardó por respuesta.
3. **Paso 2, pendientes** (`PASO = 2`): los 71 prompts sin respuesta correcta. Agrega como entrada la salida de la versión anterior (*Add Input > Your Work*) para no repetir la prueba, y guarda otra versión.
4. **Paso 3, todo** (`PASO = 3`, opcional): los 180 prompts, para que todas las trazas SFT vengan del 8B. Igual que el paso 2, con la salida anterior como entrada.

Cada versión deja en *Output* `resultados_qwen8b.zip`, con `trazas_qwen8b`, `datos_derivados_qwen8b` y las listas de pendientes.

### Corrida grande con vLLM (pasos 0 y 4)

Con `transformers`, el 8B generó ~21 tok/s en las dos T4 (360 rollouts tomaron 6,9 h de GPU), así que ~7.200 rollouts serían del orden de 100 h. vLLM atiende muchas secuencias a la vez y se espera que sea mucho más rápido, pero **su velocidad real en la T4 de Kaggle no está medida**: el paso 0 la mide.

- **Paso 0, prueba de velocidad** (`PASO = 0`, `BACKEND = "vllm"`): 18 instancias de `train` con 4 muestras (144 rollouts). En el log, la sección 6b imprime los tok/s y el porcentaje de aciertos. Con ~21 tok/s como referencia de `transformers`, decide si la corrida grande cabe en la cuota de Kaggle. Para comprobar que vLLM no cambia los resultados, repite con `BACKEND = "hf"` (más lento: baja `HUMO_N` a 9 y `MUESTRAS_HUMO` a 2) y compara los aciertos de las dos carpetas.
- **Paso 4, corrida grande** (`PASO = 4`): 130 instancias por celda (1.170 en total, que incluyen las 90 de antes) con 2 muestras por prompt en las dos condiciones, igual que las corridas anteriores (4.680 rollouts, ~10 h de GPU en total con el 8B, ~2,6 h por persona si son cuatro). Para repartirla, cada persona pone un `SHARD` distinto (`"1/3"`, `"2/3"`, `"3/3"`) con el mismo zip de código; cada una obtiene su `resultados_trazas_<modelo>_vllm_parte<i>de<N>.zip`. Si una sesión no termina, agrega su salida como entrada y vuelve a correr: continúa donde quedó.
- `MODELO = "Qwen/Qwen3-1.7B"` en el paso 4 genera las respuestas incorrectas para los pares DPO sobre las mismas instancias.
- Los datos SFT/DPO se arman después, en el repositorio, juntando todas las carpetas: `python scripts/build_training_data.py <partes del 8B> <partes del 1.7B> --out results/datos_derivados`. Las partes deben ser disjuntas, venir del mismo zip y tener la misma semilla y el mismo `n_per_cell`; si no, el script lo avisa.
- Una carpeta hecha con `transformers` no se puede continuar con vLLM (ni al revés): `run_pilot.py` lo rechaza porque la configuración de generación cambió.
- Si vLLM no arranca en la T4, el log lo dirá en la instalación o en la carga del modelo; la alternativa es un checkpoint AWQ en una sola GPU.

## 5. Línea base de otros modelos (`linea_base_otros_kaggle.ipynb`)

Mide pass@1 y pass@5 sobre `eval`, con las mismas instancias que la línea base de Qwen3-1.7B con thinking, para Llama-3.2-1B, Qwen3-1.7B y Qwen3-4B sin thinking (GPU 0) y Qwen3-0.6B con thinking (GPU 1). No usa `train`. El dataset lleva solo el zip del código.

En *Output* queda `resultados_otros_modelos.zip`, con `linea_base_sin_think` y `linea_base_qwen06b`. Si la tanda con thinking no terminó, agrega esa salida como entrada y guarda otra versión.

## 6. GRPO desde el base (`grpo_curva_kaggle.ipynb`)

Entrena GRPO en las dos T4, una semilla por GPU (2026 y 2027), en `visible` con easy y medium; hard queda sin ver. Los prompts de entrenamiento se generan dentro del cuaderno, así que el dataset lleva solo el zip del código. El piloto de la Entrega 2 usó `results/grpo_kaggle/codigo_grpo_kaggle.zip` ([resultados](../results/grpo_kaggle/README.md)).

Con `MINUTOS = 150` (el valor por omisión) la corrida dura unas 3 horas, que salen de la cuota semanal de 30. El piloto tardó unos 200 s por paso e hizo 42 y 45 pasos. En *Output* quedan `curva_recompensa.png`, `curva_senal.png` y `resultados_grpo.zip` (adaptadores, respuestas y registros).

**Cómo leer la curva.** `reward` es el promedio de las respuestas de cada paso. `frac_reward_zero_std` es la fracción de grupos en que todas las respuestas tienen la misma recompensa: si es cercana a 1, GRPO no tiene de dónde aprender. Con pocos pasos y pocos prompts por paso, la recompensa sube poco o con ruido.

**Precauciones.** `LARGO = 2048` corta respuestas con thinking: en el piloto llegó al tope el 10,5 %. La evaluación en `eval` usa 4.096 tokens, y las curvas miden recompensa durante `train`. La T4 no tiene bf16, por lo que entrena en fp16. Si falta memoria, baja `POR_GPU` a 1. Una prueba con `MODELO = "Qwen/Qwen3-0.6B"` permite comprobar si el problema es el tamaño del modelo.

## 7. SFT seguido de GRPO (`sft_grpo_kaggle.ipynb`)

Parte del adaptador del SFT y sigue con GRPO, con la misma configuración que la sección 6 y una sola semilla. Mientras la GPU 0 entrena, la GPU 1 evalúa el SFT en `eval` (1 muestra); al final evalúa SFT → GRPO. El dataset lleva `codigo_grpo_kaggle.zip` y `results/sft_peteroa/adaptador_sft_visible_em.zip`. Con `MINUTOS = 45` toma cerca de 1 h 20 min. **Solo se probó la sintaxis, no en una GPU**: la corrida reportada del camino 3 se hizo en Peteroa ([resultados](../results/sft_grpo_peteroa/README.md)).

## 8. DPO (`dpo_kaggle.ipynb`)

Una corrida por T4, con las semillas 2026 y 2027. Configuración por omisión: `CONDICION = "visible"`, 3 épocas, 16 pares por paso (`POR_GPU = 1`, `ACUM = 16`, para que quepa en 16 GB), tasa 2e-5, β = 0,1, `LARGO = 4096` con `--drop-longer` y `MINUTOS = 150` como tope por corrida.

- **Dataset:** solo el zip del código (necesita `train_dpo.py` con `--drop-longer`). El zip no trae `results/`, así que el cuaderno usa un `dpo.jsonl` de la entrada si hay uno, o descarga el conjunto combinado del repositorio en el commit `7dd2db8` y verifica su huella SHA-256.
- **No filtra por dificultad:** entrena con easy, medium y hard. Para dejar hard sin ver, como en GRPO, hay que agregar `--difficulties easy medium` a la orden de `train_dpo.py` en la sección 6 del cuaderno.
- **Salida:** `curva_perdida.png`, `curva_margen.png`, `curva_exactitud.png` y `resultados_dpo.zip` (adaptadores en `runs/dpo_s<semilla>/adapter`, curvas y logs).
- **Primera corrida** (25 de noviembre): 230 pares tras descartar los largos, 45 pasos, 78 y 68 minutos. Resultados en [`results/dpo_kaggle`](../results/dpo_kaggle/README.md). Los adaptadores (127 MB) no están en el repo: quedaron en el *Output* del cuaderno en Kaggle.

## 9. Evaluar adaptadores GRPO o DPO (`evaluar_grpo_kaggle.ipynb`)

Mide los adaptadores de las semillas 2026 y 2027 en las 90 instancias `visible` de `eval` de la línea base (el cuaderno comprueba la huella), con thinking y 4.096 tokens. Se configura en la primera celda de código:

- **`METODO`**: `"grpo"` busca `runs/grpo_s<semilla>/adapter` (en `resultados_grpo.zip`); `"dpo"` busca `runs/dpo_s<semilla>/adapter` (en `resultados_dpo.zip`).
- **`MUESTRAS`**: 1 mide pass@1; 5 agrega pass@5, que falta para GRPO y DPO.
- **`EVALUAR_BASE`**: `True` vuelve a correr el modelo base en el mismo entorno, para comparar con el mismo protocolo. `False` ahorra esa corrida si la base ya se midió así.

**Dataset:** un zip de código (sirve `results/grpo_kaggle/codigo_grpo_kaggle.zip`) y el zip de resultados del método. Para GRPO, `results/grpo_kaggle/resultados_grpo.zip`, guardado con Git LFS (`git lfs pull` para traerlo). Para DPO, `resultados_dpo.zip` del *Output* de `dpo_kaggle.ipynb`. Corre con una o dos GPU y deja `resultados_eval_<metodo>_pass<muestras>.zip` con `resumen.md` y los rollouts de cada modelo.

Evaluaciones ya hechas con 1 muestra: [GRPO](../results/grpo_kaggle/eval_pass1/resumen.md) y [DPO](../results/dpo_kaggle/eval_pass1/resumen.md).

## Cuadernos de Colab (etapa del Desafío)

`piloto_colab.ipynb`, `qwen_objetivo_colab.ipynb` y `tools_nativo_colab.ipynb` son de la etapa del Desafío y ya no se usan. Leen el zip del código desde `Mi unidad/inventory_harness/inventory_harness_colab.zip` y guardan los resultados en esa misma carpeta de Drive. Si Colab se desconecta, se vuelve a ejecutar todo con la misma configuración y cada tanda continúa donde quedó.
