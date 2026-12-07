#!/usr/bin/env bash
#SBATCH --job-name=p9-sft-mixto
#SBATCH --comment="Curso Inteligencia Artificial Generativa (IIC3694), profesor Alvaro Soto: SFT con LoRA de Qwen3-1.7B con trazas visible y tools de los tres niveles, y evaluacion"
#SBATCH --qos=regular
#SBATCH --partition=peteroa-default
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=1-00:00:00
#SBATCH --output=/workspace1/grupo5-iagenerativa/harness/logs/%x-%j.log
# SFT mixto: trazas visible E+M+H (datos_combinados, las mismas del SFT (todo)) mas trazas tools nativas E+M+H
# (datos_tools_nativo, las mismas del SFT tools mas hard). Decidido con eval: tools es lo unico que sirve en tools
# y hard en el SFT es lo que mejora hard. Despues: eval y, sin cambiar nada, test una sola vez.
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
md5sum results/datos_sft_mixto/sft.jsonl
paso() { echo; echo "=== $(date '+%F %T') $1 ==="; }
COMUN="--backend vllm --models Qwen/Qwen3-1.7B --thinking on --conditions tools visible"
evaluar() {
  local etapa=$1 nombre=$2; shift 2
  paso "Evaluacion $nombre ($etapa, tools + visible, 5 muestras)"
  local salida=$W/tmp/$nombre.${SLURM_JOB_ID:-0}.txt
  if ( source $W/venv_vllm/bin/activate && python scripts/run_pilot.py --stage $etapa $COMUN "$@" --out results/eval_peteroa/$nombre ) 2>&1 | tee $salida; then
    if ! grep -q "adaptador fundido en" $salida; then
      echo "AVISO $nombre: no aparece 'adaptador fundido en': estaria midiendo el base"
    fi
    python scripts/analyze_results.py results/eval_peteroa/$nombre || echo "AVISO: analyze_results fallo en $nombre"
    cat results/eval_peteroa/$nombre/rollouts_*.jsonl | wc -l
  else
    echo "FALLO la evaluacion $nombre"
  fi
}
SFT="--data results/datos_sft_mixto/sft.jsonl --condition all --difficulties easy medium hard --max-length 8192 --batch-size 2 --grad-accum 8 --gradient-checkpointing"

paso "1/4 Prueba de humo del SFT mixto (3 pasos)"
python scripts/train_sft.py $SFT --max-steps 3 --out runs/humo_sft_mixto

paso "2/4 SFT mixto (visible + tools, tres niveles)"
python scripts/train_sft.py $SFT --out runs/sft_mixto
python scripts/plot_training.py runs/sft_mixto --metric loss --out runs/sft_mixto/curva_perdida.png

paso "3/4 Evaluacion en eval"
evaluar eval_final eval_sft_mixto --adapter runs/sft_mixto/adapter

paso "4/4 Evaluacion en test (una sola vez, sin cambiar nada)"
evaluar test_final test_sft_mixto --adapter runs/sft_mixto/adapter

paso "LISTO"
