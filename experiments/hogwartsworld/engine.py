"""Small deterministic transition system. No model or JVM dependencies."""
from __future__ import annotations

import random
import re
from dataclasses import dataclass
from types import SimpleNamespace


@dataclass(frozen=True)
class Step:
    reward: int
    finished: bool
    score: int
    success: bool


@dataclass(frozen=True)
class Rule:
    guard: str
    effects: str
    observation: str
    points: int
    end: str

    def applies(self, facts):
        return all((key[1:] not in facts if key.startswith("!") else key in facts)
                   for key in self.guard.split())


class Scene:
    def __init__(self, number, name, variation, limit):
        self.number = number
        self.task = SimpleNamespace(sub_task_name=name, variation_idx=variation)
        self.rng = random.Random(variation)
        self.v = variation
        self.limit = limit
        self.rules = {}
        self.facts = set()
        self.awarded = set()
        self.steps = self.score = 0
        self.finished = self.success = False

    def add(self, action, guard, effects, observation, points=0, end=""):
        """First applicable rule wins. !x means absent in guards and removal in effects."""
        self.rules.setdefault(action, []).append(Rule(guard, effects, observation, points, end))

    def win(self, action, guard, observation):
        self.add(action, guard, "", observation, end="win")

    def decide(self, guard, options, correct):
        if correct not in options:
            raise ValueError(correct)
        for option in options:
            self.add(option, guard, "", "Selection recorded.",
                     end="win" if option == correct else "stop")

    def chain(self, start, rows):
        """Consecutive one-time milestones, allowing unrelated actions in between."""
        for action, flag, observation, points in rows:
            self.add(action, f"{start} !{flag}", flag, observation, points)
            start = flag

    @property
    def commands(self):
        return sorted(self.rules)

    def taskdescription(self):
        return f"{self.goal}\nCommands (some require preparation)\n" + " | ".join(self.commands)

    @property
    def env(self):
        return self

    @staticmethod
    def parse_action(output):
        line = re.sub(r"^\s*(?:action\s*:\s*|>\s*)", "", output, flags=re.I)
        return " ".join(line.lower().strip().rstrip(".").split())

    def step(self, output):
        if self.finished:
            raise RuntimeError("Attempt ended. Reset before acting.")
        action = self.parse_action(output)
        self.steps += 1
        before = self.score
        obs = "That command is not listed." if action not in self.rules else "No effect in the current state."
        for rule in self.rules.get(action, ()):
            if not rule.applies(self.facts):
                continue
            for key in rule.effects.split():
                if key.startswith("!"):
                    self.facts.discard(key[1:])
                else:
                    self.facts.add(key)
            if rule not in self.awarded:
                self.score += rule.points
                self.awarded.add(rule)
            obs = rule.observation
            if rule.end:
                self.finished = True
                self.success = rule.end == "win"
                if self.success:
                    self.score = 100
                elif rule.end == "zero":
                    self.score = 0
            break
        self.finished |= self.steps >= self.limit
        return obs, Step(self.score - before, self.finished, self.score, self.success)

    def reset(self):
        self.steps = self.score = 0
        self.finished = self.success = False
        self.facts.clear()
        self.awarded.clear()
        return self.taskdescription()
