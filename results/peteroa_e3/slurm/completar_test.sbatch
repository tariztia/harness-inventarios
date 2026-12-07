#!/usr/bin/env bash
#SBATCH --job-name=completar-test
#SBATCH --comment="Curso Inteligencia Artificial Generativa (IIC3694), profesor Alvaro Soto: completar una muestra faltante del test final"
#SBATCH --qos=debug
#SBATCH --partition=peteroa-default
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=00:40:00
#SBATCH --output=/workspace1/grupo5-iagenerativa/harness/logs/%x-%j.log
set -euo pipefail
W=/workspace1/grupo5-iagenerativa
cd $W/harness
export HF_HOME=$W/hf_cache TMPDIR=$W/tmp PIP_CACHE_DIR=$W/pip_cache PYTHONIOENCODING=utf-8 MERGED_DIR=$W/tmp/fundidos
source $W/venv_vllm/bin/activate
echo "VLLM_USE_FLASHINFER_SAMPLER=$VLLM_USE_FLASHINFER_SAMPLER"
export VLLM_USE_FLASHINFER_SAMPLER=0
python scripts/run_pilot.py --stage test_final --backend vllm --models Qwen/Qwen3-1.7B --thinking on --conditions tools visible --adapter runs/sft_visible_em/adapter --out results/eval_peteroa/test_sft_visible_em
python scripts/analyze_results.py results/eval_peteroa/test_sft_visible_em
cat results/eval_peteroa/test_sft_visible_em/rollouts_*.jsonl | wc -l
python scripts/run_pilot.py --stage test_final --backend vllm --models Qwen/Qwen3-1.7B --thinking on --conditions tools visible --adapter runs/grpo_desde_sft/adapter --out results/eval_peteroa/test_sft_grpo
python scripts/analyze_results.py results/eval_peteroa/test_sft_grpo
cat results/eval_peteroa/test_sft_grpo/rollouts_*.jsonl | wc -l
