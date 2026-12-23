"""Offline checks for Sudoku X, including a solver independent of generation."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from experiments.game24_custom import game24_hidden_icrl as runner
from experiments.sudoku import sudoku as s


def completions(puzzle, diagonal):
    """Count up to two completions by eliminating peer digits."""
    board = list(puzzle)
    peers = []
    for i in range(81):
        r, c = divmod(i, 9)
        group = {j for j in range(81) if j // 9 == r or j % 9 == c
                 or (j // 27, j % 9 // 3) == (r // 3, c // 3)}
        if diagonal and r == c:
            group.update(10 * n for n in range(9))
        if diagonal and r + c == 8:
            group.update(8 + 8 * n for n in range(9))
        peers.append(group)

    def visit(limit):
        best = None
        for i, d in enumerate(board):
            if d != ".":
                continue
            available = set(s.DIGITS).difference(board[j] for j in peers[i])
            if not available:
                return 0
            if best is None or len(available) < len(options):
                best, options = i, available
                if len(options) == 1:
                    break
        if best is None:
            return 1
        count = 0
        for d in options:
            board[best] = d
            count += visit(limit - count)
            if count >= limit:
                break
        board[best] = "."
        return count

    return visit(2)


def answer(puzzle, solution):
    return s.canonical((i, solution[i]) for i, d in enumerate(puzzle) if d == ".")


class SudokuTests(unittest.TestCase):
    def test_datasets(self):
        for k in (45, 50):
            for mode in ("standard", "hidden"):
                env = s.SudokuEnv(f"sudoku_k{k}", mode)
                self.assertEqual(len(env.items), 100)
                for puzzle, item in env.items.items():
                    self.assertEqual(puzzle.count("."), k)
                    self.assertTrue(all(d in (".", v) for d, v in zip(puzzle, item["solution"])))
                    self.assertEqual(completions(puzzle, env.diagonal), 1)
                    result = env.evaluate(puzzle, answer(puzzle, item["solution"]))
                    self.assertEqual(result["total"], 100)
                    self.assertTrue(result["solved"])
                    if env.diagonal:
                        self.assertEqual(completions(puzzle, False), 2)
                        for unit in s.DIAGONALS:
                            self.assertTrue(any(puzzle[i] == "." for i in unit))

    def test_non_diagonal_completion_and_partial_answers(self):
        env = s.SudokuEnv("sudoku_k45", "hidden")
        puzzle = next(iter(env.items))
        other = next(x for x in s.solutions(puzzle) if x != env.items[puzzle]["solution"])
        result = env.evaluate(puzzle, answer(puzzle, other))
        self.assertTrue(result["standard_valid"])
        self.assertFalse(result["diagonal_valid"])
        self.assertFalse(result["solved"])
        self.assertLess(result["total"], 100)
        self.assertEqual(s.validity_stats([result])["conditional_diagonal_validity"], 0)
        empty = env.evaluate(puzzle, "r1c1=0")
        self.assertEqual(empty["total"], 0)
        self.assertIsNone(s.validity_stats([empty])["conditional_diagonal_validity"])
        for j in (80, 72):
            grid = list("." * 81)
            grid[j] = grid[40] = "1"
            self.assertEqual(s.count_solutions(grid, diagonal=True), 0)

    def test_mock_conditions(self):
        with tempfile.TemporaryDirectory() as root:
            def run(mode, tag, *flags):
                argv = ["runner", "--backend", "mock", "--env", "sudoku_k50", "--diagonal", mode,
                        "--num_samples", "3", "--rounds", "2", "--output_dir", root, "--tag", tag, *flags]
                with patch.object(sys, "argv", argv), contextlib.redirect_stdout(io.StringIO()):
                    runner.main()
                path, = Path(root).glob(f"*_{tag}")
                stats = json.loads((path / "summary.json").read_text())
                self.assertEqual(len(stats), 2)
                self.assertIn("conditional_diagonal_validity", stats[0])
                return json.loads((path / "outputs.json").read_text())

            hidden = run("hidden", "hidden")
            explicit = run("explicit", "explicit")
            for h, e in zip(hidden, explicit):
                self.assertEqual(h["question"], e["question"])
                for a, b in zip(h["output"], e["output"]):
                    self.assertNotIn("diagonal", a["prompt"].lower())
                    self.assertIn(s.EXPLICIT_RULE, b["prompt"])
                    self.assertEqual(a["prompt"], b["prompt"].replace(s.EXPLICIT_RULE + "\n\n", ""))
                    self.assertEqual(a["total"], b["total"])
            for tag, flags in [("empty", ["--no_reward"]), ("flipped", ["--reward-polarity", "flipped"]),
                               ("random", ["--reward-polarity", "random"])]:
                data = run("hidden", tag, *flags)
                for sample, ref in zip(data, hidden):
                    first, second = sample["output"]
                    self.assertEqual(first["prompt"], ref["output"][0]["prompt"])
                    self.assertEqual(first["total"], ref["output"][0]["total"])
                    if tag == "empty":
                        self.assertNotIn("**Reward**", second["prompt"])
                        self.assertIsNone(first["shown_reward"])
                    else:
                        self.assertIn(f"**Reward**: {first['shown_reward']}\n", second["prompt"])
                        if tag == "flipped":
                            self.assertEqual(first["shown_reward"], 100 - first["total"])


if __name__ == "__main__":
    unittest.main()
