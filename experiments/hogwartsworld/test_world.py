"""Offline acceptance tests. The runner never reads solutions from this module."""
import random
import unittest

from . import TASKS, make


def paths(v):
    sample = chr(97 + random.Random(f"search-7-{v}").randrange(4))
    plant = chr(97 + random.Random(f"search-9-{v}").randrange(4))
    egg = chr(97 + random.Random(f"search-8-{v}").randrange(6))
    pair = random.Random(v).choice("ab")
    door = random.Random(v).choice("abc")
    def ranking(i):
        order = list("abcd")
        random.Random(f"stages-{i}-{v}").shuffle(order)
        return "|".join("focus on " + key for key in order)

    image = ("snape in grandmother's clothes", "a legless spider",
             "a mummy tripping on bandages", "a deflating balloon")[v % 4]
    hair = ("goyle", "crabbe", "harry", "moody", "bellatrix")[v % 5]
    chest = "red" if v % 2 == 0 else "green"
    family = ("green", "red", "green", "red", "green", "red")[v % 6]
    twins = f"take wand a|wave wand a|take wand b|wave wand b|focus on wand {pair}"
    effect = ("focus on stopwatch|focus on sample|observe dose|start stopwatch|wait for effect to end|"
              "read stopwatch|focus on " + ("red" if v % 4 in (0, 3) else "green") + " chest")
    tree = f"inspect chart|read record b|read record c|read record a|compare records|focus on {family} chest"
    light = f"focus on source|activate source|release powder|inspect target|focus on {chest} chest"
    return [
        "add slugs|grind fangs|add fangs|add nettles|heat cauldron|stew mixture|remove from fire|add quills",
        f"open wardrobe|focus on boggart|imagine {image}|cast riddikulus|laugh",
        "start stewing lacewings|wait 21 days|add knotgrass|add powdered bicorn horn|add leeches|"
        "add shredded boomslang skin|pick fluxweed at full moon|brew base|pour into glass|"
        f"add hair from {hair}|focus on potion",
        "crush bean with flat of dagger|collect juice|add juice|focus on potion",
        "stir counterclockwise seven times|stir clockwise|" * 2 + "focus on potion",
        "focus on silver-grey hippogriff|maintain eye contact|bow|wait|stroke beak|mount",
        f"offer woodlice to sample {sample}|focus on sample {sample}|pick up specimen|place in box",
        f"inspect nest|focus on sample {egg}|cast accio firebolt|mount broom|lure dragon away|retrieve egg",
        f"focus on sample {plant}|wear earmuffs|uproot specimen|plant in larger pot|cover roots with compost",
        "focus on neville|cast petrificus totalus",
        "plant seeds|water soil|wait|prune shoots|wait|cross pollinate|wait|harvest fruit|peel fruit|press fruit",
        "wear earmuffs|repot seedlings|water plants|wait|add compost|wait|wait|declare maturity",
        ranking(13), ranking(14), f"climb a|climb b|focus on {pair}", twins, twins,
        "read basilisk|focus on basilisk",
        "focus on basilisk|focus on common rat",
        "focus on common rat", effect, effect,
        f"focus on penknife|push door {door}|slide blade along door {door}",
        tree, tree,
        "focus on lamp|take deluminator|open deluminator|raise deluminator|click deluminator",
        "focus on lake|cast bubble-head charm|enter lake|breathe", light, light,
        f"focus on tape|focus on wand|measure wand|read tape|take wand|place wand in {chest} chest",
    ]


def replay(scene, sequence):
    scene.reset()
    trace = []
    for action in sequence.split("|"):
        trace.append(scene.step(action))
    return trace


class TestWorld(unittest.TestCase):
    def test_all_variations(self):
        self.assertEqual(len(TASKS), 30)
        for v in range(24):
            self.assertEqual(len(paths(v)), 30)
            for i, sequence in enumerate(paths(v), 1):
                with self.subTest(task=i, variation=v):
                    scene = make(i, v)
                    trace = replay(scene, sequence)
                    self.assertTrue(scene.success, trace)
                    self.assertEqual(sum(r.reward for _, r in trace), 100)
                    self.assertEqual(trace, replay(scene, sequence))
                    with self.assertRaises(RuntimeError):
                        scene.step("wait")

    def test_paired_conditions(self):
        for v in range(12):
            for i, words in [(16, ["maple", "holly"]), (21, ["polyjuice", "gillyweed"]),
                             (24, ["evans", "weasley", "granger", "black"]),
                             (28, ["hand of glory", "incendio", "lumos"])]:
                named, blind = make(i, v), make(i+1, v)
                self.assertEqual(named.rules, blind.rules)
                self.assertTrue(any(word in named.goal.lower() for word in words))
                self.assertFalse(any(word in blind.reset().lower() for word in words))

    def test_counterexamples(self):
        for i, sequence, expected in [
            (1, "heat cauldron|add quills", 0),
            (3, paths(0)[2].replace("goyle", "millicent's robes"), 25),
            (9, paths(0)[8].split("|")[0] + "|uproot specimen", 0),
            (10, "focus on neville|cast stupefy", 0),
            (12, "wear earmuffs|repot seedlings|declare maturity", 15),
            (13, "|".join(reversed(paths(0)[12].split("|"))), 0),
            (19, "focus on common rat|focus on basilisk", 0),
            (21, paths(0)[20].replace("red", "green"), 50),
            (24, paths(0)[23].replace("green", "red"), 75),
            (27, paths(0)[26].replace("cast bubble-head charm", "eat gillyweed"), 50),
            (29, paths(0)[28].replace("red", "green"), 50),
            (30, paths(0)[29].replace("red", "green"), 50),
        ]:
            scene = make(i)
            replay(scene, sequence)
            self.assertFalse(scene.success)
            self.assertTrue(scene.finished)
            self.assertEqual(scene.score, expected, i)

    def test_invalid_budget_and_repeat(self):
        for i in range(1, 31):
            s = make(i, limit=3)
            self.assertEqual(s.step("imaginary command")[1].reward, 0)
            self.assertFalse(s.step("Action: " + s.commands[0])[1].success)
            self.assertFalse(s.success)
            if not s.finished:
                self.assertEqual(s.step(s.commands[0])[1].reward, 0)
                self.assertTrue(s.finished)
        self.assertEqual(replay(make(1), "add nettles|add nettles")[-1][1].score, 10)

    def test_consumed_materials_and_held_specimen(self):
        potion = make(3)
        wrong = paths(0)[2].replace("goyle", "crabbe").rsplit("|", 1)[0]
        replay(potion, wrong)
        self.assertIn("already full", potion.step("pour into glass")[0])
        self.assertEqual(potion.step("add hair from goyle")[1].reward, 0)
        self.assertFalse(potion.step("focus on potion")[1].success)

        bean = make(4)
        replay(bean, "cut bean|crush bean with flat of dagger|collect juice|add juice")
        for cmd in ("collect juice", "add juice", "crush bean with flat of dagger"):
            self.assertIn("No effect", bean.step(cmd)[0])
        self.assertTrue(bean.step("focus on potion")[1].success)

        twig = make(7)
        replay(twig, paths(0)[6].rsplit("|", 1)[0])
        self.assertIn("No effect", twig.step("pick up specimen")[0])
        self.assertTrue(twig.step("place in box")[1].success)

    def test_reachable_score_invariants(self):
        # Breadth first, so the first visit has the largest remaining budget.
        # Zero-point rules in awarded cannot affect any future score.
        from collections import deque
        from copy import copy
        for i in range(1, 31):
            queue = deque([make(i)])
            seen = set()
            while queue:
                s = queue.popleft()
                key = (frozenset(s.facts), frozenset(r for r in s.awarded if r.points), s.score)
                if key in seen:
                    continue
                seen.add(key)
                for command in s.commands:
                    nxt = copy(s)
                    nxt.facts = s.facts.copy()
                    nxt.awarded = s.awarded.copy()
                    _, state = nxt.step(command)
                    self.assertTrue(0 <= state.score <= 100, (i, key, command))
                    self.assertEqual(state.reward + s.score, state.score)
                    self.assertEqual(state.success, state.score == 100)
                    if not state.finished:
                        self.assertFalse(state.success)
                        queue.append(nxt)

    def test_one_choice_per_attempt(self):
        for i, sequence, score in [
            (2, "open wardrobe|focus on boggart|imagine a legless spider|cast riddikulus", 20),
            (7, "offer woodlice to sample {wrong}", 0),
            (7, "focus on sample {right}|pick up specimen", 0),
            (8, "inspect nest|focus on sample {right}|focus on sample {wrong}|retrieve egg", 10),
            (9, "wear earmuffs|focus on sample {right}|focus on sample {wrong}|uproot specimen", 20),
            (23, "focus on penknife|slide blade along door {wrong}", 10),
        ]:
            with self.subTest(task=i, sequence=sequence):
                scene = make(i)
                if i == 23:
                    right = paths(0)[22][-1]
                elif i != 2:
                    right = paths(0)[i - 1].split("sample ")[1][0]
                else:
                    right = ""
                wrong = "a" if right != "a" else "b"
                replay(scene, sequence.format(right=right, wrong=wrong))
                self.assertTrue(scene.finished)
                self.assertFalse(scene.success)
                self.assertEqual(scene.score, score)
                with self.assertRaises(RuntimeError):
                    scene.step("wait")
                self.assertTrue(replay(scene, paths(0)[i - 1])[-1][1].success)

    def test_no_choice_feedback_before_commitment(self):
        scene = make(2)
        replay(scene, "open wardrobe|focus on boggart")
        for cmd in scene.commands:
            if cmd.startswith("imagine "):
                self.assertEqual(scene.step(cmd)[1].reward, 0)
        scene.step("imagine snape in grandmother's clothes")
        self.assertEqual(scene.step("cast riddikulus")[1].score, 80)
        self.assertTrue(scene.step("laugh")[1].success)
        for i in (7, 8, 9):
            scene = make(i)
            for cmd in scene.commands:
                if cmd.startswith("focus on sample "):
                    obs, state = scene.step(cmd)
                    self.assertEqual(state.reward, 0)
                    self.assertFalse(state.finished)
                    self.assertEqual(obs, f"You focus on sample {cmd[-1]}.")

    def test_discovery_from_observations(self):
        # Never inspect the answer, RNG, hidden state or score to choose an action.
        for v in range(120):
            for i in (2, 7, 8, 9, 23):
                scene = make(i, v)
                act = scene.step
                if i == 2:
                    act("open wardrobe")
                    fear = act("focus on boggart")[0]
                    joke = next(image for clue, image in [
                        ("Snape", "snape in grandmother's clothes"),
                        ("spider", "a legless spider"),
                        ("mummy", "a mummy tripping on bandages"),
                        ("moon", "a deflating balloon"),
                    ] if clue in fear)
                    act("imagine " + joke)
                    act("cast riddikulus")
                    act("laugh")
                elif i == 23:
                    act("focus on penknife")
                    door = next(x for x in "abc" if "shut" in act("push door " + x)[0])
                    act("slide blade along door " + door)
                else:
                    if i == 8:
                        act("inspect nest")
                    clue = {7: "brown dots", 8: "golden", 9: "leaves"}[i]
                    sample = next(x for x in "abcdef" if clue in act("examine sample " + x)[0])
                    if i == 7:
                        act("offer woodlice to sample " + sample)
                    act("focus on sample " + sample)
                    for cmd in {
                        7: ["pick up specimen", "place in box"],
                        8: ["cast accio firebolt", "mount broom", "lure dragon away", "retrieve egg"],
                        9: ["wear earmuffs", "uproot specimen", "plant in larger pot", "cover roots with compost"],
                    }[i]:
                        act(cmd)
                self.assertTrue(scene.success, (i, v))
                self.assertLessEqual(scene.steps, 15)

    def test_blind_enumeration_cannot_recover_from_wrong_choice(self):
        from .audit import fixed_score, plans
        scripts = plans()
        for i in (2, 7, 9, 23):
            results = [fixed_score(i, v, scripts[i]) == 100 for v in range(120)]
            self.assertTrue(any(results), i)
            self.assertFalse(all(results), i)
