"""Tests for star_patterns. Run with:  python -m unittest -v"""
import contextlib
import io
import unittest
from pathlib import Path

import build_readme
import star_patterns as sp
from star_patterns import PATTERNS

SIZE_LIMITED = {"sierpinski_carpet": 5, "cantor_set": 6}
TWO_SIZE = {"hollow_rectangle", "solid_rectangle"}


def sizes_for(name):
    return range(1, SIZE_LIMITED.get(name, 12) + 1) if name in SIZE_LIMITED else range(1, 13)


def call(name, n, **kw):
    fn = PATTERNS[name]
    return fn(n, n + 3, **kw) if name in TWO_SIZE else fn(n, **kw)


def run_cli(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = sp.main(list(argv))
        except SystemExit as exc:  # argparse exits on bad arguments
            code = exc.code
    return code, out.getvalue(), err.getvalue()


def pad(text):
    lines = text.split("\n")
    width = max(len(line) for line in lines)
    return [line.ljust(width) for line in lines]


class SweepTests(unittest.TestCase):
    def test_every_pattern_is_clean_at_every_size(self):
        for name in PATTERNS:
            for n in sizes_for(name):
                with self.subTest(pattern=name, n=n):
                    out = call(name, n)
                    self.assertIsInstance(out, str)
                    self.assertTrue(out.strip(), "output is empty")
                    self.assertFalse(out.startswith("\n"), "leading blank row")
                    self.assertFalse(out.endswith("\n"), "trailing newline or blank row")
                    for line in out.split("\n"):
                        self.assertEqual(line, line.rstrip(), "trailing whitespace")
                        self.assertNotIn("\t", line)

    def test_default_demo_args_work(self):
        for name, fn in PATTERNS.items():
            with self.subTest(pattern=name):
                fn(*sp.DEMO_ARGS.get(name, (5,)))

    def test_registry_covers_every_public_function(self):
        public = {
            name
            for name, obj in vars(sp).items()
            if callable(obj)
            and getattr(obj, "__module__", None) == "star_patterns"
            and not name.startswith("_")
            and name not in {"main", "takes_char"}
        }
        self.assertEqual(public, set(PATTERNS))
        listed = [n for names in sp.CATEGORIES.values() for n in names]
        self.assertEqual(len(listed), len(set(listed)), "a pattern is listed twice")

    def test_every_pattern_has_a_docstring_and_readme_entry(self):
        self.assertEqual(set(build_readme.META), set(PATTERNS))
        for name, fn in PATTERNS.items():
            self.assertTrue(fn.__doc__ and fn.__doc__.strip(), f"{name} has no docstring")


class GoldenTests(unittest.TestCase):
    def test_exact_outputs(self):
        cases = {
            ("pyramid", 3): "  *\n ***\n*****",
            ("inverted_pyramid", 3): "*****\n ***\n  *",
            ("diamond", 3): "  *\n ***\n*****\n ***\n  *",
            ("hollow_diamond", 3): "  *\n * *\n*   *\n * *\n  *",
            ("hollow_right_triangle", 5): "*\n**\n* *\n*  *\n*****",
            ("hollow_inverted_right_triangle", 5): "*****\n*  *\n* *\n**\n*",
            ("hollow_square", 4): "****\n*  *\n*  *\n****",
            ("x_pattern", 3): "* *\n *\n* *",
            ("plus", 3): " *\n***\n *",
            ("letter_k", 5): "*  *\n* *\n*\n* *\n*  *",
            ("floyd_triangle", 4): " 1\n 2  3\n 4  5  6\n 7  8  9 10",
            ("pascal_triangle", 4): "   1\n  1 1\n 1 2 1\n1 3 3 1",
            ("alphabet_diamond", 3): "  A\n B B\nC   C\n B B\n  A",
            ("sierpinski", 4): "   *\n  * *\n *   *\n* * * *",
            ("number_spiral", 3): "1 2 3\n8 9 4\n7 6 5",
            ("sierpinski_carpet", 1): "***\n* *\n***",
            ("cantor_set", 3): "*********\n***   ***\n* *   * *",
        }
        for (name, n), expected in cases.items():
            with self.subTest(pattern=name, n=n):
                self.assertEqual(PATTERNS[name](n), expected)


class PropertyTests(unittest.TestCase):
    def test_top_bottom_symmetry(self):
        names = [
            "diamond", "hollow_diamond", "hourglass", "hollow_hourglass", "hexagon",
            "hollow_hexagon", "butterfly", "hollow_butterfly", "right_pascal",
            "left_pascal", "hollow_right_pascal", "hollow_left_pascal", "plus",
            "x_pattern", "asterisk", "window", "letter_h", "letter_k", "concentric_squares",
            "concentric_diamonds", "number_diamond", "alphabet_diamond", "square_with_diagonals",
        ]
        for name in names:
            for n in range(1, 10):
                with self.subTest(pattern=name, n=n):
                    lines = call(name, n).split("\n")
                    self.assertEqual(lines, lines[::-1])

    def test_left_right_symmetry_for_odd_sizes(self):
        names = [
            "pyramid", "inverted_pyramid", "hollow_pyramid", "hollow_inverted_pyramid",
            "diamond", "hollow_diamond", "hourglass", "hollow_hourglass", "hexagon",
            "hollow_hexagon", "trapezoid", "inverted_trapezoid", "hollow_trapezoid",
            "x_pattern", "plus", "asterisk", "window", "letter_a", "letter_h", "letter_i",
            "letter_t", "letter_u", "letter_m", "letter_w", "letter_y", "checkerboard",
            "grid_lattice", "concentric_squares", "concentric_diamonds", "christmas_tree",
            "number_palindrome_pyramid", "number_diamond", "alphabet_pyramid",
            "alphabet_diamond", "square_with_diagonals", "butterfly", "hollow_butterfly",
            "circle", "solid_circle", "twin_pyramids",
        ]
        for name in names:
            for n in (1, 3, 5, 7, 9):
                with self.subTest(pattern=name, n=n):
                    rows = pad(call(name, n))
                    self.assertEqual(rows, [row[::-1] for row in rows])

    def test_character_counts(self):
        for n in range(1, 13):
            with self.subTest(n=n):
                count = lambda name, *a: PATTERNS[name](*a).count("*")
                self.assertEqual(count("right_triangle", n), n * (n + 1) // 2)
                self.assertEqual(count("pyramid", n), n * n)
                self.assertEqual(count("diamond", n), n * n + (n - 1) ** 2)
                self.assertEqual(count("solid_square", n), n * n)
                self.assertEqual(count("checkerboard", n), (n * n + 1) // 2)
                self.assertEqual(count("sierpinski", n), sum(2 ** bin(i).count("1") for i in range(n)))
                if n >= 2:
                    self.assertEqual(count("hollow_square", n), 4 * n - 4)
                    self.assertEqual(count("hollow_rectangle", n, n + 3), 2 * (n + n + 3) - 4)
        for k in range(1, 5):
            self.assertEqual(sp.sierpinski(2 ** k).count("*"), 3 ** k)
        for k in range(1, 6):
            self.assertEqual(sp.sierpinski_carpet(k).count("*"), 8 ** k)

    def test_rectangles_and_squares_have_the_requested_shape(self):
        for rows in range(1, 7):
            for cols in range(1, 9):
                lines = sp.hollow_rectangle(rows, cols).split("\n")
                self.assertEqual(len(lines), rows)
                self.assertTrue(all(len(line) == cols for line in lines))

    def test_number_patterns(self):
        for n in range(1, 11):
            with self.subTest(n=n):
                cells = [int(x) for x in sp.number_spiral(n).split()]
                self.assertEqual(sorted(cells), list(range(1, n * n + 1)))
                table = [[int(x) for x in row.split()] for row in sp.multiplication_table(n).split("\n")]
                self.assertEqual(table[-1][-1], n * n)
                square = [[int(x) for x in row.split()] for row in sp.latin_square(n).split("\n")]
                for row in square:
                    self.assertEqual(sorted(row), list(range(1, n + 1)))
                for col in zip(*square):
                    self.assertEqual(sorted(col), list(range(1, n + 1)))
                floyd = [int(x) for x in sp.floyd_triangle(n).split()]
                self.assertEqual(floyd, list(range(1, n * (n + 1) // 2 + 1)))
                for i, row in enumerate(sp.pascal_triangle(n).split("\n")):
                    self.assertEqual(sum(int(x) for x in row.split()), 2 ** i)
        fib = [int(x) for x in sp.fibonacci_triangle(4).split()]
        self.assertEqual(fib[:8], [1, 1, 2, 3, 5, 8, 13, 21])

    def test_alphabet_wraps_after_z(self):
        last = sp.alphabet_triangle(30).split("\n")[-1]
        self.assertEqual(len(last), 30)
        self.assertEqual(last[26:], "ABCD")


class CharTests(unittest.TestCase):
    def test_char_replaces_star(self):
        for name, fn in PATTERNS.items():
            if not sp.takes_char(name):
                continue
            for n in (3, 5):
                with self.subTest(pattern=name, n=n):
                    self.assertEqual(call(name, n, char="#"), call(name, n).replace("*", "#"))

    def test_patterns_without_char_reject_it(self):
        for name, fn in PATTERNS.items():
            if sp.takes_char(name):
                continue
            with self.subTest(pattern=name):
                with self.assertRaises(TypeError):
                    fn(3, char="#")


class ValidationTests(unittest.TestCase):
    def test_bad_sizes(self):
        for name, fn in PATTERNS.items():
            for bad, exc in [(0, ValueError), (-3, ValueError), ("5", TypeError),
                             (2.0, TypeError), (True, TypeError), (None, TypeError)]:
                with self.subTest(pattern=name, value=bad):
                    with self.assertRaises(exc):
                        fn(bad)

    def test_too_large(self):
        with self.assertRaises(ValueError):
            sp.pyramid(sp.MAX_SIZE + 1)
        sp.pyramid(sp.MAX_SIZE)  # the limit itself is allowed

    def test_pattern_specific_limits(self):
        limits = {"alphabet_diamond": 26, "fibonacci_triangle": 30, "pascal_triangle": 40,
                  "multiplication_table": 50, "number_spiral": 100, "heart": 100,
                  "hollow_heart": 100, "sierpinski_carpet": 5, "cantor_set": 6}
        for name, limit in limits.items():
            with self.subTest(pattern=name):
                PATTERNS[name](limit)
                with self.assertRaises(ValueError):
                    PATTERNS[name](limit + 1)

    def test_bad_chars(self):
        for bad in ["", "ab", " ", "\t", "\n", 5, None]:
            with self.subTest(char=bad):
                with self.assertRaises(ValueError):
                    sp.pyramid(3, char=bad)

    def test_second_size_is_validated(self):
        with self.assertRaises(ValueError):
            sp.hollow_rectangle(3, 0)
        with self.assertRaises(ValueError):
            sp.zigzag(5, height=1)

    def test_even_sizes_round_up_where_documented(self):
        for name, fn in PATTERNS.items():
            if "rounds up" in (fn.__doc__ or ""):
                with self.subTest(pattern=name):
                    self.assertEqual(fn(4), fn(5))


class CliTests(unittest.TestCase):
    def test_draws_a_pattern(self):
        code, out, _ = run_cli("pyramid", "3")
        self.assertEqual((code, out), (0, "  *\n ***\n*****\n"))

    def test_custom_char_and_two_sizes(self):
        self.assertEqual(run_cli("pyramid", "2", "-c", "#")[1], " #\n###\n")
        self.assertEqual(run_cli("hollow_rectangle", "3", "5")[1], "*****\n*   *\n*****\n")

    def test_no_size_uses_demo(self):
        self.assertEqual(run_cli("pyramid")[1].count("\n"), 5)

    def test_list_and_all(self):
        code, out, _ = run_cli("--list")
        self.assertEqual(code, 0)
        for name in PATTERNS:
            self.assertIn(name, out)
        code, out, _ = run_cli("--all")
        self.assertEqual(code, 0)
        for name in PATTERNS:
            self.assertIn(f"== {name} ==", out)

    def test_errors_return_2(self):
        self.assertEqual(run_cli()[0], 2)
        code, _, err = run_cli("pyrmid")
        self.assertEqual(code, 2)
        self.assertIn("pyramid", err)
        code, _, err = run_cli("pyramid", "0")
        self.assertEqual(code, 2)
        self.assertIn("at least 1", err)
        self.assertEqual(run_cli("floyd_triangle", "3", "-c", "#")[0], 2)
        self.assertEqual(run_cli("pyramid", "abc")[0], 2)

    def test_width_warning(self):
        code, out, err = run_cli("circle", "60")
        self.assertEqual(code, 0)
        self.assertIn("Warning", err)


class ReadmeTests(unittest.TestCase):
    def test_readme_is_up_to_date(self):
        path = Path(build_readme.README)
        self.assertTrue(path.exists(), "README.md is missing; run python build_readme.py")
        self.assertEqual(
            path.read_text(encoding="utf-8"),
            build_readme.render(),
            "README.md is out of date; run python build_readme.py",
        )


if __name__ == "__main__":
    unittest.main()
