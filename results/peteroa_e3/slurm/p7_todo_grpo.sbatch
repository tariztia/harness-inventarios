#!/usr/bin/env bash
#SBATCH --job-name=p7-todo-grpo
#SBATCH --comment="Curso Inteligencia Artificial Generativa (IIC3694), profesor Alvaro Soto: SFT con LoRA de Qwen3-1.7B con los tres niveles, GRPO medium + hard encima y evaluacion"
#SBATCH --qos=regular
#SBATCH --partition=peteroa-default
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=1-00:00:00
#SBATCH --output=/workspace1/grupo5-iagenerativa/harness/logs/%x-%j.log
# Ciclo de iteracion: SFT visible con easy + medium + hard (mismas trazas E+M que el SFT de noviembre, mas hard;
# datos_combinados) y GRPO desde ese SFT con medium + hard, 45 pasos, misma configuracion que SFT -> GRPO.
# Hipotesis: SFT -> GRPO no ayudo porque sin hard el 82 % de los grupos no tenia senal. Evaluacion P6 de ambos.
set -euo pipefail
W=/workspace1/grupo5-iagenerativa
cd $W/harness
source $W/venv/bin/activate
export HF_HOME=$W/hf_cache TMPDIR=$W/tmp PIP_CACHE_DIR=$W/pip_cache PYTHONIOENCODING=utf-8 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export MERGED_DIR=$W/tmp/fundidos
# flashinfer no compila su muestreador en Peteroa (headers del sistema); vLLM usa el de PyTorch.
export VLLM_USE_FLASHINFER_SAMPLER=0
echo "GPU asignada por SLURM: ${CUDA_VISIBLE_DEVICES:-?}  codigo: $(cat CODIGO_COMMIT 2>/dev/null)"
nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv
paso() { echo; echo "=== $(date '+%F %T') $1 ==="; }
GRPO="--train-file data/train_extra.jsonl --seed 2026 --num-generations 8 --batch-size 4 --grad-accum 4 --max-completion-length 2048 --learning-rate 2e-5 --loss-type dapo --beta 0 --gradient-checkpointing --trace-every 4 --logging-steps 1"
EVAL="--stage eval_final --backend vllm --models Qwen/Qwen3-1.7B --thinking on --conditions tools visible"
# Evaluacion P6 con vLLM (entorno aparte, venv_vllm). Si falla, avisa y sigue: el entrenamiento ya quedo guardado.
evaluar() {
  local nombre=$1; shift
  paso "Evaluacion $nombre (eval, tools + visible, 5 muestras)"
  local salida=$W/tmp/eval_$nombre.${SLURM_JOB_ID:-0}.txt
  if ( source $W/venv_vllm/bin/activate && python scripts/run_pilot.py $EVAL "$@" --out results/eval_peteroa/eval_$nombre ) 2>&1 | tee $salida; then
    if [[ " $* " == *" --adapter "* ]] && ! grep -q "adaptador fundido en" $salida; then
      echo "AVISO eval_$nombre: no aparece 'adaptador fundido en': estaria midiendo el base"
    fi
    python scripts/analyze_results.py results/eval_peteroa/eval_$nombre || echo "AVISO: analyze_results fallo en eval_$nombre"
  else
    echo "FALLO la evaluacion eval_$nombre"
  fi
}
SFT="--data results/datos_combinados/sft.jsonl --condition visible --difficulties easy medium hard --max-length 8192 --batch-size 2 --grad-accum 8 --gradient-checkpointing"

paso "1/5 Prueba de humo del SFT (3 pasos)"
python scripts/train_sft.py $SFT --max-steps 3 --out runs/humo_sft_todo

paso "2/5 SFT visible con los tres niveles"
python scripts/train_sft.py $SFT --out runs/sft_visible_todo
python scripts/plot_training.py runs/sft_visible_todo --metric loss --out runs/sft_visible_todo/curva_perdida.png

paso "3/5 Prueba de humo del GRPO medium + hard desde ese SFT (2 pasos)"
python scripts/train_grpo.py $GRPO --init-adapter runs/sft_visible_todo/adapter --difficulties medium hard --max-steps 2 --out runs/humo_grpo_todo

paso "4/5 GRPO medium + hard desde el SFT con los tres niveles, 45 pasos"
python scripts/train_grpo.py $GRPO --init-adapter runs/sft_visible_todo/adapter --difficulties medium hard --max-steps 45 --max-minutes 600 --out runs/sft_todo_grpo
python scripts/plot_training.py runs/sft_todo_grpo --metric reward --smooth 3 --out runs/sft_todo_grpo/curva_recompensa.png
python scripts/plot_training.py runs/sft_todo_grpo --metric frac_reward_zero_std --smooth 3 --out runs/sft_todo_grpo/curva_senal.png

paso "5/5 Evaluaciones"
evaluar sft_visible_todo --adapter runs/sft_visible_todo/adapter
evaluar sft_todo_grpo --adapter runs/sft_todo_grpo/adapter

paso "LISTO"
