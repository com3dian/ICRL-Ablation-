"""Reversible model-facing vocabulary for the light10 ScienceWorld condition."""

import json
import re
from functools import lru_cache
from pathlib import Path

CONFIGS = Path(__file__).resolve().parent / "configs"
VOCABULARY = json.loads((CONFIGS / "light10.json").read_text(encoding="utf-8"))
PROMPTS = json.loads((CONFIGS / "prompt_variants.json").read_text(encoding="utf-8"))
NOTICE = PROMPTS["hidden_rule_notice"]
ROOMS = VOCABULARY["rooms"]
OBJECTS = VOCABULARY["objects"]
FORMS = VOCABULARY["forms"]


def _translator(mapping):
    lookup = {name.lower(): value for name, value in mapping.items()}
    keys = sorted(lookup, key=len, reverse=True)
    pattern = re.compile(r"\b(?:" + "|".join(map(re.escape, keys)) + r")\b", re.I)
    return lambda text: pattern.sub(lambda m: lookup[m[0].lower()], text)


@lru_cache(maxsize=32)
def translators(task):
    names = ROOMS | OBJECTS | FORMS
    if "conductivity" in task:
        names["unknown substance"] = VOCABULARY["unknown_substance"]["conductivity"]
    elif task == "use-thermometer":
        names["unknown substance"] = VOCABULARY["unknown_substance"]["use-thermometer"]
    if len(set(v.lower() for v in names.values())) != len(names):
        raise ValueError("Ambiguous light10 vocabulary")
    return _translator(names), _translator({v: k for k, v in names.items()})
