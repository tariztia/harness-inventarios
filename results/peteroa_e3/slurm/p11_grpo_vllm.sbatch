#!/bin/bash
#SBATCH --job-name=p11-grpo-vllm
#SBATCH --comment="Curso Inteligencia Artificial Generativa (IIC3694), profesor Alvaro Soto: GRPO desde el base con generacion en vLLM y su evaluacion (LoRA, Qwen3-1.7B)"
#SBATCH --qos=regular
#SBATCH --partition=peteroa-default
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=04:00:00
#SBATCH --output=/workspace1/grupo5-iagenerativa/harness/logs/%x-%j.log
# PR #11: GRPO desde el base (camino 4) con vLLM en modo colocate, con los pasos que caben en 70 min de H100
# segun la prueba de 5 pasos (trabajo 12600: 9,8 s por paso, frente a ~82 con transformers; 380 pasos ~ 62 min). Mismos hiperparametros que el GRPO original (p2_p4_visible.sbatch),
# salvo el numero de pasos. Se fijan los pasos (no se corta por tiempo) porque la tasa depende del total;
# --max-minutes 75 queda solo como resguardo. Se reporta como corrida adicional del ciclo de iteracion.
# Uso: sbatch --export=ALL,PASOS=<n> p11_grpo_vllm.sbatch
set -euo pipefail
: "${PASOS:?falta PASOS}"
W=/workspace1/grupo5-iagenerativa
cd $W/harness
export HF_HOME=$W/hf_cache TMPDIR=$W/tmp PIP_CACHE_DIR=$W/pip_cache PYTHONIOENCODING=utf-8 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export MERGED_DIR=$W/tmp/fundidos
export VLLM_USE_FLASHINFER_SAMPLER=0
echo "GPU asignada por SLURM: ${CUDA_VISIBLE_DEVICES:-?}  codigo: $(cat CODIGO_COMMIT 2>/dev/null)  pasos: $PASOS"
nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv
md5sum scripts/train_grpo.py data/train_extra.jsonl
paso() { echo; echo "=== $(date '+%F %T') $1 ==="; }
GRPO="--train-file data/train_extra.jsonl --seed 2026 --num-generations 8 --batch-size 4 --grad-accum 4 --max-completion-length 2048 --learning-rate 2e-5 --loss-type dapo --beta 0 --gradient-checkpointing --trace-every 4 --logging-steps 1"
COMUN="--backend vllm --models Qwen/Qwen3-1.7B --thinking on --conditions tools visible"
evaluar() {
  local etapa=$1 nombre=$2; shift 2
  paso "Evaluacion $nombre ($etapa, tools + visible, 5 muestras)"
  local salida=$W/tmp/$nombre.${SLURM_JOB_ID:-0}.txt
  if ( source $W/venv_vllm/bin/activate && python scripts/run_pilot.py --stage $etapa $COMUN "$@" --out results/eval_peteroa/$nombre ) 2>&1 | tee $salida; then
    if ! grep -q "adaptador fundido en" $salida; then
      echo "AVISO $nombre: no aparece 'adaptador fundido en': estaria midiendo el base"
    fi
    ( source $W/venv_vllm/bin/activate && python scripts/analyze_results.py results/eval_peteroa/$nombre ) || echo "AVISO: analyze_results fallo en $nombre"
    cat results/eval_peteroa/$nombre/rollouts_*.jsonl | wc -l
  else
    echo "FALLO la evaluacion $nombre"
  fi
}

paso "1/3 GRPO desde el base con vLLM, easy + medium, $PASOS pasos"
( source $W/venv_grpo_vllm/bin/activate
  rm -rf runs/grpo_base_vllm
  python scripts/train_grpo.py $GRPO --use-vllm --difficulties easy medium --max-steps $PASOS --max-minutes 75 --out runs/grpo_base_vllm )
$W/venv/bin/python scripts/plot_training.py runs/grpo_base_vllm --metric reward --smooth 5 --out runs/grpo_base_vllm/curva_recompensa.png || true
$W/venv/bin/python scripts/plot_training.py runs/grpo_base_vllm --metric frac_reward_zero_std --smooth 5 --out runs/grpo_base_vllm/curva_senal.png || true

paso "2/3 Evaluacion en eval"
evaluar eval_final eval_grpo_base_vllm --adapter runs/grpo_base_vllm/adapter

paso "3/3 Evaluacion en test (una sola vez, sin cambiar nada)"
evaluar test_final test_grpo_base_vllm --adapter runs/grpo_base_vllm/adapter

paso "LISTO"
