# ScienceWorld · Moderate 30%

This document is for reviewers. Keep it out of the model context.

## Design

The 22 light10 categories carry over with four label upgrades. Tasks 1–29 add 29 categories agreed during review. The frequency audit supplies the final 14. The resulting 65 naming categories divided by 218 registered simulator types give a nominal 29.8%. Categories include descriptors, ports and color-specific products, so this ratio does not measure the fraction of object instances or tokens renamed. Rooms, synonyms, prompt phrases and plurals do not count toward 65.

The hidden notice appears in the first user message, following the original runner's message roles.

> This environment follows a hidden rule. Use the examples, observations, and previous attempts to infer it. Use the names shown in this environment when acting.

The run uses the ordinary 29-task selection, variation 0, easy mode, 15 actions per attempt, two bootstrap attempts and 40 rounds by default. Names are shared across tasks with the context exceptions below. The profile does not explicitly identify the franchise or school. Individual names still provide clues.

## Frequency audit and final 14

[Raw term frequencies](frequency_30.csv) come from one local ScienceWorld 1.1.3 reference run. The task IDs are the row numbers in the task table. Each column counts distinct tasks containing the literal term, ignoring case and matching whole phrases. Terms can overlap. “First 15” includes the task text and the first 15 reference actions, observations and object lists. Action steps counts every matching action through completion, including repeated actions. The audit excludes the shared demonstration and action instructions. It measures simulator exposure on the reference route, not actual model behavior.

We kept the four earlier candidates including the recipe, which supplies the mixing instructions in Task 2. Other choices prioritize equipment used in actions, then recurring containers, tools and distractors. Ice, steam, life stages and action verbs stay unchanged. No extra points are awarded for using a new name.

| # | Original | Replacement | First 15 | Action tasks | Observation tasks | Object list tasks |
|---|---|---|---:|---:|---:|---:|
| 52 | glass jar | Crystal Phial | 14 | 1 | 10 | 14 |
| 53 | recipe | Apothecary Scroll | 1 | 1 | 1 | 0 |
| 54 | ceramic cup | Stoneware Goblet | 10 | 2 | 4 | 10 |
| 55 | oven | Enchanted Kiln | 14 | 1 | 10 | 14 |
| 56 | drawer | sliding compartment | 18 | 2 | 11 | 18 |
| 57 | counter | preparation bench | 14 | 2 | 10 | 14 |
| 58 | lighter | fire starter | 14 | 1 | 10 | 14 |
| 59 | table | workbench | 23 | 0 | 19 | 23 |
| 60 | picture | moving portrait | 29 | 0 | 0 | 29 |
| 61 | switch | control lever | 7 | 0 | 7 | 7 |
| 62 | bee hive | apiary | 11 | 3 | 5 | 11 |
| 63 | tin cup | tin tankard | 6 | 1 | 4 | 6 |
| 64 | bowl | mixing basin | 14 | 0 | 10 | 14 |
| 65 | shovel | gardener's spade | 11 | 0 | 5 | 11 |

## Prior decisions

| # | Original | Replacement | Source |
|---|---|---|---|
| 1 | water | Black Lake water | Light 10% |
| 2 | salt | powdered moonstone | Light 10% |
| 3 | salt water | moonstone infusion | Light 10% |
| 4 | paint | potion | Light 10% |
| 5 | box | enchanted chest | Light 10% |
| 6 | apple | Shrivelfig fruit | Light 10% |
| 7 | apple plant | Shrivelfig plant | Light 10% |
| 8 | turtle | Hippogriff | Light 10% |
| 9 | brown bear | Acromantula | Light 10% |
| 10 | mouse | Ashwinder | Light 10% |
| 11 | pea plant | Puffapod | Light 10% |
| 12 | inclined plane | training ramp | Light 10% |
| 13 | cloth | robe fabric | Light 10% |
| 14 | unknown material | enchanted material | Light 10% |
| 15 | chocolate | Fizzing Whizzbee | Upgrade from Chocolate Frog |
| 16 | unknown substance | unidentified alchemical reagent | Upgrade from unidentified potion crystal |
| 17 | unknown plant | unidentified magical plant | Light 10% |
| 18 | light bulb | lantern | Upgrade from Muggle electric lamp |
| 19 | aluminum foil | Crystal Ball | Upgrade from Muggle aluminum foil |
| 20 | thermometer | potion-maker's thermometer | Light 10% |
| 21 | jug | cauldron | Light 10% |
| 22 | glass cup | potion vial | Light 10% |
| 23 | metal pot | Pewter Cauldron | Task review |
| 24 | sink | Aguamenti Basin | Task review |
| 25 | freezer | Glacius Cabinet | Task review |
| 26 | cupboard | Apothecary Cabinet | Task review |
| 27 | blue paint | Wit-Sharpening Potion | Task review |
| 28 | yellow paint | Pepperup Potion | Task review |
| 29 | green paint | Invigoration Draught | Task review |
| 30 | red paint | Strengthening Solution | Task review |
| 31 | green-blue paint | Elixir to Induce Euphoria | Task review |
| 32 | blue jay | Fwooper | Task review |
| 33 | dove | Golden Snidget | Task review |
| 34 | butterfly | Billywig | Task review |
| 35 | cherry tree | Dirigible Plum Plant | Task review |
| 36 | soil | Dragon Dung Compost | Task review |
| 37 | stopwatch | Enchanted Hourglass | Task review |
| 38 | wood block | Wand Blank | Task review |
| 39 | paper | Spell Scroll | Task review |
| 40 | wolf | Kneazle | Task review |
| 41 | fridge | Preservation Cabinet | Task review |
| 42 | stove | Incendio Hearth | Task review |
| 43 | seed jar | Botanical Phial | Task review |
| 44 | flower pot | Herbology Planter | Task review |
| 45 | battery | Deluminator | Task review |
| 46 | wire | Magic Thread | Task review |
| 47 | anode | Release Point | Task review |
| 48 | cathode | Return Point | Task review |
| 49 | terminal | Binding Point | Task review |
| 50 | solar panel | Sunlight Mirror | Task review |
| 51 | gas generator | Oil Lamp | Task review |

## Rooms

| Original | Replacement |
|---|---|
| kitchen | Castle Kitchens |
| workshop | Arthur Weasley's Shed |
| foundry | Dungeon Forge |
| bathroom | Prefects' Bathroom |
| outside | Forbidden Forest |
| living room | Gryffindor Common Room |
| bedroom | Gryffindor Dormitory |
| greenhouse | Herbology Greenhouse |
| art studio | Potions Classroom |
| hallway | Castle Corridor |

## Relationships and exceptions

- The [configuration](../configs/moderate30.json) extends [light10](../configs/light10.json). Matching is case-insensitive, longest phrase first and single pass. A Pewter Cauldron decodes to a metal pot. An unqualified cauldron decodes to a jug. The wrapper translates before action matching. Observations, examples, object lists, history and action instructions use the visible vocabulary. Generated model text stays verbatim.
- Salt and sodium chloride share powdered moonstone. Actions use sodium chloride. Block and wood block share Wand Blank. Actions use wood block. The blue-green and green-blue paint spellings, including space-separated forms, converge on Elixir to Induce Euphoria.
- Wit-Sharpening Potion plus Pepperup Potion yields Invigoration Draught. Add Wit-Sharpening Potion again to make Elixir to Induce Euphoria. Task 4 retains the original conflicting final instruction. Scoring requires the intermediate product first and the final one second.
- Shrivelfig seed, tree and fruit use apple biology. Dirigible Plum replaces cherry. Puffapod beans use pea genetics. Hippogriff stages follow turtle development. Acromantula, Kneazle and Ashwinder preserve the original lifespan ordering from longest to shortest.
- Unknown substance keeps its letter. The melting task uses unidentified alchemical reagent, the conductivity task uses unidentified magical material, and the temperature task uses unidentified elixir. Unknown E plant and seed retain E.
- The light transfer loop is a fictional interpretation of the original circuit. Use connect and disconnect. The Deluminator, Sunlight Mirror and Oil Lamp inherit battery, solar and gas behavior. Only the outdoor Sunlight Mirror qualifies for Task 26. The Crystal Ball transmits light and material B blocks it. These properties and potion recipes are experimental assumptions, not claims about the novels.

## Reference check

One full reference route per task yielded 1,017 actions. In paired fresh simulator replays, the original and decoded commands matched on score and completion at every recorded step. All 29 tasks reached 100 in each replay. Reference generation and independent runs can vary. This check bypasses the model and embedding matcher and uses full paths beyond the experiment's 15-step limit.

Truncating each reference route to its first 15 actions gives 371 steps. Light10 changed 230 (62.0%) and moderate30 changed 310 (83.6%). This includes room renames.

The last two columns count actions whose displayed text changed, including room changes. They use the same reference routes for both profiles.

| # | Task | Translated first objective | Steps | Light 10% | Moderate 30% |
|---|---|---|---:|---:|---:|
| 1 | `change-the-state-of-matter-of` | change the state of matter of Black Lake water | 22 | 5 | 18 |
| 2 | `chemistry-mix` | use chemistry to create the substance 'moonstone infusion' | 20 | 7 | 18 |
| 3 | `chemistry-mix-paint-secondary-color` | use chemistry to create Invigoration Draught | 12 | 10 | 10 |
| 4 | `chemistry-mix-paint-tertiary-color` | use chemistry to create Elixir to Induce Euphoria | 19 | 14 | 15 |
| 5 | `find-animal` | find a(n) animal | 10 | 7 | 9 |
| 6 | `find-living-thing` | find a(n) living thing | 10 | 7 | 9 |
| 7 | `find-non-living-thing` | find a(n) non-living thing | 5 | 3 | 4 |
| 8 | `find-plant` | find a(n) plant | 10 | 8 | 9 |
| 9 | `freeze` | freeze Black Lake water | 22 | 5 | 18 |
| 10 | `grow-fruit` | grow a Shrivelfig fruit | 56 | 30 | 38 |
| 11 | `grow-plant` | grow a Shrivelfig plant from seed | 29 | 12 | 17 |
| 12 | `identify-life-stages-1` | focus on the 4 life stages of the Hippogriff, starting from earliest to latest | 39 | 8 | 8 |
| 13 | `identify-life-stages-2` | focus on the life stages of the Shrivelfig plant, starting from earliest to latest | 14 | 8 | 8 |
| 14 | `inclined-plane-determine-angle` | determine which of the two training ramps (C, B) has the shallowest angle | 54 | 46 | 53 |
| 15 | `inclined-plane-friction-named-surfaces` | determine which of the two training ramps (Spell Scroll, robe fabric) has the most friction | 50 | 42 | 49 |
| 16 | `inclined-plane-friction-unnamed-surfaces` | determine which of the two training ramps (enchanted material C, enchanted material H) has the most friction | 177 | 169 | 176 |
| 17 | `lifespan-longest-lived` | find the animal with the longest life span | 5 | 5 | 5 |
| 18 | `lifespan-longest-lived-then-shortest-lived` | find the animal with the longest life span, then the shortest life span | 6 | 6 | 6 |
| 19 | `lifespan-shortest-lived` | find the animal with the shortest life span | 5 | 5 | 5 |
| 20 | `measure-melting-point-known-substance` | measure the melting point of Fizzing Whizzbee, which is located around the Castle Kitchens | 25 | 15 | 23 |
| 21 | `measure-melting-point-unknown-substance` | measure the melting point of solid unidentified alchemical reagent C, which is located around the Castle Kitchens | 31 | 25 | 29 |
| 22 | `melt` | melt Black Lake water | 32 | 7 | 24 |
| 23 | `mendelian-genetics-known-plant` | determine whether tall plant height is a dominant or recessive trait in the Puffapod | 126 | 58 | 77 |
| 24 | `mendelian-genetics-unknown-plant` | determine whether blue seed color is a dominant or recessive trait in the unidentified magical E plant | 128 | 56 | 77 |
| 25 | `power-component` | illuminate the red lantern | 9 | 5 | 7 |
| 26 | `power-component-renewable-vs-nonrenewable-energy` | illuminate the red lantern by powering it using a renewable source of light | 24 | 10 | 20 |
| 27 | `test-conductivity` | determine if the Crystal Ball is light-transmitting | 28 | 22 | 24 |
| 28 | `test-conductivity-of-unknown-substances` | determine if unidentified magical material B is light-transmitting | 28 | 22 | 24 |
| 29 | `use-thermometer` | measure the temperature of unidentified elixir B, which is located around the Gryffindor Common Room | 21 | 18 | 18 |
| | **Total** | | **1017** | **635** | **798** |
