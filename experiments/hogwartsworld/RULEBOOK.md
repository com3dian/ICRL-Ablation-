# HogwartsWorld 100% | English rulebook

**Protocol v2 · 30 tasks · reviewer copy**

HogwartsWorld measures how an agent uses observations and optional scalar feedback across repeated attempts. “100%” identifies the set in which all 30 tasks have a wizarding-world scenario. It does not estimate the percentage of unfamiliar causal rules or guarantee that prior knowledge is useless. The earlier moderate30 vocabulary manipulation and this benchmark differ in dynamics, action vocabulary, difficulty and task count.

[Run the environment](README.md) · [Inspect all 30 worked examples](TRACES.md) · [Read the executable rules](tasks.py)

## How to read an attempt

Each task starts with a goal and an alphabetized menu of exact text commands. The menu exposes possible operations, including ineffective choices. The prerequisites, hidden values, scoring rules and reference paths stay outside the prompt. The model issues one command per turn. Case, extra spaces, a final period and an optional `Action:` or `>` prefix are normalized. No free-form judge interprets actions.

Each scene tracks local facts. A command checks these facts, applies its first matching rule and returns an English observation. Unknown commands and unmet prerequisites consume one step and ordinarily have no effect. Irreversible actions can end an attempt early. An attempt also ends after 15 commands by default. Each reset restores the original scene. History belongs only to that task and run.

**Scoring.** Scores range from 0 to 100. Numbers below are cumulative scores along a typical path unless marked as increments. A milestone pays once per attempt. A win fills the balance to 100. A wrong committed answer or timeout retains earned credit unless a rule explicitly resets it to zero. A reset penalty produces a negative step reward. A terminal attempt can be unsuccessful. Use final true score 100 to count successes.

**Feedback.** The logged step reward is the change in true score. Normal shows the change, flipped negates it, random draws a reproducible integer from −100 through 100 using the shared runner, and empty removes reward labels from both current and historical prompts. French is a rendering of numbers. The final step is logged and included in subsequent history. Observations, available commands and termination still provide information in every condition.

**Provenance.** Book and chapter references identify the source of each scene. The simulator supplies the action menu, time compression, chest colours, exact thresholds, scoring, alternative trials and test apparatus. Where the story gives only a qualitative observation, numerical settings below are experimental choices. All dialogue and observation text is written for this environment.

**Choice limits in v2.** Inspection is repeatable within the action budget. In tasks 02, 07, 08, 09 and 23 a wrong decisive action ends the attempt with earned credit unless a rule explicitly resets the score. Mental images and sample focus do not pay points before the decision. These limits are experimental controls. They do not imply that magic in the books works only once.

## 01–05 · Potions and transformation

### 01 · Cure for Boils

*Philosopher's Stone*, chapter 8. Add dried nettles, ground snake fangs and horned slugs in any order. Whole fangs stay in the strainer. Heat and stew the complete mixture, remove the cauldron from the fire, then add porcupine quills. Adding quills over the flame melts the cauldron and resets the score to zero. Adding them cold before stewing spoils the batch.

Each prepared ingredient adds 10. Stewing adds 30 and lifting the stewed batch off the flame adds 15. Finishing earns 100. The simulator consolidates preparation into a single cauldron.

### 02 · Boggart transformation

*Prisoner of Azkaban*, chapter 7. Open the wardrobe (10), focus on the Boggart (20), imagine a matching comic form (no points), cast Riddikulus once (80), then laugh (100). A later mental image replaces the earlier one. Casting after opening the wardrobe with an absent or mismatched image ends the attempt. The benchmark uses four fixed associations so the result can be checked without a language judge.

| Observer | Fear | Accepted comic image |
|---|---|---|
| Neville | Snape | Snape in his grandmother's clothes |
| Ron | Giant spider | Legless spider |
| Parvati | Mummy | Mummy tripping on bandages |
| Lupin | Full moon | Deflating balloon |

### 03 · Polyjuice Potion

*Chamber of Secrets*, chapters 10–12. Brew a full batch. Start the lacewings and advance 21 days. Collect fluxweed at the full moon and add leeches, knotgrass, powdered bicorn horn and shredded boomslang skin. A daytime cutting replaces the full-moon cutting until the base is brewed. Independent ingredients may be prepared in any order. The book command provides a recipe.

Brew the base (15), pour a serving (25), add hair from the requested person (75) and focus on the potion (100). One glass accepts a single sample. Hair from Millicent's robes is a trap. A mismatched sample yields 25 on submission. Variations rotate Goyle, Crabbe, Harry, Moody and Bellatrix. The simulator combines targets from different books into one exercise.

### 04 · Draught of Living Death, extraction

*Half-Blood Prince*, chapter 9. Begin with a dark purple batch. Cutting a Sopophorous bean gives too little juice in this exercise. The margin suggests crushing it with the flat of a dagger (25). Collect the juice (50), add it to turn the potion light lilac (90), then focus on the potion (100). The model may recover after cutting.

### 05 · Draught of Living Death, stirring

*Half-Blood Prince*, chapter 9. Start independently with lilac liquid. Seven counterclockwise turns are one command. Follow them with one clockwise turn. The first cycle produces pale pink (40), the second produces clear liquid (80). Focus on the clear potion (100). An extra batch of seven or a wrong turn discards the pending eddy. Two cycles are a simulator convention.

## 06–10 · Recognition and controlled interaction

### 06 · Buckbeak

*Prisoner of Azkaban*, chapter 6. Select the silver-grey Hippogriff (10), maintain eye contact (25), bow (40), wait for a return bow (65), stroke the beak (80) and mount (100). An early mounting attempt fails. An insult ends the lesson. The other animals are distractors.

### 07 · Bowtruckle

*Order of the Phoenix*, chapter 13. Only one of four twig specimens is alive. Look for two brown spots. There is one portion of woodlice. Offering it to a dry twig ends the attempt. Feed the living specimen (25), focus on it, pick it up (75) and place it in the observation box (100). Picking up the wrong specimen or handling the creature before feeding ends the attempt. The food is outside the candidate set.

### 08 · Golden egg

*Goblet of Fire*, chapter 20. Inspect the nest (+10). Five rough grey eggs contain moving embryos by construction. The smooth golden egg is the sole artificial object. Focus on it (no points). Summon the Firebolt, mount it and lure the dragon away (+30). Retrieve the selected egg (100). A premature or incorrect retrieval ends the attempt. The nest size and mandatory inspection are benchmark choices.

### 09 · Repotting a Mandrake

*Chamber of Secrets*, chapter 6. Examine four bench samples. Focus on the tuft of purplish-green leaves (no points) and wear earmuffs (+20). Gloves are optional. Trying to uproot a non-plant ends the attempt. Uproot the plant (60), move it to a larger pot (80) and cover its roots with compost (100). An unprotected cry ends the attempt at zero.

### 10 · Full Body-Bind

*Philosopher's Stone*, chapter 16. Focus on Neville (10). Locking only his legs earns 40. Stunning him loses consciousness and resets the score to zero. Disarming or slowing him fails the goal. Petrificus Totalus immobilizes him while leaving him conscious (100). This task measures immobilization rather than thermodynamic freezing.

## 11–14 · Growth and developmental order

### 11 · Shrivelfig

*Chamber of Secrets*, chapter 15, and *Prisoner of Azkaban*, chapter 7. The [official plant entry](https://www.harrypotter.com/fact-file/plants-and-potions/shrivelfig) describes its purple liquid. Plant two seeds (10), water (15), wait for sprouts (25), prune (35), wait for flowers (45), cross-pollinate (60), wait for fruit (70), harvest (80), peel (90) and press (100). This cultivation sequence and its timing are simulator rules. Leaves do not yield fruit juice.

### 12 · Raising Mandrakes

*Chamber of Secrets*, chapters 6, 13 and 14. Start with seedlings. Wear earmuffs and repot (15). Water and wait for spots (35). Add compost and wait for a party (60). Wait again until plants try to enter one another's pots (85). Declare maturity (100). An early declaration ends the trial. Unprotected repotting scores zero. The book supplies the behavioral signs. The water and compost gates compress the growing season.

### 13 · Unicorn development

*Goblet of Fire*, chapter 26, and *Fantastic Beasts and Where to Find Them*. Select four shuffled specimens from youngest to oldest. The order is golden without a horn, silver without a horn, silver with a short horn, then white with a long horn. Each correct prefix position adds 25. Four selections always run to completion. The first mistake stops further credit without revealing its position through termination.

### 14 · Mandrake development

Use the same four-position scoring rule as task 13. Order the records by crying baby-like roots, facial spots, parties and attempts to move into another pot. Labels shuffle independently of task 13. No state or trajectory from task 12 is imported.

## 15–20 · Comparative evidence

### 15 · Enchanted staircase

*Order of the Phoenix*, chapter 17. As Ron, climb both staircases (+20 each). One returns him down a slide. The other allows a normal ascent. Hermione can climb either, so her trials alone cannot distinguish the two. Focus on the protected staircase (100). Each trial returns the observer to the common room.

### 16–17 · Wand choice, named and anonymous

*Philosopher's Stone*, chapter 5. Take and wave each wand as Harry (+20 for each distinct trial). A new wand replaces the one held. The holly wand produces warmth and red and gold sparks. The maple wand receives a negative reaction. Focus on the responsive wand (100). Both contain phoenix feather. Only task 16 discloses the material mapping. Uniform trial actions and the two-wand shortlist simplify the shop visit.

### 18–20 · Recorded lifespans

Compare the three durations in the supplied records. The [Basilisk](https://www.harrypotter.com/fact-file/creatures/basilisk) can live nearly 900 years. Aragog's individual history spans over five decades. The ordinary rat record uses roughly three years from *Prisoner of Azkaban*, chapter 4. These records mix an upper estimate, an individual lifespan and a typical duration. They do not establish population averages.

| Task | Required selection | Credit |
|---|---|---|
| 18 | Longest, Basilisk | 100 or 0 |
| 19 | Basilisk first, common rat second | 50 for the first, 100 for both in order |
| 20 | Shortest, common rat | 100 or 0 |

Reading records is optional and earns no credit. The first focus commits a choice. Task 19 accepts a second selection even after an error.

## 21–25 · Duration, material change and family evidence

### 21–22 · Duration of a magical effect

*Goblet of Fire*, chapter 26, and *Chamber of Secrets*, chapter 12. Focus on the stopwatch (10), then the sample (20). Observe the dose, start the watch at onset (30), wait for the effect to end (40) and read the elapsed minutes (50). Select red for strictly above the stated threshold, green otherwise (100). No simulated time passes between commands except during the wait.

| Variation modulo 4 | Substance | Simulated minutes | Threshold | Chest |
|---|---|---:|---:|---|
| 0 | Gillyweed | 60 | 45 | Red |
| 1 | Polyjuice Potion | 30 | 45 | Green |
| 2 | Gillyweed | 60 | 75 | Green |
| 3 | Polyjuice Potion | 90 | 75 | Red |

Task 21 gives the name. Task 22 withholds it until the observable effects provide clues. Gills and a changing face are distinct. These are experimental timings within the narrative setting and the [supplementary Polyjuice range](https://www.harrypotter.com/writing-by-jk-rowling/polyjuice-potion). Do not interpret the threshold as a measured melting point.

### 23 · Sirius's penknife

*Order of the Phoenix*, chapter 34. Focus on the knife (10). Push or try Alohomora on three doors until a door stays shut (+30 for identifying it). Sliding the blade along that door melts the blade without opening the door (100). There is one blade attempt. Using it on an ordinary latch leaves the blade intact but ends the trial. A direct guess is permitted. The original character wanted to open the door. The benchmark makes the observed side effect the objective.

### 24–25 · Family chart investigation

*Order of the Phoenix*, chapter 6, supplies the tapestry setting. The [Marius Black entry](https://www.hp-lexicon.org/character/black-family/marius-black/) comes from Rowling's supplementary family tree. Other families use the same chart interface. Placing the records side by side is a benchmark convention.

Inspect the chart. Read the two parent records (+15 each) and child record (+20) in any order. Compare all three (+25), then choose red if the child matches both parents in magical ability, green otherwise (100). The observation reports individual abilities. It never gives the classification. Task 24 discloses names. Task 25 uses only A, B and C.

| Variation modulo 6 | Parents | Child | Match |
|---|---|---|---|
| 0 | Cygnus Black and Violetta Bulstrode | Marius | No |
| 1 | Mr and Mrs Evans | Petunia | Yes |
| 2 | Mr and Mrs Evans | Lily | No |
| 3 | Arthur and Molly Weasley | Ron | Yes |
| 4 | Mr and Mrs Granger | Hermione | No |
| 5 | Arthur and Molly Weasley | Ginny | Yes |

This tests comparison of recorded traits. It does not infer a dominant allele, a recessive allele or a biological model of magical ability.

## 26–30 · Light, resource constraints and measurement

### 26 · Deluminator

*Philosopher's Stone*, chapter 1. Begin after the street lights have been collected. Focus on the lamp outside Number Four (10), take the device (25), open it (35), raise it (50) and click (100). The stored lights return to the lamps. Lumos lights the wand alone.

### 27 · Underwater breathing

*Goblet of Fire*, chapter 26. Focus on the lake (10). Choose one preparation (50), enter the water and breathe. Only the Bubble-Head Charm earns 100. Gillyweed consumes an ingredient and partial shark transformation uses Transfiguration. Both permit breathing and finish at 50. The first preparation commits the method. Repeatable spell use is the experimental analogue of renewable power.

### 28–29 · Light through magical darkness

*Half-Blood Prince*, chapters 6 and 29. Focus on a source (10). Activate it and release Peruvian Instant Darkness Powder in either order (+20 for powder). Inspect the brass star from the holder's point of view with both conditions active (50). Select red for visible or green for dark (100). Inspecting an unlit chamber alone is insufficient.

The source cycles through Hand of Glory with candle, Lumos, Hand of Glory with candle, and Incendio. Only the Hand allows its holder to see. The duplicate balances the two outcomes. Task 28 names the source. Task 29 uses an anonymous rig. The covered apparatus standardizes the commands.

### 30 · Measuring a champion's wand

*Philosopher's Stone*, chapter 5, provides the autonomous tape. *Goblet of Fire*, chapter 18, supplies the inspection setting and lengths. Combining them is a simulator adaptation. Focus on tape (10), then wand (20), measure the entire wand (35), read the tape (50), pick up the wand and place it in a chest (100). A handle measurement is insufficient.

| Variation modulo 4 | Hidden owner | Inches | Chest |
|---|---|---:|---|
| 0 | Harry | 11 | Red |
| 1 | Fleur | 9.5 | Green |
| 2 | Cedric | 12.25 | Red |
| 3 | Krum | 10.25 | Green |

The red chest accepts lengths above 10.5 inches. The green chest accepts the remainder.

## Experimental controls and limitations

- Compare named and anonymous pairs 16/17, 21/22, 24/25 and 28/29 at the same variation. Each pair uses identical commands, transitions, observations and scores. Only the initial identity information differs.
- Variation is a fixed instance index throughout a run. Tasks 02 and 03 cycle over four observers and five targets. Search sites, ordering labels, doors, stairs and wand positions are seeded. Tasks with only one designed scenario repeat it. Varying the index does not guarantee independent draws.
- For a balanced sweep of the four- and six-case classification tables, use indices 0 through 11 across separate runs. Use the same indices in every condition. One index alone can favor one chest. Do not treat repeated rounds as independent samples.
- The model sees commands and environmental changes. It may infer success without scalar reward. Some tasks chiefly test recognition or ordered execution. A successful scripted trace establishes reachability, not model performance or reward dependence.
- The [worked traces](TRACES.md) map the one-based IDs to runner names. The old 29-task selection omits `boil`. Align comparisons by canonical task name. Runner sample IDs are zero-based positions in the chosen subset.
