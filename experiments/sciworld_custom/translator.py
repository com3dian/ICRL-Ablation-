"""Reversible model-facing vocabulary for ScienceWorld experiments."""

import json
import re
from functools import lru_cache
from pathlib import Path

CONFIGS = Path(__file__).resolve().parent / "configs"
VOCABULARY = json.loads((CONFIGS / "light10.json").read_text(encoding="utf-8"))
MODERATE = json.loads((CONFIGS / "moderate30.json").read_text(encoding="utf-8"))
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


@lru_cache(maxsize=64)
def translators(task, variant="light10"):
    names = ROOMS | OBJECTS | FORMS
    if variant == "moderate30":
        for section in ("rooms", "upgrades", "objects", "forms"):
            names.update(MODERATE[section])
    elif variant != "light10":
        raise ValueError(f"Unknown ScienceWorld vocabulary: {variant}")
    if "conductivity" in task:
        names["unknown substance"] = VOCABULARY["unknown_substance"]["conductivity"]
    elif task == "use-thermometer":
        names["unknown substance"] = VOCABULARY["unknown_substance"]["use-thermometer"]
    if len(set(v.lower() for v in names.values())) != len(names):
        raise ValueError(f"Ambiguous {variant} vocabulary")
    reverse = {v: k for k, v in names.items()}
    if variant == "moderate30":
        # Multiple simulator spellings share one visible name. Use the spelling
        # understood by the action matcher, regardless of observation wording.
        for alias, canonical in MODERATE["aliases"].items():
            names[alias] = names[canonical]
        reverse[names["salt"]] = "sodium chloride"
        # Shared nouns in narrative observations (e.g. "blue and yellow paint")
        # must not collapse two distinct object references in a model action.
        names.update(MODERATE["phrases"])
    return _translator(names), _translator(reverse)
