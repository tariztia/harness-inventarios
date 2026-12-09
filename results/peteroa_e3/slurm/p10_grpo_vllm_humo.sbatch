#!/bin/bash
#SBATCH --job-name=p10-grpo-vllm-humo
#SBATCH --comment="Curso Inteligencia Artificial Generativa (IIC3694), profesor Alvaro Soto: prueba corta de GRPO con generacion en vLLM (LoRA, Qwen3-1.7B)"
#SBATCH --qos=regular
#SBATCH --partition=peteroa-default
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=01:00:00
#SBATCH --output=/workspace1/grupo5-iagenerativa/harness/logs/%x-%j.log
# PR #11: GRPO desde el base con vLLM (modo colocate). Prueba de 5 pasos para ver que funciona y medir
# segundos por paso. Mismos hiperparametros que el GRPO original (p2_p4_visible.sbatch).
set -euo pipefail
W=/workspace1/grupo5-iagenerativa
cd $W/harness
source $W/venv_grpo_vllm/bin/activate
export HF_HOME=$W/hf_cache TMPDIR=$W/tmp PIP_CACHE_DIR=$W/pip_cache PYTHONIOENCODING=utf-8 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export VLLM_USE_FLASHINFER_SAMPLER=0
echo "GPU asignada por SLURM: ${CUDA_VISIBLE_DEVICES:-?}  codigo: $(cat CODIGO_COMMIT 2>/dev/null)"
nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv
python -c "import importlib.metadata as m; print({p: m.version(p) for p in ['torch','transformers','trl','peft','vllm']})"
GRPO="--train-file data/train_extra.jsonl --seed 2026 --num-generations 8 --batch-size 4 --grad-accum 4 --max-completion-length 2048 --learning-rate 2e-5 --loss-type dapo --beta 0 --gradient-checkpointing --trace-every 4 --logging-steps 1"

echo "=== $(date '+%F %T') GRPO desde el base con vLLM, 5 pasos ==="
rm -rf runs/humo_grpo_vllm
python scripts/train_grpo.py $GRPO --use-vllm --difficulties easy medium --max-steps 5 --out runs/humo_grpo_vllm
echo "=== $(date '+%F %T') LISTO ==="
python - <<'EOF'
import json
rows = [json.loads(l) for l in open("runs/humo_grpo_vllm/log.jsonl") if '"reward"' in l]
for r in rows:
    print(r["paso"], r["minutos"], "recompensa", round(float(r.get("reward", 0)), 3))
if len(rows) >= 3:
    s = (rows[-1]["minutos"] - rows[0]["minutos"]) * 60 / (rows[-1]["paso"] - rows[0]["paso"])
    print(f"SEGUNDOS_POR_PASO {s:.1f} (sin el primer paso); con transformers eran ~82")
EOF
