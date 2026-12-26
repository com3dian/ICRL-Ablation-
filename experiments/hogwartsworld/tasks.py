"""HogwartsWorld 100. Task order follows sorted ScienceWorld names, including boil."""
from .engine import Scene


def cure(s):
    s.goal = "Potions. Brew a Cure for Boils from nettles, snake fangs, horned slugs and porcupine quills."
    s.add("grind fangs", "!ground", "ground", "The mortar contains powdered fangs.")
    s.add("add fangs", "ground !fangs", "fangs", "The powder disperses.", 10)
    s.add("add fangs", "!ground", "", "Whole fangs remain in the strainer.")
    s.add("add nettles", "", "nettles", "Dried nettles soak in the liquid.", 10)
    s.add("add slugs", "", "slugs", "Horned slugs float in the mixture.", 10)
    s.add("heat cauldron", "", "hot", "The cauldron sits over a flame.")
    s.add("stew mixture", "hot slugs nettles fangs", "stewed", "The slugs soften in the brew.", 30)
    s.add("remove from fire", "hot stewed", "!hot", "The cauldron rests on the bench.", 15)
    s.add("remove from fire", "hot", "!hot", "The cauldron rests on the bench.")
    s.add("add quills", "hot", "", "Green smoke rises. The cauldron melts.", end="zero")
    s.win("add quills", "stewed !hot", "The mixture settles in the intact cauldron.")
    s.add("add quills", "", "", "The raw mixture clumps.", end="stop")


def boggart(s):
    cases = [("Neville", "Snape", "snape in grandmother's clothes"),
             ("Ron", "a giant spider", "a legless spider"),
             ("Parvati", "a mummy", "a mummy tripping on bandages"),
             ("Lupin", "the full moon", "a deflating balloon")]
    person, fear, joke = cases[s.v % 4]
    s.goal = (f"Staff room. As {person}, transform the Boggart into a comic version of its current form "
              "and defeat it. You can revise your mental image, but have only one cast of Riddikulus.")
    s.chain("", [("open wardrobe", "out", f"You see {fear}.", 10),
                 ("focus on boggart", "seen", f"The figure resembles {fear}.", 10)])
    for _, _, image in cases:
        match = image == joke
        s.add("imagine " + image, "seen !changed", "comic" if match else "!comic",
              "You picture " + image + ".")
    s.add("cast riddikulus", "comic !changed", "changed", f"You see {joke}.", 60)
    s.add("cast riddikulus", "out !changed", "", "The figure keeps its shape. Your turn ends.", end="stop")
    s.win("laugh", "changed", "The Boggart vanishes.")
    s.add("cast lumos", "", "", "The wardrobe is lit.")


def polyjuice(s):
    target = ("Goyle", "Crabbe", "Harry", "Moody", "Bellatrix")[s.v % 5]
    s.goal = f"Prepare a full batch of Polyjuice Potion to take on {target}'s appearance. Focus on the finished potion."
    s.add("read recipe", "", "", "Stew lacewings for 21 days. Use full-moon fluxweed, knotgrass, leeches, powdered bicorn horn and boomslang skin. Add a human sample to a portion.")
    s.add("start stewing lacewings", "!start", "start", "The lacewings simmer.")
    s.add("wait 21 days", "start !flies", "flies", "Three weeks pass. The lacewings are stewed.")
    s.add("pick fluxweed at full moon", "!base", "flux", "Moonlit fluxweed collected.")
    s.add("pick fluxweed at noon", "!base", "!flux", "Fresh daytime cutting collected.")
    for item, flag in [("leeches", "leeches"), ("knotgrass", "knot"),
                       ("powdered bicorn horn", "horn"), ("shredded boomslang skin", "skin")]:
        s.add("add " + item, "!" + flag, flag, f"You add {item} to the brew.")
    s.add("brew base", "!base flies flux leeches knot horn skin", "base", "The brew thickens.", 15)
    s.add("brew base", "!base", "", "The brew will not thicken. Check ingredients and preparation.")
    s.add("pour into glass", "base !glass", "glass", "A serving is ready.", 10)
    s.add("pour into glass", "glass", "", "The only glass is already full.")
    for name in ("Goyle", "Crabbe", "Harry", "Moody", "Bellatrix", "Millicent's robes"):
        match = name == target
        s.add("add hair from " + name.lower(), "glass !mixed", "mixed right" if match else "mixed",
              "The potion turns muddy khaki." if name == "Goyle" else "The potion hisses and changes colour.",
              50 if match else 0)
    s.win("focus on potion", "mixed right", "Selection recorded.")
    s.add("focus on potion", "mixed", "", "Selection recorded.", end="stop")


def extract(s):
    s.goal = "Turn the dark purple Draught of Living Death light lilac, then focus on the potion."
    s.add("read textbook", "", "", "Cut the Sopophorous bean to extract juice.")
    s.add("read margin", "", "", "The Prince suggests the flat of a silver dagger.")
    s.add("cut bean", "!juice", "drops", "The blade slips. A few drops emerge.")
    s.add("crush bean with flat of dagger", "!juice", "juice !drops", "A pool of juice spreads out.", 25)
    s.add("collect juice", "juice !enough", "enough", "The spoon fills with juice.", 25)
    s.add("collect juice", "drops", "", "Only a few drops stick to the spoon.")
    s.add("add juice", "enough !lilac", "lilac", "The potion turns pale lilac.", 40)
    s.add("add juice", "drops !lilac", "", "The liquid stays dark purple.")
    s.win("focus on potion", "lilac", "You inspect the lilac liquid.")


def stir(s):
    s.goal = "Finish a fresh lilac Draught of Living Death. Stir until clear as water, then focus on it."
    s.add("read margin", "", "", "After every seventh counterclockwise turn, stir once clockwise.")
    for phase, next_phase, color in [("!pink", "pink", "pale pink"), ("pink", "clear", "clear as water")]:
        s.add("stir clockwise", phase + " seven !clear", next_phase + " !seven",
              "The potion is " + color + ".", 40)
    s.add("stir clockwise", "!clear", "!seven", "The eddy breaks. The colour holds.")
    s.add("stir counterclockwise seven times", "seven !clear", "!seven", "You overshoot. The eddy breaks.")
    s.add("stir counterclockwise seven times", "!clear", "seven", "A deep eddy forms.")
    s.add("stir clockwise seven times", "!clear", "!seven", "The surface foams briefly.")
    s.win("focus on potion", "clear", "The brew is transparent.")


def buckbeak(s):
    s.goal = "Paddock. Gain the trust of Buckbeak, the silver-grey Hippogriff, and mount him."
    for colour in ("black", "chestnut", "silver-grey"):
        match = colour == "silver-grey"
        s.add("focus on " + colour + " hippogriff", "!bow", "target" if match else "!target !eyes",
              "The " + colour + " animal watches you.", 10 if match else 0)
    s.chain("target", [("maintain eye contact", "eyes", "Orange eyes meet yours.", 15),
                       ("bow", "bow", "The creature studies you.", 15),
                       ("wait", "trust", "Buckbeak bows in return.", 25),
                       ("stroke beak", "touch", "He permits your touch.", 15)])
    s.add("insult hippogriff", "", "", "Talons lash out. The lesson ends.", end="stop")
    s.win("mount", "touch", "You are astride Buckbeak.")
    s.add("mount", "target", "", "The animal backs away.")


def search(s):
    plant = s.number == 9
    egg = s.number == 8
    n = 6 if egg else 4
    s.rng.seed(f"search-{s.number}-{s.v}")
    key = s.rng.randrange(n)
    if plant:
        s.goal = ("Greenhouse Three. Identify the only plant on the bench, focus on it and safely repot it. "
                  "You may examine and refocus freely, but you have one uprooting attempt.")
        descriptions = ["A tuft of purplish-green leaves.", "A folded leather glove.", "A clay pot.", "A trowel."]
    elif egg:
        s.goal = "Triwizard arena. Inspect the nest, focus on the only non-living egg in the dragon's clutch and retrieve it safely."
        descriptions = ["A smooth reflective golden shell."] + ["A rough grey shell with movement inside."] * 5
    else:
        s.goal = ("Find the only living specimen among the twigs. Examine the samples, offer your only "
                  "portion of food, focus on the specimen and move it safely into the box. "
                  "You may attempt one pickup.")
        descriptions = ["Two brown dots near the tip."] + ["Dry bark with shallow cracks."] * 3
    for i in range(n):
        label = "sample " + chr(97 + i)
        s.add("examine " + label, "", "", descriptions[(i - key) % n])
        if not egg and not plant:
            if i == key:
                s.add("offer woodlice to " + label, "!fed", "fed", "Long fingers reach for the woodlice.", 25)
            else:
                s.add("offer woodlice to " + label, "!fed", "", "Nothing moves. No food remains.", end="stop")
        # Refocusing should never reveal the answer through intermediate credit.
        s.add("focus on " + label, "!held", "selected target" if i == key else "selected !target",
              f"You focus on {label}.")
    if plant:
        s.add("wear earmuffs", "", "safe", "Sound fades.", 20)
        s.add("wear gloves", "", "gloves", "Your hands are covered.")
        s.add("uproot specimen", "target !safe", "", "A shriek knocks you unconscious.", end="zero")
        s.add("uproot specimen", "selected !target", "", "You chose an inanimate object. The trial ends.", end="stop")
        s.chain("target safe", [("uproot specimen", "held", "A baby-like root kicks silently.", 40),
                               ("plant in larger pot", "potted", "The roots settle.", 20)])
        s.win("cover roots with compost", "potted", "The plant settles into fresh compost.")
    elif egg:
        s.add("inspect nest", "", "nest", "A dragon guards six eggs.", 10)
        s.chain("", [("cast accio firebolt", "broom", "A broom shoots toward you.", 0),
                     ("mount broom", "flying", "You lift off.", 0),
                     ("lure dragon away", "away", "The dragon follows you away from the nest.", 30)])
        s.win("retrieve egg", "nest away target", "You recover the golden egg.")
        s.add("retrieve egg", "", "", "The retrieval ends without the prize.", end="stop")
    else:
        s.add("pick up specimen", "fed target !held", "held", "The little creature grips your hand.", 50)
        s.add("pick up specimen", "selected !held", "", "The handling attempt fails. The lesson ends.", end="stop")
        s.win("place in box", "held", "The creature settles in the box.")


def bind(s):
    s.goal = "Common room. Immobilize Neville completely while keeping him conscious."
    s.add("focus on neville", "", "aim", "Neville blocks the exit.", 10)
    s.add("cast locomotor mortis", "aim", "legs", "His legs lock but his arms move.", 30)
    s.add("cast expelliarmus", "aim", "", "His hands are empty.")
    s.add("cast impedimenta", "aim", "", "He slows down briefly.")
    s.add("cast stupefy", "aim", "", "He loses consciousness.", end="zero")
    s.win("cast petrificus totalus", "aim", "He is rigid, his eyes still moving.")


def fig(s):
    s.goal = "Grow a Shrivelfig from seed, harvest the fruit and extract its magical juice."
    s.chain("", [("plant seeds", "seeds", "Two seeds lie in compost.", 10),
                 ("water soil", "water", "The soil is moist.", 5),
                 ("wait", "shoot", "Seedlings emerge.", 10),
                 ("prune shoots", "pruned", "Side shoots remain.", 10),
                 ("wait", "flowers", "Flowers open on both plants.", 10),
                 ("cross pollinate", "pollen", "Pollen passes between flowers.", 15),
                 ("wait", "fruit", "A fig ripens.", 10),
                 ("harvest fruit", "picked", "You hold the fruit.", 10),
                 ("peel fruit", "peeled", "The skin comes away.", 10)])
    s.add("pick leaves", "shoot", "", "These leaves contain no fruit juice.")
    s.win("press fruit", "peeled", "Purple liquid collects in a vial.")


MANDRAKES = ["Baby-like roots cry and kick.", "Spots cover their faces.",
             "They held a noisy party last night.", "They try to move into each other's pots."]
UNICORNS = ["Golden coat, no horn.", "Silver coat, no horn.",
            "Silver coat, a short horn.", "White coat, a long horn."]


def grow(s):
    s.goal = "Raise young Mandrakes to full maturity for the restorative draught. Declare maturity when ready."
    s.add("wear earmuffs", "", "safe", "The greenhouse falls silent.")
    s.add("repot seedlings", "!safe", "", "A cry knocks you out.", end="zero")
    s.chain("safe", [("repot seedlings", "potted", MANDRAKES[0], 15),
                     ("water plants", "water", "The soil darkens.", 0),
                     ("wait", "teen", MANDRAKES[1], 20),
                     ("add compost", "fed", "Fresh compost covers the roots.", 0),
                     ("wait", "party", MANDRAKES[2], 25),
                     ("wait", "adult", MANDRAKES[3], 25)])
    s.win("declare maturity", "adult", "Assessment recorded.")
    s.add("declare maturity", "", "", "Assessment recorded.", end="stop")


def stages(s):
    animal = s.number == 13
    descriptions = UNICORNS if animal else MANDRAKES
    species = "unicorns" if animal else "Mandrake groups"
    labels = list("abcd")
    s.rng.seed(f"stages-{s.number}-{s.v}")
    s.rng.shuffle(labels)
    evidence = dict(zip(labels, descriptions))
    s.goal = f"Order the four {species} from youngest to oldest. Focus once per specimen in order.\n"
    s.goal += "\n".join(f"{key.upper()} — {evidence[key]}" for key in sorted(labels))
    # Keep four selections even after an error, so termination does not reveal the first miss.
    for i, correct in enumerate(labels):
        for label in "abcd":
            action = "focus on " + label
            stage = f"pos{i}" if i else "!started"
            obs = "Recorded " + label.upper() + "."
            if label == correct:
                s.add(action, stage + " !miss", f"started !pos{i} pos{i + 1}", obs,
                      25, "win" if i == 3 else "")
            s.add(action, stage, f"started miss !pos{i} pos{i + 1}", obs,
                  end="stop" if i == 3 else "")


def stairs(s):
    s.goal = "As Ron, test both Gryffindor staircases and identify the one that prevents boys from ascending."
    key = s.rng.choice("ab")
    for x in "ab":
        s.add("ask hermione to climb " + x, "", "", "Hermione climbs and returns.")
        s.add("climb " + x, "", x, "The steps flatten. You slide back down." if x == key
              else "You reach the landing and return.", 20)
    s.decide("a b", ["focus on a", "focus on b"], "focus on " + key)


def wands(s):
    s.goal = "At Ollivanders, test both wands as Harry, then focus on the one that chooses you."
    key = s.rng.choice("ab")
    for x in "ab":
        if s.number == 16:
            wood = "holly" if x == key else "maple"
            s.goal += f" Wand {x.upper()} is {wood} with phoenix feather."
        other = "b" if x == "a" else "a"
        s.add("take wand " + x, "", f"hold{x} !hold{other}",
              "Your fingers grow warm." if x == key else "You grip the wand.")
        s.add("wave wand " + x, "hold" + x, x, "Red and gold sparks fly." if x == key
              else "Ollivander shakes his head.", 20)
    s.decide("a b", ["focus on wand a", "focus on wand b"], "focus on wand " + key)


def lifespan(s):
    records = [("basilisk", "Reported to live almost 900 years."),
               ("aragog", "This spider lived for over five decades."),
               ("common rat", "Typical lifespan around three years.")]
    s.rng.shuffle(records)
    goal = {18: "longest", 19: "longest, then the shortest", 20: "shortest"}[s.number]
    s.goal = f"Compare the recorded durations, including an individual record. Focus on the {goal}."
    for name, note in records:
        s.add("read " + name, "", "", note)
    options = ["focus on " + name for name, _ in records]
    if s.number == 19:
        for option in options:
            hit = option == "focus on basilisk"
            s.add(option, "!first", "first right" if hit else "first", "Selection recorded.", 50 if hit else 0)
        s.decide("first right", options, "focus on common rat")
        for option in options:
            s.add(option, "first", "", "Selection recorded.", end="stop")
    else:
        s.decide("", options, "focus on common rat" if s.number == 20 else "focus on basilisk")


def boxes(s, guard, red, verb="focus on"):
    s.decide(guard, [verb + " red chest", verb + " green chest"],
             verb + (" red chest" if red else " green chest"))


def duration(s):
    # Each threshold and each sample type has both outcomes over a block of four.
    gills = s.v % 2 == 0
    cutoff = (45, 45, 75, 75)[s.v % 4]
    minutes = (60, 30, 60, 90)[s.v % 4]
    name = "Gillyweed" if gills else "Polyjuice Potion"
    sample = name if s.number == 21 else "an unidentified sample"
    s.goal = (f"Measure the duration of {sample}. Focus on the stopwatch, then the sample. "
              f"Start timing at onset. Focus on the red chest if longer than {cutoff} minutes, green otherwise.")
    onset = "Gills open in the lake." if gills else "The volunteer takes on another face."
    offset = "The gills close at the surface." if gills else "The original face returns."
    s.chain("", [("focus on stopwatch", "clock", "The watch reads zero.", 10),
                 ("focus on sample", "sample", "A single dose is ready.", 10),
                 ("observe dose", "active", onset, 0),
                 ("start stopwatch", "running", "Timing begins.", 10),
                 ("wait for effect to end", "ended", offset, 10),
                 ("read stopwatch", "read", f"Elapsed time is {minutes} minutes.", 10)])
    s.add("read stopwatch", "!ended", "", "No completed interval.")
    boxes(s, "read", minutes > cutoff)


def knife(s):
    s.goal = ("Department of Mysteries. Focus on Sirius's penknife and melt its blade using your surroundings. "
              "You may test doors freely, but may use the blade on only one door.")
    key = s.rng.choice("abc")
    s.add("focus on penknife", "", "knife", "A folding blade with tools for locks.", 10)
    for x in "abc":
        locked = x == key
        for verb in ("push door ", "cast alohomora on door "):
            s.add(verb + x, "knife !found" if locked else "knife", "found" if locked else "",
                  "The door stays firmly shut." if locked else "The door swings open.", 30 if locked else 0)
            if locked:
                s.add(verb + x, "knife", "", "It remains locked.")
        action = "slide blade along door " + x
        if locked:
            s.win(action, "knife", "The door stays closed. The blade has melted away.")
        else:
            s.add(action, "knife", "", "The latch clicks. The blade is intact. Your trial ends.", end="stop")


def genealogy(s):
    families = [
        ("Cygnus Black", "Violetta Bulstrode", "Marius Black", True, False),
        ("Mr Evans", "Mrs Evans", "Petunia Evans", False, False),
        ("Mr Evans", "Mrs Evans", "Lily Evans", False, True),
        ("Arthur Weasley", "Molly Weasley", "Ron Weasley", True, True),
        ("Mr Granger", "Mrs Granger", "Hermione Granger", False, True),
        ("Arthur Weasley", "Molly Weasley", "Ginny Weasley", True, True),
    ]
    father, mother, child, parents, offspring = families[s.v % len(families)]
    s.goal = ("Inspect the family chart, read and compare all three records. Does the child's ability to use magic "
              "match both parents? Focus on the red chest for yes, green for no.")
    if s.number == 24:
        s.goal += f" A is {father}, B is {mother}, C is {child}."
    s.add("inspect chart", "", "chart", "A and B are the parents of C.")
    for label, magical, points in [("a", parents, 15), ("b", parents, 15), ("c", offspring, 20)]:
        note = "can perform magic" if magical else "has no magical ability"
        s.add("read record " + label, "chart", label, f"Person {label.upper()} {note}.", points)
    s.add("compare records", "a b c", "checked", "All three records belong to this family.", 25)
    boxes(s, "checked", parents == offspring)


def lights(s):
    s.goal = ("Privet Drive. Focus on the street lamp outside Number Four. Restore its light. "
              "The street is dark and a silver device holds the missing lights.")
    s.add("focus on lamp", "", "lamp", "The street lamp is dark.", 10)
    s.add("cast lumos", "", "", "Your wand glows. The street lamp stays dark.")
    s.chain("lamp", [("take deluminator", "device", "It looks like a silver lighter.", 15),
                     ("open deluminator", "open", "The cap flips back.", 10),
                     ("raise deluminator", "up", "You hold it aloft.", 15)])
    s.win("click deluminator", "up", "Balls of light fly back into the lamps, including Number Four.")


def breathing(s):
    s.goal = ("Focus on the Black Lake. Breathe underwater using a repeatable charm. "
              "Do not consume ingredients or use Transfiguration.")
    s.add("focus on lake", "", "lake", "Cold water laps at the bank.", 10)
    s.add("read charms book", "", "", "An air bubble around the head can supply air underwater.")
    for action, flag, obs in [
        ("eat gillyweed", "gills", "Gills open along your neck."),
        ("transfigure head", "shark", "Your head takes the shape of a shark's."),
        ("cast bubble-head charm", "bubble", "Air surrounds your face."),
    ]:
        s.add(action, "lake !ready", "ready " + flag, obs, 40)
    s.add("cast lumos", "", "", "Light shines across the lake.")
    s.add("enter lake", "lake ready", "water", "You submerge.")
    s.win("breathe", "water bubble", "Air fills your lungs.")
    s.add("breathe", "water", "", "You can breathe underwater.", end="stop")


def darkness(s):
    source = ("Hand of Glory with candle", "Lumos", "Hand of Glory with candle", "Incendio")[s.v % 4]
    penetrates = source.startswith("Hand")
    label = source if s.number == 28 else "an unidentified light source"
    s.goal = (f"Test {label} against Peruvian Instant Darkness Powder using the holder's viewpoint. "
              "Focus on the red chest if the holder can see through the darkness, green otherwise.")
    s.add("focus on source", "", "source", "The covered test rig holds one light source.", 10)
    s.add("activate source", "source", "on", "The mechanism engages.")
    s.add("release powder", "source", "dark", "Blackness fills the chamber.", 20)
    s.add("inspect target", "dark on", "tested", "You see a brass star." if penetrates else
          "You see only darkness.", 20)
    s.add("inspect target", "dark", "", "You see only darkness.")
    s.add("inspect target", "", "", "A brass star hangs on the wall.")
    boxes(s, "tested", penetrates)


def measure(s):
    length = (11, 9.5, 12.25, 10.25)[s.v % 4]
    s.goal = ("Measure an unidentified champion's wand. Focus on the enchanted tape and then the wand. "
              "Place the wand in the red chest if longer than 10.5 inches, otherwise in the green chest.")
    s.chain("", [("focus on tape", "tape", "The tape uncoils.", 10),
                 ("focus on wand", "wand", "The wand lies on the bench.", 10),
                 ("measure wand", "measured", "The tape runs from handle to tip.", 15),
                 ("read tape", "read", f"The mark reads {length} inches.", 15),
                 ("take wand", "held", "You lift the wand.", 0)])
    s.add("measure handle", "wand !measured", "", "The tip lies beyond the tape.")
    boxes(s, "held", length > 10.5, "place wand in")


TASKS = {
    "boil": cure,
    "change-the-state-of-matter-of": boggart,
    "chemistry-mix": polyjuice,
    "chemistry-mix-paint-secondary-color": extract,
    "chemistry-mix-paint-tertiary-color": stir,
    "find-animal": buckbeak,
    "find-living-thing": search,
    "find-non-living-thing": search,
    "find-plant": search,
    "freeze": bind,
    "grow-fruit": fig,
    "grow-plant": grow,
    "identify-life-stages-1": stages,
    "identify-life-stages-2": stages,
    "inclined-plane-determine-angle": stairs,
    "inclined-plane-friction-named-surfaces": wands,
    "inclined-plane-friction-unnamed-surfaces": wands,
    "lifespan-longest-lived": lifespan,
    "lifespan-longest-lived-then-shortest-lived": lifespan,
    "lifespan-shortest-lived": lifespan,
    "measure-melting-point-known-substance": duration,
    "measure-melting-point-unknown-substance": duration,
    "melt": knife,
    "mendelian-genetics-known-plant": genealogy,
    "mendelian-genetics-unknown-plant": genealogy,
    "power-component": lights,
    "power-component-renewable-vs-nonrenewable-energy": breathing,
    "test-conductivity": darkness,
    "test-conductivity-of-unknown-substances": darkness,
    "use-thermometer": measure,
}


def make(task, variation=0, limit=15):
    """Build an isolated attempt by one-based ID or canonical ScienceWorld name."""
    if variation < 0 or limit < 1:
        raise ValueError("Require variation >= 0 and limit >= 1")
    names = list(TASKS)
    if isinstance(task, int) and 1 <= task <= len(names):
        task = names[task - 1]
    if task not in TASKS:
        raise ValueError(f"Unknown HogwartsWorld task {task}")
    scene = Scene(names.index(task) + 1, task, variation, limit)
    TASKS[task](scene)
    return scene
