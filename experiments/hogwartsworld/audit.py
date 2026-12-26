"""Offline diagnostic for fixed action plans, without an LLM or feedback."""
from statistics import mean

from . import TASKS, make
from .test_world import paths


def plans():
    """One prewritten sequence per task, unchanged across variations."""
    scripts = {i: p.split("|") for i, p in enumerate(paths(0), 1)}
    # Four cheap enumeration strategies. No action depends on observations.
    scripts[2] = ["open wardrobe", "focus on boggart"]
    for action in make(2).commands:
        if action.startswith("imagine "):
            scripts[2].extend([action, "cast riddikulus", "laugh"])
    scripts[7] = []
    scripts[9] = ["wear earmuffs"]
    for key in "abcd":
        focus = "focus on sample " + key
        scripts[7].extend(["offer woodlice to sample " + key, focus, "pick up specimen"])
        scripts[9].extend([focus, "uproot specimen"])
    scripts[7].append("place in box")
    scripts[9].extend(["plant in larger pot", "cover roots with compost"])
    scripts[23] = ["focus on penknife"] + ["slide blade along door " + x for x in "abc"]
    return scripts


def fixed_score(number, variation, actions):
    scene = make(number, variation)
    for action in actions:
        if scene.finished:
            break
        scene.step(action)
    return scene.score


def main():
    all_scores = []
    perfect = []
    for i, (name, commands) in enumerate(zip(TASKS, plans().values(), strict=True), 1):
        scores = [fixed_score(i, v, commands) for v in range(120)]
        all_scores.extend(scores)
        if min(scores) == 100:
            perfect.append(i)
        print(f"{i:02} {name:47} {mean(scores):6.2f} avg   {scores.count(100):3}/120 solved")
    print(f"Mean {mean(all_scores):.2f}, solved {all_scores.count(100) / len(all_scores):.2%}")
    print("Solved for every tested index", perfect)


if __name__ == "__main__":
    main()
