import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ablation import dashboard, events, run
from ablation.sciworld_resume import REWARD_POLICY


class RunnerTests(unittest.TestCase):
    def test_custom_entry_matches_shared_cli(self):
        args = ["run", "--provider", "cliproxy", "--model", "gpt6luna", "--feedback", "numeric"]
        with patch("sys.argv", args):
            custom = run.parse_args(custom_sciworld=True)
        with patch("sys.argv", args + ["--task", "sciworld", "--sciworld-variant", "light10"]):
            self.assertEqual(custom, run.parse_args())

    def test_output_dashboard_and_resume(self):
        root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        for module in (events, dashboard):
            self.enterContext(patch.object(module, "OUTPUT_ROOT", root / "baseline"))
            self.enterContext(patch.object(module, "CUSTOM_SCIWORLD_OUTPUTS", root / "custom"))
        config = dict(task="sciworld", model="mock", feedback="numeric",
                      sciworld_reward_policy=REWARD_POLICY)
        baseline = events.EventLog("sciworld", "mock", "numeric", config)
        baseline.close()
        self.assertTrue(baseline.path.is_relative_to(root / "baseline/sciworld"))
        config.update(sciworld_variant="light10", reward_polarity="random")
        custom = events.EventLog("sciworld", "mock", "numeric", config)
        custom.close()
        self.assertEqual(custom.path.parent, root / "custom/light10/mock/numeric/random")
        legacy = root / "baseline/sciworld/legacy"
        legacy.mkdir()
        (legacy / "config.json").write_bytes((custom.path / "config.json").read_bytes())
        (legacy / "events.jsonl").touch()
        for directory in (legacy, custom.path):
            self.assertEqual(run._resume_settings(directory)["sciworld_variant"], "light10")
            log = events.EventLog.reopen(directory)
            try:
                log.emit("run_resume")
            finally:
                log.close()
        client = dashboard.app.test_client()
        runs = client.get("/api/runs").get_json()
        self.assertEqual(len(runs), 3)
        hidden = [item for item in runs if item["sciworld_variant"] == "light10"]
        self.assertEqual(len(hidden), 2)
        for item in hidden:
            self.assertIn("Light 10%", item["display_name"])
            response = client.get("/api/events", query_string={"run": item["id"]})
            self.assertEqual(len(response.get_json()["events"]), 1)
        traversal = "sciworld_custom/../baseline/sciworld/legacy"
        self.assertEqual(client.get("/api/events", query_string={"run": traversal}).status_code, 404)
