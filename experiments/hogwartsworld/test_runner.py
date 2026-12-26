"""Integration with the ablation CLI. Only the API and plot writer are mocked."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ablation import events, run
from ablation.sciworld_resume import resume_state
from .test_world import paths


class TestRunner(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.client = self.enterContext(patch.object(run, "SurfClient")).return_value
        self.enterContext(patch.object(events, "CUSTOM_SCIWORLD_OUTPUTS", self.root))
        self.enterContext(patch.object(run, "plot_run"))
        self.args = ["run", "--task", "sciworld", "--sciworld-variant", "hogwarts100",
                     "--provider", "cliproxy", "--model", "gpt6luna", "--feedback", "numeric",
                     "--rounds", "1", "--bootstrap-attempts", "0"]

    def invoke(self, args, responses):
        self.client.generate.side_effect = responses
        with patch.object(sys, "argv", args):
            run.main()

    def test_matrix(self):
        commands = [cmd for path in paths(0) for cmd in path.split("|")]
        self.invoke(self.args, commands)
        folder = next((self.root / "hogwarts100").rglob("summary.json")).parent
        config = json.loads((folder / "config.json").read_text())
        self.assertEqual(config["samples"], 30)
        attempts, rounds, manifest = resume_state(folder / "events.jsonl", config)
        self.assertEqual(len(manifest), 30)
        self.assertEqual(rounds, {0})
        self.assertEqual([a["end"]["reward"] for a in attempts.values()], [100]*30)

    def test_replay_and_visibility(self):
        actions = paths(0)[0].split("|")
        for polarity in ("normal", "empty", "flipped", "random"):
            self.client.generate.reset_mock()
            args = self.args + ["--reward-polarity", polarity, "--samples", "1",
                                "--rounds", "2", "--bootstrap-attempts", "1"]
            with self.assertRaisesRegex(RuntimeError, "offline interruption"):
                self.invoke(args, actions[:2] + [RuntimeError("offline interruption")])
            folder = next(f.parent for f in self.root.rglob("config.json")
                          if not (f.parent / "summary.json").exists())
            self.invoke(["run", "--resume", str(folder)], actions[2:] + actions * 2)
            records = [json.loads(line) for line in (folder / "events.jsonl").read_text().splitlines()]
            self.assertEqual([r["reward"] for r in records if r["event"] == "attempt_end"], [100]*3)
            steps = [r for r in records if r["event"] == "eval_step"]
            self.assertEqual(len(steps), 3 * len(actions))
            if polarity == "empty":
                self.assertTrue(all(r["shown_reward"] is None for r in steps))
                self.assertNotIn("reward", str([r["raw_prompt"] for r in steps]).lower())
            elif polarity == "flipped":
                self.assertTrue(all(r["shown_reward"] == -r["reward"] for r in steps))
            elif polarity == "normal":
                self.assertTrue(all(r["shown_reward"] == r["reward"] for r in steps))
            else:
                self.assertTrue(any(r["shown_reward"] != r["reward"] for r in steps))

    def test_matched_prompts_across_all_tasks(self):
        import re
        from ablation.feedback import feedback_language
        from ablation.sciworld import _attempt
        from . import make
        from .runner import Config, raw_icl

        class Capture:
            def __init__(self):
                self.prompts = []

            def emit(self, event, **fields):
                if event == "generation":
                    # Remove only the scalar fields inserted by the runner.
                    self.prompts.append([
                        (msg["role"], re.sub(r" \((?:Reward: |reward=)[^)]*\)|\nTotal reward: [^\n]*",
                                              "", msg["content"]))
                        for msg in fields["raw_prompt"]
                    ])

        conditions = [("empty", "numeric"), ("normal", "numeric"), ("normal", "fr"),
                      ("random", "numeric"), ("flipped", "numeric")]
        for number, path in enumerate(paths(0), 1):
            baseline = None
            for polarity, language in conditions:
                log = Capture()
                history = []
                config = dict(model="mock", max_env_steps=15, max_tokens=50, history=None,
                              reward_polarity=polarity, sciworld_variant="hogwarts100")
                self.client.generate.side_effect = path.split("|") * 3
                with feedback_language(language, empty=polarity == "empty"):
                    for idx in (-1, 0, 1):
                        history.append(_attempt(make(number), history, Config(), config,
                                                self.client, log, sample_id=number - 1, round_idx=idx,
                                                bootstrap=idx < 0, raw_icl=raw_icl))
                self.client.generate.reset_mock()
                if baseline is None:
                    baseline = log.prompts
                else:
                    self.assertEqual(log.prompts, baseline, (number, polarity, language))

    def test_v1_cannot_resume_as_v2(self):
        settings = {"task": "sciworld", "sciworld_variant": "hogwarts100",
                    "sciworld_reward_policy": "hogwarts_milestone_delta_v1"}
        (self.root / "config.json").write_text(json.dumps(settings))
        with self.assertRaisesRegex(ValueError, "HogwartsWorld protocol changed"):
            run._resume_settings(self.root)
