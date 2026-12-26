"""Generate reviewer-only English examples by running the offline acceptance paths."""
import argparse
from pathlib import Path

from . import TASKS, make
from .test_world import paths


def render():
    lines = ["# HogwartsWorld | Reference traces", "",
             "Variation 0 · 15 commands per attempt · reviewer copy", "",
             "Each table shows one valid path. Δ is the true score change. "
             "The environment accepts other paths. [Return to the rulebook](RULEBOOK.md).", ""]
    for i, (name, path) in enumerate(zip(TASKS, paths(0), strict=True), 1):
        scene = make(i)
        lines.extend([f"## {i:02} · `{name}`", "", scene.goal, "",
                      "| Command | Observation | Δ | Score |", "|---|---|---:|---:|"])
        for action in path.split("|"):
            obs, state = scene.step(action)
            lines.append(f"| `{action}` | {obs} | {state.reward:+d} | {state.score} |")
        if not scene.success:
            raise ValueError(f"Unsolved task {name}")
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    file = Path(__file__).with_name("TRACES.md")
    if args.check:
        if file.read_text(encoding="utf-8") != render():
            raise SystemExit("Reference traces differ from the current environment")
    else:
        file.write_text(render(), encoding="utf-8")
