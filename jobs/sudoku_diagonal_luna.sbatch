#!/usr/bin/env bash
# Submit from the repository root. Indices 0-6 use K45 and 7-13 use K50.
#SBATCH --job-name=sudoku-diagonal-luna
#SBATCH --array=0-13%1
#SBATCH --partition=main
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=2
#SBATCH --mem=4G
#SBATCH --time=1-00:00:00
#SBATCH --output=slurm-%x-%A_%a.out

set -euo pipefail
cd "${REPO_DIR:-${SLURM_SUBMIT_DIR:-$PWD}}"
index=${SLURM_ARRAY_TASK_ID:?Set SLURM_ARRAY_TASK_ID to 0 through 13}
[[ "$index" =~ ^([0-9]|1[0-3])$ ]] || exit 2
k=$((45 + 5 * (index / 7)))
args=()
case $((index % 7)) in
    0) mode=standard ;;
    1) mode=hidden ;;
    2) mode=hidden; args+=(--no_reward) ;;
    3) mode=hidden; args+=(--reward-polarity flipped) ;;
    4) mode=hidden; args+=(--reward-polarity random --random-reward-seed 0) ;;
    5) mode=explicit ;;
    6) mode=explicit; args+=(--no_reward) ;;
esac
export OPENBLAS_NUM_THREADS=1
backend=${BACKEND:-cliproxy}
if [[ "$backend" == cliproxy ]]; then
    args+=(--model gpt-6-luna --reasoning-effort none)
    if [[ -n "${ENV_FILE:-}" ]]; then args+=(--env_file "$ENV_FILE"); fi
elif [[ "$backend" == mock ]]; then
    args+=(--model mock)
else
    echo "Expected BACKEND=cliproxy or mock" >&2
    exit 2
fi
exec "${ENV_PREFIX:-$PWD/.conda/ablation}/bin/python" -u -m experiments.game24_custom.game24_hidden_icrl \
    --backend "$backend" --think --env "sudoku_k$k" --diagonal "$mode" \
    --num_samples "${SAMPLES:-100}" --rounds "${ROUNDS:-51}" \
    --concurrency "${CONCURRENCY:-3}" --max_tokens "${MAX_TOKENS:-1000}" \
    --tag "slurm-${SLURM_ARRAY_JOB_ID:-local}_$index" "${args[@]}" "$@"
