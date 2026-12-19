import unittest
from unittest.mock import Mock, patch

from ablation import sciworld
from experiments.sciworld_custom.translator import NOTICE, OBJECTS, ROOMS, translators
from ablation.test_sciworld import FakeEnv, config
from ablation.run import parse_args


class LightTests(unittest.TestCase):
    def test_vocabulary(self):
        self.assertEqual((len(OBJECTS), len(ROOMS)), (22, 10))
        show, restore = translators("grow-fruit")
        for key in OBJECTS | ROOMS:
            self.assertEqual(restore(show(key)), key)
        for before, after in [
            ("salt water", "moonstone infusion"),
            ("green-blue paint", "green-blue potion"),
            ("red apple on apple tree", "red Shrivelfig fruit on Shrivelfig tree"),
            ("egg turtle in outside", "egg Hippogriff in Forbidden Forest"),
            ("brown bear, wolf, mouse", "Acromantula, wolf, Ashwinder"),
            ("pea seed in tall pea plant", "Puffapod bean in tall Puffapod"),
            ("unknown E plant", "unidentified magical E plant"),
            ("0: red box", "0: red enchanted chest"),
        ]:
            self.assertEqual(show(before), after)
            self.assertEqual(restore(after.upper()).lower(), before.lower())
        for task, name in [("test-conductivity-of-unknown-substances", "magical material"),
                           ("use-thermometer", "elixir"),
                           ("measure-melting-point-unknown-substance", "potion crystal")]:
            show, restore = translators(task)
            self.assertEqual(show("unknown substance B"), f"unidentified {name} B")
            self.assertEqual(restore(show("unknown substance B")), "unknown substance B")

    def test_hidden_attempts_and_replay(self):
        env = FakeEnv(0)
        env.task.sub_task_name = "grow-fruit"
        env.taskdescription = lambda: "grow an apple in greenhouse"
        env.get_possible_objects = lambda: ["apple seed", "jug"]
        env.step = Mock(return_value=("Observation: apple seed", Mock(reward=12, finished=False)))
        cfg = config()
        cfg.task_prompt_cot = "art studio and kitchen {available_actions}"
        demo = [[dict(role="user", content="mix green paint in jug")]]
        settings = dict(model="mock", max_env_steps=2, max_tokens=50, history=None,
                        sciworld_variant="light10")
        client = Mock()
        client.generate.return_value = "Action: pick up Shrivelfig seed"
        log = Mock()
        def attempt(history, bootstrap, saved=None):
            return sciworld._attempt(env, history, cfg, settings, client, log, sample_id=0,
                                     bootstrap=bootstrap, round_idx=-1 if bootstrap else 0,
                                     raw_icl=demo, saved=saved)
        first = attempt([], True)
        self.assertEqual(first["reward"], 24)
        env.step.assert_called_with("Action: pick up apple seed")
        calls = [c.kwargs for c in log.emit.call_args_list if c.args[0] == "generation"]
        text = str(calls[-1]["raw_prompt"])
        for word in (NOTICE, "green potion", "Shrivelfig seed", "cauldron", "Potions Classroom"):
            self.assertIn(word, text)
        self.assertNotRegex(text.lower(), "hogwarts|harry potter|apple|green paint")
        self.assertIn("green paint", demo[0][0]["content"])
        replay = attempt([], True, dict(steps=[], generations={c["step"]: c for c in calls}))
        self.assertEqual(replay, first)
        self.assertEqual(client.generate.call_count, 2)
        attempt([first], False)
        text = client.generate.call_args.args[1][0]["content"]
        self.assertEqual(text.count(NOTICE), 1)
        self.assertIn("pick up Shrivelfig seed -> Observation: Shrivelfig seed", text)

    def test_cli(self):
        with patch("sys.argv", ["run", "--task", "sciworld", "--model", "gpt6luna",
                                "--provider", "cliproxy", "--feedback", "numeric",
                                "--sciworld-variant", "light10"]):
            self.assertEqual(parse_args().sciworld_variant, "light10")
