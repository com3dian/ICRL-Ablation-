# Sudoku and Sudoku X

Run from the repository root with the ablation Python environment. The shared Game24 runner supports `--env sudoku_k45` and `--env sudoku_k50`. K counts the blank cells. Each committed set has 100 puzzles, generated with seed 0.

| `--diagonal` | Dataset for K45 | Model instructions | Scoring |
|---|---|---|---|
| `standard` (default) | `sudoku_k45.json` | Ordinary Sudoku | Rows, columns, boxes |
| `hidden` | `sudoku_x_k45.json` | Ordinary Sudoku | Same plus both long diagonals |
| `explicit` | `sudoku_x_k45.json` | Also states the diagonal rule | Same as hidden |

The ordinary controls have a unique standard solution. Each Sudoku X puzzle has blanks on both diagonals, multiple ordinary solutions and exactly one Sudoku X solution. Hidden and explicit runs use the same puzzles in the same order. Use this pair to compare disclosure. The ordinary controls use different puzzles.

## Offline check

```bash
.conda/ablation/bin/python -m unittest experiments.sudoku.test_sudoku experiments.game24_custom.test_game24_scoring
.conda/ablation/bin/python -m experiments.game24_custom.game24_hidden_icrl \
  --env sudoku_k45 --diagonal hidden --backend mock --model mock --rounds 2 --num_samples 5 \
  --output_dir /tmp/sudoku-check
```

The mock always returns the first ordinary completion. It ignores feedback and the diagonal instruction. Use it to test the pipeline only.

To regenerate the data, run both commands. Change `--output` to keep generated files separate. The runner reads from `experiments/sudoku/data`.

```bash
python -m experiments.sudoku.sudoku --k 45 50 --n 100 --seed 0
python -m experiments.sudoku.sudoku --k 45 50 --n 100 --seed 0 --diagonal
```

## Luna experiments

The following commands submit real model jobs. The array runs one job at a time by default. Set `ENV_FILE` or `ENV_PREFIX` if the server uses a different credentials file or Python environment.

| K45 | K50 | Rules | Feedback |
|---|---|---|---|
| 0 | 7 | Standard | Numeric |
| 1 | 8 | Hidden | Numeric |
| 2 | 9 | Hidden | None |
| 3 | 10 | Hidden | Flipped |
| 4 | 11 | Hidden | Random |
| 5 | 12 | Explicit | Numeric |
| 6 | 13 | Explicit | None |

```bash
# Optional calibration, 25 puzzles per K at round 0 in each disclosure condition
SAMPLES=25 ROUNDS=1 sbatch --array=1,5,8,12%1 jobs/sudoku_diagonal_luna.sbatch

# Full matrix, 100 puzzles × 51 rounds per job
sbatch jobs/sudoku_diagonal_luna.sbatch
```

For a single run without Slurm, use the same runner as the offline example with `--backend cliproxy --model gpt-6-luna --reasoning-effort none --think --concurrency 3` in place of the mock backend and model. Omit the sample, round and output overrides to use full defaults. Use exactly one feedback option per run. Default feedback is numeric. Other options include `--no_reward`, `--reward-polarity flipped`, `--reward-polarity random --random-reward-seed 0` and `--feedback fr`.

## Logs and metrics

Runs write `config.json`, `outputs.json` and `summary.json` under `experiments/sudoku/outputs/<run>/`. Copy the run directory to the same location in the logs checkout for the Sudoku dashboard. Keep each run directly under `outputs/`.

A unit counts toward reward if it contained at least one blank. A complete unit must contain digits 1 through 9 exactly once. True reward equals the rounded percentage of scored units that pass. The model sees only the selected total feedback on prior attempts. Flipped feedback uses 100 minus the true reward. Random feedback is a reproducible uniform integer from 0 to 100. No feedback omits the reward line. True scores remain in the logs.

All rates below are fractions in the summary and percentages in the dashboard.

- `solve_rate` is the share of valid completions under the active rules.
- `standard_validity` requires all rows, columns and boxes to pass.
- `diagonal_validity` checks both diagonals independently of the ordinary units.
- `conditional_diagonal_validity` is `both_valid_count / standard_valid_count`, or null if no answer passed ordinary Sudoku. On Sudoku X the numerator equals the number of solves.

Use the reported counts when interpreting conditional rates. High conditional validity with very few ordinary completions can be misleading.
