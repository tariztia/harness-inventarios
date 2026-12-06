#!/usr/bin/env bash
#SBATCH --job-name=p5-tools
#SBATCH --comment="Curso Inteligencia Artificial Generativa (IIC3694), profesor Alvaro Soto: SFT y DPO con LoRA de Qwen3-1.7B en la condicion tools (formato nativo) y evaluacion"
#SBATCH --qos=regular
#SBATCH --partition=peteroa-default
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=1-00:00:00
#SBATCH --output=/workspace1/grupo5-iagenerativa/harness/logs/%x-%j.log
# P5: SFT tools (easy + medium; hard solo en eval), prueba de humo del DPO tools (mascara), DPO tools sobre el SFT y evaluacion P6 de ambos.
set -euo pipefail
W=/workspace1/grupo5-iagenerativa
cd $W/harness
source $W/venv/bin/activate
export HF_HOME=$W/hf_cache TMPDIR=$W/tmp PIP_CACHE_DIR=$W/pip_cache PYTHONIOENCODING=utf-8 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export MERGED_DIR=$W/tmp/fundidos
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
SFT="--data results/datos_tools_nativo/sft.jsonl --condition tools --difficulties easy medium --max-length 6144 --batch-size 2 --grad-accum 8 --gradient-checkpointing"
DPO="--init-adapter runs/sft_tools/adapter --data results/datos_tools_nativo/dpo.jsonl --condition tools --difficulties easy medium --drop-longer --max-length 6144 --batch-size 2 --grad-accum 8 --gradient-checkpointing"

paso "1/5 Prueba de humo del SFT tools (3 pasos)"
python scripts/train_sft.py $SFT --max-steps 3 --out runs/humo_sft_tools

paso "2/5 SFT tools completo"
python scripts/train_sft.py $SFT --out runs/sft_tools
python scripts/plot_training.py runs/sft_tools --metric loss --out runs/sft_tools/curva_perdida.png

paso "3/5 Prueba de humo del DPO tools sobre el SFT (2 pasos)"
python scripts/train_dpo.py $DPO --max-steps 2 --out runs/humo_dpo_tools 2>&1 | tee $W/tmp/humo_dpo_tools.txt
grep -q "Adaptador inicial fundido en" $W/tmp/humo_dpo_tools.txt || { echo "ERROR: el SFT no se fundio"; exit 1; }
grep -q "'mascara_tool': True" $W/tmp/humo_dpo_tools.txt || { echo "ERROR: mascara_tool no es True"; exit 1; }
echo "Humo DPO tools OK: SFT fundido y mascara_tool True"

paso "4/5 DPO tools completo (1 epoca, beta 0,3)"
python scripts/train_dpo.py $DPO --epochs 1 --beta 0.3 --out runs/dpo_tools
python scripts/plot_training.py runs/dpo_tools --metric loss --out runs/dpo_tools/curva_perdida.png || true

paso "5/5 Evaluaciones"
evaluar sft_tools --adapter runs/sft_tools/adapter
evaluar dpo_tools --init-adapter runs/sft_tools/adapter --adapter runs/dpo_tools/adapter

paso "LISTO"
