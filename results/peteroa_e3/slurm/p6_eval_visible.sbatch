#!/usr/bin/env bash
#SBATCH --job-name=p6-eval-visible
#SBATCH --comment="Curso Inteligencia Artificial Generativa (IIC3694), profesor Alvaro Soto: evaluacion pass@1/pass@5 de Qwen3-1.7B base, SFT, SFT->GRPO, GRPO y DPO"
#SBATCH --qos=regular
#SBATCH --partition=peteroa-default
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=1-00:00:00
#SBATCH --output=/workspace1/grupo5-iagenerativa/harness/logs/%x-%j.log
# P6: evaluacion en tools y visible del base, SFT E+M, SFT E+M -> GRPO, GRPO desde el base y DPO visible.
# Reemplaza las evaluaciones de los trabajos 12464 y 12465, que fallaron al arrancar vLLM (flashinfer).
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
paso "Evaluaciones"
evaluar base
evaluar sft_visible_em --adapter runs/sft_visible_em/adapter
evaluar sft_grpo --adapter runs/grpo_desde_sft/adapter
evaluar grpo_base --adapter runs/grpo_base/adapter
evaluar dpo_visible --init-adapter runs/sft_visible_em/adapter --adapter runs/dpo_visible/adapter

paso "LISTO"
