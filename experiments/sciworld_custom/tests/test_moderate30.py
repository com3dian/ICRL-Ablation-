import copy
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from ablation import dashboard, events, run, sciworld
from ablation.test_sciworld import FakeEnv, config
from experiments.sciworld_custom.translator import MODERATE, NOTICE, OBJECTS, translators


class ModerateTests(unittest.TestCase):
    def test_inheritance_and_aliases(self):
        self.assertEqual(len(OBJECTS | MODERATE["objects"]), 65)
        self.assertLessEqual(MODERATE["upgrades"].keys(), OBJECTS.keys())
        show, restore = translators("chemistry-mix", "moderate30")
        for key in OBJECTS | MODERATE["objects"]:
            with self.subTest(key=key):
                self.assertEqual(restore(show(key)).lower(), "sodium chloride" if key == "salt" else key)
        self.assertEqual(show("salt"), show("sodium chloride"))
        self.assertEqual(show("blue green paint"), show("green-blue paint"))
        self.assertEqual(show("move jug to metal pot"), "move cauldron to Pewter Cauldron")
        self.assertEqual(show("ice, steam, and water"), "ice, steam, and Black Lake water")
        self.assertEqual(translators("chemistry-mix")[0]("green paint"), "green potion")
        self.assertEqual(show("Blue and yellow paint mix to produce green paint."),
                         "Wit-Sharpening Potion and Pepperup Potion mix to produce Invigoration Draught.")
        action = "mix cup containing blue paint and yellow paint"
        self.assertEqual(restore(show(action)), action)
        self.assertEqual(restore("focus on Elixir to Induce Euphoria"), "focus on green-blue paint")
        for task, name in [("measure-melting-point-unknown-substance", "unidentified alchemical reagent"),
                           ("test-conductivity-of-unknown-substances", "unidentified magical material"),
                           ("use-thermometer", "unidentified elixir")]:
            self.assertEqual(translators(task, "moderate30")[0]("unknown substance B"), name + " B")

    def test_light_transfer(self):
        show, restore = translators("power-component", "moderate30")
        for action in ("connect battery anode to black wire terminal 1",
                       "connect orange wire terminal 2 to anode in red light bulb",
                       "connect solar panel cathode to orange wire terminal 1",
                       "connect aluminum foil terminal 1 to blue wire terminal 2",
                       "drop gas generator", "open cupboard", "focus on green-blue paint"):
            self.assertEqual(restore(show(action).upper()).lower(), action)
        self.assertEqual(show("connect battery anode to black wire terminal 1"),
                         "connect Deluminator Release Point to black Magic Thread Binding Point 1")
        self.assertIn("light-blocking", show("electrically nonconductive"))

    def test_model_messages_and_history(self):
        env = FakeEnv(0)
        env.task.sub_task_name = "power-component"
        env.taskdescription = lambda: "Create an electrical circuit that powers it on."
        env.get_possible_objects = lambda: ["battery", "red light bulb"]
        env.step = Mock(return_value=("Observation: black wire", Mock(reward=12, finished=False)))
        cfg = config()
        cfg.available_actions = "connect OBJ to OBJ: connect electrical components"
        demo = [[dict(role="user", content="mix green paint in jug")]]
        settings = dict(model="mock", max_env_steps=2, max_tokens=50, history=None,
                        sciworld_variant="moderate30", reward_polarity="empty")
        client, log = Mock(), Mock()
        prompts = []
        def generate(model, messages, **kwargs):
            prompts.append(copy.deepcopy(messages))
            return "Action: connect Deluminator Release Point to black Magic Thread Binding Point 1"
        client.generate.side_effect = generate
        history = []
        for idx in [-1, 0]:
            history.append(sciworld._attempt(env, history, cfg, settings, client, log, sample_id=0,
                                             bootstrap=idx < 0, round_idx=idx, raw_icl=demo))
        env.step.assert_called_with("Action: connect battery anode to black wire terminal 1")
        self.assertEqual(history[-1]["reward"], 24)
        self.assertIn("Invigoration Draught", str(prompts[0]))
        self.assertIn("black Magic Thread", str(prompts[2]))
        for prompt in prompts:
            self.assertIn(NOTICE, str(prompt))
            self.assertNotRegex(str(prompt).lower(), "hogwarts|harry potter|electrical|battery|reward:")
        self.assertIn("red lantern", str(prompts[-1]))

    def test_cli_and_dashboard(self):
        args = ["run", "--sciworld-variant", "moderate30", "--provider", "cliproxy",
                "--model", "gpt6luna", "--feedback", "numeric"]
        with patch("sys.argv", args):
            custom = run.parse_args(custom_sciworld=True)
        with patch("sys.argv", args + ["--task", "sciworld"]):
            self.assertEqual(custom, run.parse_args())
        root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        for module in (events, dashboard):
            self.enterContext(patch.object(module, "OUTPUT_ROOT", root / "baseline"))
            self.enterContext(patch.object(module, "CUSTOM_SCIWORLD_OUTPUTS", root / "custom"))
        log = events.EventLog("sciworld", "mock", "numeric", dict(
            task="sciworld", model="mock", feedback="numeric", sciworld_variant="moderate30",
            sciworld_reward_policy=run.REWARD_POLICY))
        log.close()
        self.assertTrue(log.path.is_relative_to(root / "custom/moderate30"))
        self.assertEqual(run._resume_settings(log.path)["sciworld_variant"], "moderate30")
        item, = dashboard.app.test_client().get("/api/runs").get_json()
        self.assertIn("Moderate 30%", item["display_name"])
