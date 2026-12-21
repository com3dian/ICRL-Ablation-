"""Count terms across ScienceWorld reference trajectories. No model or embeddings."""

import csv
import json
import re
import sys
from collections import defaultdict

from .translator import MODERATE, OBJECTS


def reference_rows():
    from scienceworld import ScienceWorldEnv

    env = ScienceWorldEnv()
    try:
        sim = env.server
        for task in sorted(sim.getTaskNames())[1:]:
            sim.load(task, 0, "easy", True)
            actions = list(sim.getGoldActionSequence())
            sim.reset()
            referents = json.loads(sim.getAllObjectIdsTypesReferentsLUTJSON())
            labels = {s.lower() for obj in referents.values() for s in obj["referents"]}
            yield task, 0, "", sim.freeActionTaskDesc(), "", labels
            for i, action in enumerate(actions, 1):
                obs = sim.step(action)
                yield task, i, action, obs, ", ".join(sim.getPossibleObjects()), ()
                if sim.getCompleted():
                    break
            if sim.getScore() < 0.999:
                raise RuntimeError(f"Reference failed for {task}")
    finally:
        env._gateway.shutdown()


def report(rows, out):
    terms = set(OBJECTS) | set(MODERATE["objects"]) | set(MODERATE["aliases"])
    text = defaultdict(list)
    for task, step, action, observation, visible, labels in rows:
        terms.update(t for t in labels if t and "error:" not in t)
        text[task].append((step, action, observation, visible))

    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["term", "task_text", "actions", "observations", "object_lists",
                     "first_15_tasks", "all_tasks", "action_steps", "all_task_ids"])
    results = []
    for term in sorted(terms):
        pattern = re.compile(r"\b" + re.escape(term) + r"\b", re.I)
        hits = [set() for _ in range(6)]
        steps = 0
        for task_id, records in enumerate(text.values(), 1):
            for i, action, obs, objects in records:
                if pattern.search(action):
                    steps += 1
                    hits[1].add(task_id)
                if pattern.search(obs):
                    hits[2 if i else 0].add(task_id)
                if pattern.search(objects):
                    hits[3].add(task_id)
                if any(task_id in group for group in hits[:4]):
                    hits[5].add(task_id)
                    if i <= 15:
                        hits[4].add(task_id)
        if hits[5] or term in MODERATE["objects"] or term in OBJECTS:
            results.append([term, *map(len, hits), steps, " ".join(map(str, sorted(hits[5])))])
    writer.writerows(sorted(results, key=lambda row: (-row[5], -row[2], row[0])))


if __name__ == "__main__":
    report(reference_rows(), sys.stdout)
