# ScienceWorld hidden-rule experiments

The `light10` condition renames 22 object categories and all 10 locations. The model sees the new names in demonstrations, tasks and observations. Its actions are translated back before ScienceWorld executes them. The simulator still determines state transitions, rewards and termination. The [rulebook](rulebooks/rulebook_10%25.md) explains the 10% target and task-specific exceptions.

## Run light10

Use the [repository setup](../../README.md) for ScienceWorld and your provider. Run these commands from the repository root. This small example makes model API calls.

```bash
python -m experiments.sciworld_custom.sciworld_hidden_icrl \
  --provider cliproxy --model gpt6luna --feedback numeric \
  --samples 1 --rounds 1 --bootstrap-attempts 0 --max-env-steps 3
```

Omit the last line and the preceding backslash for the full defaults. The shared runner also accepts `python -m ablation.run --task sciworld --sciworld-variant light10` with the same provider, model and feedback arguments. Omit the variant on the shared runner for the original environment.

The existing Slurm jobs select the same experiment through an environment variable.

```bash
SCIWORLD_VARIANT=light10 sbatch jobs/sciworld_luna_normal.sbatch
```

Replace `normal` with `flipped`, `random` or `empty` to change reward feedback.

## Results and resume

New runs use `experiments/sciworld_custom/outputs/light10/<model>/<feedback>/[<polarity>/]<run-id>/`. Normal feedback omits the polarity directory. The shared dashboard reads this directory and the original `ablation/outputs/` tree. Existing runs resume in place.

```bash
python -m experiments.sciworld_custom.sciworld_hidden_icrl --resume <run-directory>
```

Keep the original vocabulary and notice when resuming. The saved configuration identifies the variant by name.

## Files and offline checks

- [light10.json](configs/light10.json) contains the vocabulary, word forms and task overrides.
- [prompt_variants.json](configs/prompt_variants.json) contains the hidden-rule notice.
- [translator.py](translator.py) builds both translation directions.
- [The shared runner](../../ablation/sciworld.py) handles attempts, feedback and replay.

```bash
python -m unittest discover -s experiments/sciworld_custom/tests
```
