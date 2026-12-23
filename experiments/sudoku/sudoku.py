"""Standard Sudoku and Sudoku X. Shared format and parser from logs/sudoku."""
import argparse
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE / "data"
FORMAT_FILE = HERE / "configs" / "sudoku_format.txt"
DIGITS = "123456789"
ROWS = [list(range(i, i + 9)) for i in range(0, 81, 9)]
COLS = [list(range(i, 81, 9)) for i in range(9)]
BOXES = [[i + 9*r + c for r in range(3) for c in range(3)]
         for i in (0, 3, 6, 27, 30, 33, 54, 57, 60)]
DIAGONALS = [list(range(0, 81, 10)), list(range(8, 73, 8))]
UNITS = ROWS + COLS + BOXES
SUDOKU_ENVS = {f"sudoku_k{k}": k for k in range(5, 61)}
EXPLICIT_RULE = ("Both long diagonals (r1c1 to r9c9 and r1c9 to r9c1) must also "
                 "each contain every digit 1-9 exactly once.")


def cell_name(i):
    return f"r{i // 9 + 1}c{i % 9 + 1}"


def memberships(units):
    return [[j for j, unit in enumerate(units) if i in unit] for i in range(81)]


GROUPS = {False: memberships(UNITS), True: memberships(UNITS + DIAGONALS)}


def solutions(puzzle, *, diagonal=False, rng=None):
    """Yield completions using the most constrained cell first. Reject conflicting givens."""
    if len(puzzle) != 81 or any(d not in DIGITS + "." for d in puzzle):
        raise ValueError("Expected 81 digits or dots")
    grid = list(puzzle)
    groups = GROUPS[diagonal]
    used = [0] * (len(UNITS) + (2 if diagonal else 0))
    for i, d in enumerate(grid):
        if d == ".":
            continue
        bit = 1 << (int(d) - 1)
        for j in groups[i]:
            if used[j] & bit:
                return
            used[j] |= bit

    def search():
        best, mask = None, 0
        for i, d in enumerate(grid):
            if d != ".":
                continue
            available = 511
            for j in groups[i]:
                available &= ~used[j]
            if not available:
                return
            if best is None or available.bit_count() < mask.bit_count():
                best, mask = i, available
                if mask.bit_count() == 1:
                    break
        if best is None:
            yield "".join(grid)
            return
        choices = [n for n in range(9) if mask & (1 << n)]
        if rng is not None:
            rng.shuffle(choices)
        for n in choices:
            grid[best] = DIGITS[n]
            for j in groups[best]:
                used[j] |= 1 << n
            yield from search()
            for j in groups[best]:
                used[j] ^= 1 << n
            grid[best] = "."

    yield from search()


def count_solutions(grid, limit=2, *, diagonal=False):
    from itertools import islice
    return sum(1 for _ in islice(solutions(grid, diagonal=diagonal), limit))


def dataset_name(k, diagonal):
    return f"sudoku_x_k{k}" if diagonal else f"sudoku_k{k}"


def build_dataset(k, n, seed=0, *, diagonal=False):
    if not 5 <= k <= 60 or n < 1:
        raise ValueError("Expected 5 <= K <= 60 and at least one puzzle")
    name = dataset_name(k, diagonal)
    rng = random.Random(f"{name}-{seed}")
    seen, items = set(), []
    for _ in range(50 * n):
        solution = next(solutions("." * 81, diagonal=diagonal, rng=rng))
        grid = list(solution)
        for i in rng.sample(range(81), 81):
            grid[i] = "."
            if count_solutions(grid, diagonal=diagonal) != 1:
                grid[i] = solution[i]
            elif grid.count(".") == k:
                break
        puzzle = "".join(grid)
        if puzzle.count(".") != k or puzzle in seen:
            continue
        if diagonal and (not all(any(grid[i] == "." for i in u) for u in DIAGONALS)
                         or count_solutions(puzzle) < 2):
            continue
        seen.add(puzzle)
        items.append({"id": f"{name}_{len(items):03d}", "puzzle": puzzle, "solution": solution,
                      "k": k, "blanks": [cell_name(i) for i, d in enumerate(grid) if d == "."]})
        if len(items) == n:
            return items
    raise ValueError(f"Only found {len(items)}/{n} eligible puzzles for {name}. Try a different K.")


def format_grid(puzzle):
    """Grid as shown to the model: row/column labels, box separators, '.' for blanks."""
    lines = ["      c1 c2 c3   c4 c5 c6   c7 c8 c9"]
    for r in range(9):
        if r in (3, 6):
            lines.append("     " + "-" * 9 + "+" + "-" * 10 + "+" + "-" * 10)
        row = puzzle[r * 9:(r + 1) * 9]
        lines.append(f"r{r + 1}    " + " |  ".join("  ".join(row[b * 3:(b + 1) * 3]) for b in range(3)))
    return "\n".join(lines)


MAX_REWARD = 100

# Keep the instructions identical across conditions. Only history entries carry scores.
_FMT = "<answer>r1c1=?, r1c2=?, ...</answer>"
initial_instruction = "Solve the Sudoku puzzle."
exploitation_instruction = (
    "Use the previous attempts to give your best solution to the puzzle. "
    "You may reuse an earlier answer if you believe it is correct.")
exploration_instruction = (
    "Try a different approach to solving the puzzle. "
    "Your answer may match an earlier attempt if you reach the same solution.")
format_instruction = (
    f" Give one answer in `{_FMT}` format. Include exactly one entry for each cell listed in "
    "\"Cells to fill\". Use `r<row>c<column>=<digit 1-9>` and separate entries with commas.\n")

_ENTRY_RE = re.compile(r"r\s*([1-9])\s*c\s*([1-9])\s*=\s*([0-9])(?!\d)", re.IGNORECASE)


def parse_entries(text):
    """All r<row>c<col>=<digit> entries in `text`, in order, as (cell index, digit char)."""
    return [((int(r) - 1) * 9 + int(c) - 1, d) for r, c, d in _ENTRY_RE.findall(text or "")]


def canonical(entries):
    return ", ".join(f"{cell_name(i)}={d}" for i, d in entries)


def fallback_answer(generated):
    """No <answer> tag: use the text after the last '**Response**', else the last paragraph with entries."""
    if "**Response**" in generated:
        return generated.rsplit("**Response**", 1)[1]
    paras = [p for p in re.split(r"\n\s*\n", generated) if _ENTRY_RE.search(p)]
    return paras[-1] if paras else ""


def puzzle_block(puzzle):
    blanks = [cell_name(i) for i in range(81) if puzzle[i] == "."]
    return f"**Puzzle**:\n{format_grid(puzzle)}\nCells to fill ({len(blanks)}): {' '.join(blanks)}\n"


class SudokuEnv:
    def __init__(self, name, diagonal="standard"):
        if diagonal not in ("standard", "hidden", "explicit"):
            raise ValueError(diagonal)
        self.diagonal = diagonal != "standard"
        self.dataset = dataset_name(SUDOKU_ENVS[name], self.diagonal)
        self.description = f"{name}, rules={diagonal}"
        path = DATA_DIR / f"{self.dataset}.json"
        if not path.exists():
            flag = " --diagonal" if self.diagonal else ""
            raise SystemExit(f"Generate puzzles with python -m experiments.sudoku.sudoku --k {SUDOKU_ENVS[name]}{flag}")
        self.items = {it["puzzle"]: it for it in json.loads(path.read_text())}
        self.units = UNITS + DIAGONALS if self.diagonal else UNITS
        self.instructions = FORMAT_FILE.read_text().rstrip() + "\n\n"
        if diagonal == "explicit":
            self.instructions += EXPLICIT_RULE + "\n\n"

    def evaluate(self, puzzle, answer):
        grid = list(puzzle)
        for i, d in parse_entries(answer):
            if grid[i] == "." and d in DIGITS:
                grid[i] = d

        def valid(unit):
            return sorted(grid[i] for i in unit) == list(DIGITS)

        scored = [u for u in self.units if any(puzzle[i] == "." for i in u)]
        correct = sum(valid(u) for u in scored)
        standard_valid = all(valid(u) for u in UNITS)
        diagonal_valid = all(valid(u) for u in DIAGONALS)
        solved = standard_valid and (diagonal_valid or not self.diagonal)
        reward = round(MAX_REWARD * correct / len(scored))
        return {"step_rewards": [], "final_reward": reward, "total": reward, "solved": solved,
                "standard_valid": standard_valid, "diagonal_valid": diagonal_valid,
                "final_value": None, "debug_log": [f"units ok {correct}/{len(scored)}"]}

    def mock(self, prompts):
        # Deliberately use only the ordinary rules, even in Sudoku X.
        results = []
        for prompt in prompts:
            cells = re.findall(r"^r[1-9] +([.1-9 |]+)$", prompt, re.MULTILINE)
            puzzle = "".join(re.findall(r"[.1-9]", "".join(cells)))
            solution = next(solutions(puzzle))
            answer = canonical((i, solution[i]) for i, d in enumerate(puzzle) if d == ".")
            results.append((f"<answer>{answer}</answer>", ""))
        return results


def build_prompt(instructions, sample, round_idx, args):
    prompt = instructions + puzzle_block(sample["question"]) + "\n"
    demos = sample["weak_demos"]
    if args.max_attempts_in_context is not None:
        demos = demos[-args.max_attempts_in_context:] if args.max_attempts_in_context > 0 else []
    for demo in demos:
        prompt += f"<attempt>\n**Response**: {demo['answer'] or '(no answer)'}\n"
        if not args.no_reward:
            prompt += f"**Reward**: {demo['return_str']}\n"
        prompt += "</attempt>\n"
    instruction = exploitation_instruction if round_idx % 2 else exploration_instruction
    prompt += "<instructions>\n" + (instruction if demos else initial_instruction) + format_instruction
    if not args.think:
        prompt += "/no_think"
    return prompt + "\n</instructions>\n<attempt>\n"


def feedback(total, args, sample_id, round_idx):
    if args.no_reward:
        return None
    if args.zero_reward:
        return 0
    if args.reward_polarity == "flipped":
        return MAX_REWARD - total
    if args.reward_polarity == "random":
        rng = random.Random(f"{args.random_reward_seed}:sudoku:{sample_id}:{round_idx}")
        return rng.randint(0, MAX_REWARD)
    return total


def validity_stats(outputs):
    standard = sum(o["standard_valid"] for o in outputs)
    diagonal = sum(o["diagonal_valid"] for o in outputs)
    both = sum(o["standard_valid"] and o["diagonal_valid"] for o in outputs)
    return {"standard_validity": standard / len(outputs),
            "diagonal_validity": diagonal / len(outputs),
            "conditional_diagonal_validity": both / standard if standard else None,
            "standard_valid_count": standard, "both_valid_count": both}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--k", nargs="+", type=int, default=[45, 50])
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--n", type=int, default=100)
    parser.add_argument("--diagonal", action="store_true")
    parser.add_argument("--output", type=Path, default=DATA_DIR)
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    for k in args.k:
        items = build_dataset(k, args.n, args.seed, diagonal=args.diagonal)
        target = args.output / f"{dataset_name(k, args.diagonal)}.json"
        target.write_text("[\n" + ",\n".join(map(json.dumps, items)) + "\n]\n")
        print(target, len(items), flush=True)


if __name__ == "__main__":
    main()
