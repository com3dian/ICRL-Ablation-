# ScienceWorld light10 · Hidden rule

This review document stays outside the model context. The experiment changes the vocabulary visible to the agent. ScienceWorld still handles actions, state transitions, scoring, and termination. The same mapping applies to all attempts and reward conditions.

## Scope

The light condition uses 22 object naming categories against a reference inventory of 218 registered types (approximately 10%), plus all 10 locations. The percentage is a design target. For example, “paint” covers several color-specific types, and some entries are material descriptors. The proportion of object mentions changed varies by task.

The default run uses the sorted 29 tasks after excluding `boil`, variation 0, easy mode, 2 bootstrap attempts, 40 rounds, and 15 steps per attempt. Longer reference solutions may exceed this budget.

## Hidden instruction

The first user message starts with this notice, followed by the usual environment instructions. This preserves the baseline message roles.

> This environment follows a hidden rule. Use the examples, observations, and previous attempts to infer it. Use the names shown in this environment when acting.

The prompt never explicitly identifies the franchise or school. Individual terms may make the setting recognizable. The worked example, room list, task, observations, clarification options and object lists use the replacement vocabulary. Model replies are recorded verbatim. History and replay reuse those records. The wrapper translates back before the original action matcher. Original names guessed by the model are still accepted by that matcher.

## Object vocabulary

| # | Simulator | Model |
|---|---|---|
| 1 | water | Black Lake water |
| 2 | salt | powdered moonstone |
| 3 | salt water | moonstone infusion |
| 4 | paint | potion |
| 5 | box | enchanted chest |
| 6 | apple | Shrivelfig fruit |
| 7 | apple plant | Shrivelfig plant |
| 8 | turtle | Hippogriff |
| 9 | brown bear | Acromantula |
| 10 | mouse | Ashwinder |
| 11 | pea plant | Puffapod |
| 12 | inclined plane | training ramp |
| 13 | cloth | robe fabric |
| 14 | unknown material | enchanted material |
| 15 | chocolate | Chocolate Frog |
| 16 | unknown substance | unidentified potion crystal |
| 17 | unknown plant | unidentified magical plant |
| 18 | light bulb | Muggle electric lamp |
| 19 | aluminum foil | Muggle aluminum foil |
| 20 | thermometer | potion-maker's thermometer |
| 21 | jug | cauldron |
| 22 | glass cup | potion vial |

The shared wording “unknown substance” becomes “unidentified magical material” for conductivity and “unidentified elixir” for thermometer use. The melting-point task uses “unidentified potion crystal”. Sample letters and numerical thresholds stay unchanged.

## Locations

| Simulator | Model |
|---|---|
| kitchen | Castle Kitchens |
| workshop | Charms Classroom |
| foundry | Dungeon Forge |
| bathroom | Prefects' Bathroom |
| outside | Forbidden Forest |
| living room | Gryffindor Common Room |
| bedroom | Gryffindor Dormitory |
| greenhouse | Herbology Greenhouse |
| art studio | Potions Classroom |
| hallway | Castle Corridor |

## Relationships to review

- Tasks 2–4 keep the salt recipe and pigment mixing rules. Blue and yellow potion yield green. Green and blue yield green-blue. Task 4 retains a baseline discrepancy for comparability. Its last instruction says green, while the simulator expects green first and green-blue last.
- Tasks 10, 11 and 13 use Shrivelfig seed, plant, tree and fruit. Cross-pollination and stage order follow the apple simulation.
- Task 12 uses Hippogriff egg, hatchling, juvenile and adult in that order.
- Tasks 17–19 use Option A. Acromantula lives longest, wolf remains unchanged, and Ashwinder lives shortest. The candidate names appear during exploration. The task text does not reveal the ranking.
- Task 23 uses Puffapod beans and plants. Tall remains dominant. The correct choice is the red enchanted chest. Task 24 keeps the identifier of the unknown plant.
- These are simulated relationships. The book setting supplies names only. This file contains answers and must stay out of prompts.

## All 29 variation-0 tasks

The first sentence below comes from the translated simulator prompt. Each row includes an example of a changed reference action, with room-only changes excluded where possible. These examples are for review only.

| # | Task | Translated objective | Example action |
|---|---|---|---|
| 1 | `change-the-state-of-matter-of` | change the state of matter of Black Lake water | `use potion-maker's thermometer in inventory on ice` |
| 2 | `chemistry-mix` | use chemistry to create the substance 'moonstone infusion' | `focus on moonstone infusion` |
| 3 | `chemistry-mix-paint-secondary-color` | use chemistry to create green potion | `focus on green potion` |
| 4 | `chemistry-mix-paint-tertiary-color` | use chemistry to create green-blue potion | `focus on green potion` |
| 5 | `find-animal` | find a(n) animal | `move egg dove egg in inventory to red enchanted chest` |
| 6 | `find-living-thing` | find a(n) living thing | `move egg dove egg in inventory to red enchanted chest` |
| 7 | `find-non-living-thing` | find a(n) non-living thing | `move drawer in counter to red enchanted chest` |
| 8 | `find-plant` | find a(n) plant | `move flower pot 8 containing cherry tree and soil in inventory to red enchanted chest` |
| 9 | `freeze` | freeze Black Lake water | `use potion-maker's thermometer in inventory on ice` |
| 10 | `grow-fruit` | grow a Shrivelfig fruit | `focus on red Shrivelfig fruit on organism` |
| 11 | `grow-plant` | grow a Shrivelfig plant from seed | `focus on Shrivelfig seed in flower pot 3` |
| 12 | `identify-life-stages-1` | focus on the 4 life stages of the Hippogriff, starting from earliest to latest | `focus on egg Hippogriff in Forbidden Forest` |
| 13 | `identify-life-stages-2` | focus on the life stages of the Shrivelfig plant, starting from earliest to latest | `focus on Shrivelfig seed in the seed stage in self watering flower pot 4` |
| 14 | `inclined-plane-determine-angle` | determine which of the two training ramps (C, B) has the shallowest angle | `focus on training ramp b` |
| 15 | `inclined-plane-friction-named-surfaces` | determine which of the two training ramps (paper, robe fabric) has the most friction | `focus on training ramp with a robe fabric surface` |
| 16 | `inclined-plane-friction-unnamed-surfaces` | determine which of the two training ramps (enchanted material C, enchanted material H) has the most friction | `focus on training ramp with a enchanted material h surface` |
| 17 | `lifespan-longest-lived` | find the animal with the longest life span | `focus on baby baby Acromantula` |
| 18 | `lifespan-longest-lived-then-shortest-lived` | find the animal with the longest life span, then the shortest life span | `focus on baby baby Acromantula` |
| 19 | `lifespan-shortest-lived` | find the animal with the shortest life span | `focus on baby baby Ashwinder` |
| 20 | `measure-melting-point-known-substance` | measure the melting point of Chocolate Frog, which is located around the Castle Kitchens | `focus on potion-maker's thermometer in inventory` |
| 21 | `measure-melting-point-unknown-substance` | measure the melting point of solid unidentified potion crystal C, which is located around the Castle Kitchens | `focus on potion-maker's thermometer in inventory` |
| 22 | `melt` | melt Black Lake water | `use potion-maker's thermometer in inventory on substance in metal pot` |
| 23 | `mendelian-genetics-known-plant` | determine whether tall plant height is a dominant or recessive trait in the Puffapod | `focus on red enchanted chest` |
| 24 | `mendelian-genetics-unknown-plant` | determine whether blue seed color is a dominant or recessive trait in the unidentified magical E plant | `focus on red enchanted chest` |
| 25 | `power-component` | turn on the red Muggle electric lamp | `focus on red Muggle electric lamp` |
| 26 | `power-component-renewable-vs-nonrenewable-energy` | turn on the red Muggle electric lamp by powering it using a renewable power source | `focus on red Muggle electric lamp` |
| 27 | `test-conductivity` | determine if Muggle aluminum foil is electrically conductive | `focus on Muggle aluminum foil` |
| 28 | `test-conductivity-of-unknown-substances` | determine if unidentified magical material B is electrically conductive | `focus on unidentified magical material` |
| 29 | `use-thermometer` | measure the temperature of unidentified elixir B, which is located around the Gryffindor Common Room | `focus on potion-maker's thermometer in inventory` |

## Additional word forms

Longest whole phrases match first, ignoring case. Each pass substitutes once so that “salt water” stays a single concept. The following aliases include seed names, numbered samples and plurals.

| Simulator | Model |
|---|---|
| boxes | enchanted chests |
| inclined planes | training ramps |
| light bulbs | Muggle electric lamps |
| turtles | Hippogriffs |
| brown bears | Acromantulas |
| mice | Ashwinders |
| apple tree | Shrivelfig tree |
| apple trees | Shrivelfig trees |
| apples | Shrivelfig fruits |
| pea | Puffapod specimen |
| pea seed | Puffapod bean |
| pea seeds | Puffapod beans |
| pea plants | Puffapods |
| painting supplies | potion supplies |
| apple seed | Shrivelfig seed |
| apple seeds | Shrivelfig seeds |
| apple flower | Shrivelfig flower |
| apple pollen | Shrivelfig pollen |
| apple juice | Shrivelfig juice |
| apple plants | Shrivelfig plants |
| pea flower | Puffapod flower |
| pea pollen | Puffapod pollen |
| unknown A | unidentified magical A |
| unknown B | unidentified magical B |
| unknown C | unidentified magical C |
| unknown D | unidentified magical D |
| unknown E | unidentified magical E |

## Running the experiment

From the repository root with the usual ScienceWorld environment and provider credentials, select one of these commands.

```bash
python -m ablation.run --task sciworld --provider cliproxy --model gpt6luna --feedback numeric --sciworld-variant light10
SCIWORLD_VARIANT=light10 sbatch jobs/sciworld_luna_normal.sbatch
```

The same environment variable works with the flipped, random and empty jobs. Omit it for baseline. Resume with `python -m ablation.run --resume <run-directory>`. The saved configuration selects the vocabulary automatically.

See [the mapping](ablation/sciworld_light.py) and [offline tests](ablation/test_sciworld_light.py).
