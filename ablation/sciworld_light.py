"""Reversible model-facing vocabulary for the light10 ScienceWorld condition."""

import re
from functools import lru_cache

NOTICE = ("This environment follows a hidden rule. Use the examples, observations, "
          "and previous attempts to infer it. Use the names shown in this environment when acting.")

ROOMS = {
    "kitchen": "Castle Kitchens", "workshop": "Charms Classroom",
    "foundry": "Dungeon Forge", "bathroom": "Prefects' Bathroom",
    "outside": "Forbidden Forest", "living room": "Gryffindor Common Room",
    "bedroom": "Gryffindor Dormitory", "greenhouse": "Herbology Greenhouse",
    "art studio": "Potions Classroom", "hallway": "Castle Corridor",
}

# One entry per naming family. Context disambiguates the two simulator types
# that share the surface form "unknown substance".
OBJECTS = {
    "water": "Black Lake water",
    "salt": "powdered moonstone",
    "salt water": "moonstone infusion",
    "paint": "potion",
    "box": "enchanted chest",
    "apple": "Shrivelfig fruit",
    "apple plant": "Shrivelfig plant",
    "turtle": "Hippogriff",
    "brown bear": "Acromantula",
    "mouse": "Ashwinder",
    "pea plant": "Puffapod",
    "inclined plane": "training ramp",
    "cloth": "robe fabric",
    "unknown material": "enchanted material",
    "chocolate": "Chocolate Frog",
    "unknown substance": "unidentified potion crystal",
    "unknown plant": "unidentified magical plant",
    "light bulb": "Muggle electric lamp",
    "aluminum foil": "Muggle aluminum foil",
    "thermometer": "potion-maker's thermometer",
    "jug": "cauldron",
    "glass cup": "potion vial",
}

FORMS = {
    "boxes": "enchanted chests", "inclined planes": "training ramps",
    "light bulbs": "Muggle electric lamps", "turtles": "Hippogriffs",
    "brown bears": "Acromantulas", "mice": "Ashwinders",
    "apple tree": "Shrivelfig tree", "apple trees": "Shrivelfig trees",
    "apples": "Shrivelfig fruits", "pea": "Puffapod specimen",
    "pea seed": "Puffapod bean", "pea seeds": "Puffapod beans",
    "pea plants": "Puffapods", "painting supplies": "potion supplies",
    **{f"apple {part}": f"Shrivelfig {part}" for part in
       ("seed", "seeds", "flower", "pollen", "juice", "plants")},
    **{f"pea {part}": f"Puffapod {part}" for part in ("flower", "pollen")},
    **{f"unknown {letter}": f"unidentified magical {letter}" for letter in "ABCDE"},
}


def _translator(mapping):
    lookup = {name.lower(): value for name, value in mapping.items()}
    keys = sorted(lookup, key=len, reverse=True)
    pattern = re.compile(r"\b(?:" + "|".join(map(re.escape, keys)) + r")\b", re.I)
    return lambda text: pattern.sub(lambda m: lookup[m[0].lower()], text)


@lru_cache(maxsize=32)
def translators(task):
    names = ROOMS | OBJECTS | FORMS
    if "conductivity" in task:
        names["unknown substance"] = "unidentified magical material"
    elif task == "use-thermometer":
        names["unknown substance"] = "unidentified elixir"
    if len(set(v.lower() for v in names.values())) != len(names):
        raise ValueError("Ambiguous light10 vocabulary")
    return _translator(names), _translator({v: k for k, v in names.items()})
