# HogwartsWorld 100%

A text benchmark for in-context reinforcement learning. Each of the 30 ScienceWorld task IDs selects a separate Python environment. The [English rulebook](RULEBOOK.md) describes the mechanics and scoring. [Reference traces](TRACES.md) contain solutions and should stay out of prompts.

**Protocol v2** limits irreversible choices on tasks 02, 07, 09 and 23 and delays selection rewards on tasks 02, 07, 08 and 09. All tasks retain the 15-command budget. New runs record `hogwarts_milestone_delta_v2` and `hogwarts100_v2`. Keep v1 results separate and use the original code to finish any v1 run.

## Inspect a task offline

From the repository root, use Python 3.11+ for the full test suite. The simulator itself uses only the standard library. No Java installation, embeddings, API key or downloads are needed for interactive use.

```bash
python -m experiments.hogwartsworld 1
python -m experiments.hogwartsworld 29 --variation 1
python -m unittest experiments.hogwartsworld.test_world
```

Type a command from the displayed menu. Commands stay visible in the initial prompt even when prerequisites have not been met. The interactive inspector prints true scores for debugging. Use the ablation runner to control model-visible feedback.

```python
from experiments.hogwartsworld import make

world = make("freeze", variation=0, limit=15)
print(world.reset())
for action in ["focus on neville", "cast petrificus totalus"]:
    observation, state = world.step(action)
    print(observation, state.reward, state.score, state.finished, state.success)
```

`make(10)` selects the same scene. `state.reward` is the latest score change. Calling `reset()` clears progress and retains the variation. Create a new world to change the variation. The transition rules live in [tasks.py](tasks.py) and the interpreter in [engine.py](engine.py).

## Run a model

Use the repository's [ablation environment and provider configuration](../../README.md). These commands make model calls. This small run selects the two wand conditions.

```bash
python -m ablation.run --task sciworld --sciworld-variant hogwarts100 \
  --provider cliproxy --model gpt6luna --feedback numeric \
  --sciworld-tasks inclined-plane-friction-named-surfaces inclined-plane-friction-unnamed-surfaces \
  --rounds 1 --bootstrap-attempts 0 --variation-idx 0
```

For all 30 tasks use the following command. The defaults are 40 measured rounds, two bootstrap attempts per task and 15 commands per attempt, up to 18,900 model responses before retries. To limit cost use `--samples 2 --rounds 1 --bootstrap-attempts 0` for the first two tasks.

```bash
python -m ablation.run --task sciworld --sciworld-variant hogwarts100 \
  --provider cliproxy --model gpt6luna --feedback numeric \
  --reward-polarity normal --variation-idx 0
```

Repeat with `empty`, `flipped` or `random`. Use `--feedback fr` with normal polarity for the French rendering condition. Keep model, variation, task order, history, budget and bootstrap count fixed across conditions. A named subset retains the order given on the command line. Train/dev/test splits and ScienceWorld simplifications do not apply.

New CLI runs record `sciworld_prompt_policy=matched_instructions_v1`. Every condition gets the same exploration and exploitation instructions. Only the displayed reward fields vary for identical histories. When resuming an old CLI run without this field, the runner retains its original instructions. Analyze the two prompt policies separately.

Runs go to `experiments/sciworld_custom/outputs/hogwarts100/<model>/<feedback>/[<polarity>/]<run-id>/`. The dashboard lists HogwartsWorld separately. Use the run directory to resume an interrupted run.

```bash
python -m ablation.run --resume /path/to/run-directory
```

## Verification

```bash
python -m unittest experiments.hogwartsworld.test_world experiments.hogwartsworld.test_runner
python -m experiments.hogwartsworld.traces --check
python -m experiments.hogwartsworld.audit
```

The audit replays a fixed command list per task across variation indices 0–119. It uses the variation-0 reference solutions except for four enumeration strategies on tasks 02, 07, 09 and 23. It never uses observations or reward to select the next action. These scripts know the task design in advance. Their scores diagnose shortcuts and cannot estimate model accuracy. Report the proportion of final scores equal to 100 alongside mean reward, especially for tasks 24 and 25, which give 75 points before classification.

The runner tests use the ablation dependencies and mock the provider and plot writer. The test deliberately interrupts and resumes several runs in temporary directories. Regenerate the reviewer traces after an intentional protocol change with `python -m experiments.hogwartsworld.traces`. No solution module is imported by the model runner.
