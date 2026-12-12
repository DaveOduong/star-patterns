"""Regenerate README.md from star_patterns.py.

    python build_readme.py

Every output in the README is produced by running the code, so the docs cannot drift
from the implementation. Each pattern's explanation lives in META below.
"""
from __future__ import annotations

import inspect
from pathlib import Path

import star_patterns as sp

README = Path(__file__).with_name("README.md")

# name -> (how it works, optional label for the demo size)
META: dict[str, tuple[str, str | None]] = {
    # ---- Triangles
    "right_triangle": ("Row `i` is `i` characters. Nothing needs padding because the shape hugs the left edge.", None),
    "inverted_right_triangle": ("Same rows as `right_triangle`, but the loop counts down with `range(n, 0, -1)`.", None),
    "mirrored_right_triangle": ("Pad each row with `n - i` spaces before its `i` characters, so every row is `n` wide and the shape hugs the right edge.", None),
    "inverted_mirrored_right_triangle": ("The mirrored triangle with the loop reversed. Padding is still `n - i`, so the right edge stays flat while the rows shrink.", None),
    "hollow_right_triangle": ("Hollow shapes follow one rule: the first and last rows are solid, and every row between is `char + gap + char`. Here the gap is `i - 2` spaces, which is 0 on row 2, so that row is `**`. The shared helper `_hollow_row` produces each row.", None),
    "hollow_inverted_right_triangle": ("The same `_hollow_row` helper run from `n` down to 1. The top row (`i == n`) and the tip (`i == 1`) are the solid ones.", None),
    "hollow_mirrored_right_triangle": ("`_hollow_row` plus `n - i` leading spaces, which pushes the outline against the right edge.", None),
    "hollow_inverted_mirrored_right_triangle": ("The previous pattern with the rows in reverse order.", None),
    # ---- Pyramids, diamonds, centered shapes
    "pyramid": ("Row `i` has `2i - 1` characters (1, 3, 5, ...) and `n - i` leading spaces to center them. Many patterns below reuse this formula.", None),
    "inverted_pyramid": ("Row `i` has `i - 1` leading spaces (the indent grows) and `2(n - i) + 1` characters (the width shrinks).", None),
    "hollow_pyramid": ("Row 1 is a single character and the last row is solid (`2n - 1` wide). Rows in between are `char + (2i - 3) spaces + char`, because a centered row of width `2i - 1` has an interior two narrower than its width.", None),
    "hollow_inverted_pyramid": ("The hollow pyramid upside down: a solid top row, a one-character tip, and `char + gap + char` rows between.", None),
    "diamond": ("A pyramid on top, then the same pyramid without its widest row, flipped, underneath. The bottom half uses `range(1, n)` so the widest row isn't printed twice.", None),
    "hollow_diamond": ("Loops over the row sizes `1..n` and then `n-1..1`, so each size appears once going down and once coming back. Size 1 is a single character; every other row is `char + gap + char`.", None),
    "hourglass": ("An inverted pyramid on top. The bottom half is a pyramid starting at row 2, so the single-character tip isn't printed twice.", None),
    "hollow_hourglass": ("Reuses `hollow_inverted_pyramid` for the top and `hollow_pyramid` for the bottom, dropping the bottom's first row (the tip) because the top already ends with it.", None),
    "hexagon": ("A trapezoid that grows by 2 each row (`n + 2i` characters, `n - 1 - i` padding) followed by itself reversed. `top[-2::-1]` walks back up from the second-to-last row so the widest row isn't repeated.", None),
    "hollow_hexagon": ("The hexagon with only its edges drawn: the top row is solid and every wider row is `char + gap + char`. Mirroring with `top[-2::-1]` makes the bottom edge solid too.", None),
    "trapezoid": ("The top half of the hexagon: widths `n, n + 2, n + 4, ...` with `n - 1 - i` spaces of padding keeping it centered.", None),
    "inverted_trapezoid": ("Widths start at `3n - 2` and shrink by 2 while the indent grows by 1 per row, so the slanted sides mirror `trapezoid`.", None),
    "hollow_trapezoid": ("A trapezoid where the top and bottom rows are solid and rows between are `char + gap + char`.", None),
    "right_pascal": ("A growing triangle followed by a shrinking one, both left-aligned. Tutorials often call this \"Pascal\" because of its shape, not because it contains numbers.", None),
    "left_pascal": ("The same half diamond, right-aligned with `n - i` padding.", None),
    "hollow_right_pascal": ("Top half from `hollow_right_triangle`, bottom half from `hollow_inverted_right_triangle` minus its first row, so the widest row appears only once.", None),
    "hollow_left_pascal": ("The right-aligned versions of the same two halves, again skipping the duplicated widest row.", None),
    "rhombus": ("Every row is exactly `n` characters. Only the leading padding (`n - i`) changes, shifting each row one space left.", None),
    "hollow_rhombus": ("A rhombus with the hollow rule: solid first and last rows, and `n - 2` spaces between the edge characters on the rows in between.", None),
    "christmas_tree": ("A normal pyramid followed by two trunk rows: a single character at the center column (`n - 1` spaces in).", None),
    "layered_tree": ("Tier `t` is a short pyramid with `t + 2` rows, centered inside the width of the biggest tier. Stacking tiers, each starting narrow again, gives the layered look, and two trunk rows finish it.", "n = 3 tiers"),
    "twin_pyramids": ("Builds each pyramid row at full width with `ljust`, then prints the row twice with a space between.", None),
    "house": ("A hollow pyramid for the roof (its solid base doubles as the eaves), then `n - 1` rows of walls (`char + gap + char`) ending in a solid floor.", None),
    # ---- Squares, rectangles, grids
    "solid_square": ("`n` rows of `n` characters.", None),
    "hollow_square": ("A square is a rectangle with equal sides, so this simply calls `hollow_rectangle(n, n)`.", None),
    "solid_rectangle": ("`rows` rows of `cols` characters. `cols` defaults to `rows`.", "rows = 3, cols = 9"),
    "hollow_rectangle": ("Uses the grid helper: a cell is drawn if it is in the first or last row or the first or last column. This also handles one-row and one-column rectangles, which the star-gap-star rule would draw too wide.", "rows = 4, cols = 9"),
    "checkerboard": ("A cell is drawn when `row + col` is even. This parity trick is the standard way to make any alternating grid.", None),
    "concentric_squares": ("A cell's distance from the nearest edge is `min(r, c, n-1-r, n-1-c)`. Drawing the cells where that distance is even gives nested square rings.", None),
    "square_with_diagonals": ("The outline plus both diagonals: a cell is drawn when it is on an edge, on the main diagonal (`r == c`) or on the anti-diagonal (`r + c == n - 1`).", None),
    "window": ("The outline plus the middle row and middle column. Even `n` is rounded up to odd so there is a true center.", None),
    "grid_lattice": ("A cell is drawn when its row or its column is even, leaving a regular grid of one-cell holes.", None),
    "horizontal_stripes": ("Draws every row whose index is even; the other rows stay blank.", None),
    "vertical_stripes": ("Draws every column whose index is even.", None),
    "diagonal_stripes": ("A cell is drawn when `(row + col) % 3 == 0`, which makes parallel diagonals three cells apart. Change the 3 to change the spacing.", None),
    # ---- Shapes and symbols
    "butterfly": ("Each row is `i` characters, `2(n - i)` spaces and `i` characters again. Sizes run `1..n` then `n..1`, so the two middle rows are identical.", None),
    "hollow_butterfly": ("Builds the left wing from `hollow_right_triangle`, mirrors each row with `[::-1]` and joins the halves with `ljust` and `rjust`. The bottom half is the top reversed.", None),
    "plus": ("The middle row is solid and every other row has one character in the middle column. Even `n` is rounded up so the cross has a true center.", None),
    "x_pattern": ("A cell is drawn when it is on the main diagonal (`r == c`) or the anti-diagonal (`r + c == n - 1`).", None),
    "asterisk": ("The union of the plus and the X: middle row, middle column and both diagonals. Even `n` is rounded up to odd.", None),
    "arrow": ("A small pyramid for the head (`mid + 1` rows) followed by shaft rows with a single character in the middle column. Even `n` is rounded up to odd.", None),
    "down_arrow": ("The upward arrow with its rows reversed.", None),
    "chevron_right": ("Row `r` is indented by `mid - |r - mid|`: 0 at the top, growing to `mid` at the center, then shrinking again, which draws a `>`.", None),
    "chevron_left": ("The mirror of `chevron_right`: the indent is `|r - mid|`, largest at the ends and 0 in the middle, which draws a `<`.", None),
    "chevron_up": ("The top half of a hollow pyramid without its base: one character at the apex, then two characters spreading outward by one column per row.", None),
    "chevron_down": ("The upward chevron with its rows reversed.", None),
    "diagonal": ("One character per row, indented one more space each row.", None),
    "anti_diagonal": ("The same line, but indented `n - 1 - i`, so it runs from the top-right down to the bottom-left.", None),
    "zigzag": ("The row of each column follows a triangle wave with period `2 * (height - 1)`: it goes down to the last row and bounces back up. `k if k < height else period - k` produces the bounce.", "n = 9 columns, height = 3"),
    "sine_wave": ("For each column, `n - n * sin(x)` gives the row (flipped so peaks point up), with `x` covering two full periods. Each column also fills the gap between its row and the previous column's row so steep sections stay connected.", "n = 3 (amplitude)"),
    "circle": ("Draws every cell whose distance from the center is within 0.5 of the radius. Terminal characters are about twice as tall as wide, so the x distance is halved and the grid is `4n + 1` columns wide to look round.", "n = 5 (radius)"),
    "solid_circle": ("The same distance test as `circle`, but drawing every cell at or inside the radius.", "n = 5 (radius)"),
    "concentric_diamonds": ("Uses Manhattan distance `|r - mid| + |c - mid|` from the center. Cells whose distance has the same parity as `mid` form diamond rings, and the outermost ring touches all four edges. Even `n` is rounded up.", None),
    "heart": ("Tests every cell against the heart curve `(x² + y² - 1)³ - x²y³ <= 0`. Rows and columns are scaled so the shape looks right in a terminal (about 2 columns per row), and blank margins are trimmed. Values below about 3 look blocky.", None),
    "hollow_heart": ("Computes the same filled heart, then keeps only the cells that touch at least one outside neighbor (above, below, left or right).", None),
    "spiral": ("A walker starts at the top-left and moves forward. It turns right when the next cell is taken, or when the cell after it is already drawn (which would make two lines touch). It stops after two turns in a row without moving.", None),
    # ---- Letters
    "letter_a": ("Two legs start together at the apex and spread one column per row (`n - 1 - r` and `n - 1 + r`). The crossbar fills the span between them on the middle row. The letter is `2n - 1` columns wide.", None),
    "letter_c": ("A solid top row, a solid bottom row and the left column.", None),
    "letter_e": ("The C plus a solid middle row.", None),
    "letter_f": ("An E without its bottom row.", None),
    "letter_h": ("The left and right columns plus a solid middle row. Even `n` is rounded up so the crossbar is centered.", None),
    "letter_i": ("Solid top and bottom rows (the serifs) joined by the middle column. Even `n` is rounded up to odd.", None),
    "letter_k": ("The gap between the two characters is the row's distance from the middle row, `|i - mid|`. It shrinks to 0 at the center and grows again, drawing both arms. Even `n` is rounded up.", None),
    "letter_l": ("The left column plus a solid bottom row.", None),
    "letter_m": ("Left and right columns, plus both diagonals drawn on the top half only so they meet in the middle. Even `n` is rounded up.", None),
    "letter_n": ("Left and right columns joined by the main diagonal.", None),
    "letter_p": ("The left column, a solid top and middle row, and the right column on the top half only.", None),
    "letter_s": ("Solid top, middle and bottom rows, with the left column filling the top half and the right column filling the bottom half.", None),
    "letter_t": ("A solid top row and the middle column. Even `n` is rounded up.", None),
    "letter_u": ("Left and right columns joined by a solid bottom row.", None),
    "letter_w": ("An M turned upside down: both columns plus diagonals drawn on the bottom half only. Even `n` is rounded up.", None),
    "letter_y": ("Both diagonals on the top half meeting in the middle, then the middle column for the rest. Even `n` is rounded up.", None),
    "letter_z": ("Solid top and bottom rows joined by the anti-diagonal (`r + c == n - 1`).", None),
    # ---- Numbers and alphabets
    "number_triangle": ("A right triangle where row `i` joins the numbers `1..i` with spaces.", None),
    "inverted_number_triangle": ("The same rows in the opposite order, with the longest row first.", None),
    "repeated_number_triangle": ("`str(i) * i`: the number `i` written `i` times, so row 3 is `333`.", None),
    "number_pyramid": ("Row `i` is the number `i` repeated `i` times with spaces between, centered. Each number is padded to an odd cell width so centering stays exact even when numbers have two or more digits.", None),
    "number_palindrome_pyramid": ("Builds `1..i` as digits, then appends the same string reversed without its last character (`left[-2::-1]`) to make a palindrome. Numbers above 9 contribute their last digit so the pyramid stays narrow.", None),
    "number_diamond": ("The palindrome pyramid followed by itself going back down, skipping the duplicated widest row.", None),
    "alphabet_triangle": ("`chr(ord(\"A\") + j)` turns a number into a letter, so this is the number triangle in letters. After Z it wraps back to A.", None),
    "alphabet_repeated_triangle": ("Row `i` repeats the i-th letter `i` times.", None),
    "continuous_alphabet_triangle": ("A running letter counter carries over from row to row, like Floyd's triangle but with letters.", None),
    "alphabet_pyramid": ("Letters `A..i` followed by the same letters reversed without the peak, centered with `n - i` padding.", None),
    "alphabet_diamond": ("The letter for row `k` sits at both edges with `2k - 1` spaces between them (row 0 is a lone `A`), then the rows are mirrored. Limited to 26 because there are only 26 letters.", None),
    "floyd_triangle": ("A single counter keeps increasing across rows. Each number is right-justified to the width of the largest one (`n(n + 1) / 2`) so the columns line up.", None),
    "odd_number_triangle": ("Floyd's triangle with the sequence swapped for the odd numbers `2k + 1`.", None),
    "fibonacci_triangle": ("Floyd's triangle again, filled with Fibonacci numbers. Limited to `n <= 30` because the numbers grow quickly.", None),
    "binary_triangle": ("Each cell is `(i + j + 1) % 2`, so digits alternate within a row and each row starts with the opposite digit of the row above. Every row ends in `1`.", None),
    "binary_checkerboard": ("The same parity trick as `checkerboard`, printing `1` and `0` instead of characters and spaces.", None),
    "multiplication_table": ("Cell `(r, c)` is `r * c`, right-justified to the width of the largest product.", None),
    "number_spiral": ("Fills the grid clockwise: across the top, down the right side, back along the bottom and up the left side, then shrinks the boundaries inward and repeats.", None),
    "latin_square": ("Cell `(r, c)` is `(r + c) % n + 1`, so each row is the previous row rotated left by one. Every number appears exactly once in every row and column.", None),
    "pascal_triangle": ("Each row begins and ends with 1, and each middle value is the sum of the two above it (`zip(prev, prev[1:])`). The cell width is forced odd so rows center exactly even with multi-digit numbers. Limited to 40 rows.", None),
    # ---- Fractals
    "sierpinski": ("Row `i` is a row of Pascal's triangle with the odd numbers marked. Instead of computing the values it uses a bit trick: cell `j` is drawn when `i & j == j`. Use a power of two for `n` to get a complete shape.", "n = 8"),
    "sierpinski_carpet": ("A cell is a hole if, in base 3, there is a digit position where both its row digit and column digit are 1. The grid is `3^n` wide, so `n` is the recursion level, not the size.", "n = 2 (level)"),
    "cantor_set": ("Each row removes the middle third of every remaining segment. A column survives row `k` if none of its first `k` base-3 digits equals 1. The width is `3^(n - 1)`.", "n = 4 (levels)"),
}

CATEGORY_BLURBS = {
    "Triangles": "Right-angled triangles in all four orientations, solid and hollow.",
    "Pyramids, diamonds and centered shapes": "Centered shapes. The core formula is `n - i` spaces followed by `2i - 1` characters.",
    "Squares, rectangles and grids": "Box shapes, nested squares and repeating grids.",
    "Shapes and symbols": "Symmetry, diagonals, curves and a few recognizable symbols.",
    "Letters": "Block letters drawn on an `n x n` grid.",
    "Numbers and alphabets": "The same shapes filled with digits or letters instead of a drawing character. These take no `char` argument.",
    "Fractals": "Patterns that repeat at every scale.",
}


def label_for(name: str) -> str:
    args = sp.DEMO_ARGS.get(name, (5,))
    return META[name][1] or f"n = {args[0]}"


def render() -> str:
    total = len(sp.PATTERNS)
    out: list[str] = []
    w = out.append

    w("# Star Patterns\n")
    w(
        f"**{total}** star, number and letter patterns in pure Python. Each one is a function that "
        "takes a size `n` and returns the pattern as a string. Every output in this file was produced "
        "by running the code, and every pattern has a short explanation of how it works.\n"
    )
    w("- Python 3.10+, no dependencies")
    w("- Every drawing pattern accepts a custom `char`")
    w("- Inputs are validated with clear errors, and every pattern works from `n = 1` upward")
    w("- Comes with a command-line tool and a test suite\n")

    w("## Quick start\n")
    w("```python\nfrom star_patterns import pyramid, hollow_diamond, floyd_triangle\n")
    w("print(pyramid(5))\nprint(hollow_diamond(4, char=\"#\"))\nprint(floyd_triangle(4))\n```\n")
    w("Every function returns a string with no trailing newline and no trailing spaces on any line, so it is safe to `print`, write to a file or compare in a test.\n")

    w("## Command line\n")
    w("```bash")
    w("python star_patterns.py pyramid 7              # draw a pattern")
    w("python star_patterns.py pyramid 7 -c '#'       # with a custom character")
    w("python star_patterns.py hollow_rectangle 4 12  # patterns with two sizes")
    w("python star_patterns.py pyramid                # no size: uses the demo size")
    w("python star_patterns.py --list                 # list every pattern by category")
    w("python star_patterns.py --all                  # print the whole gallery")
    w("```\n")
    w("A mistyped name gets suggestions (`pyrmid` suggests `pyramid`), and bad sizes print a one-line error instead of a traceback. If the output is wider than your terminal, a warning is printed so you know why it looks wrapped.\n")

    w("## Sizes, limits and edge cases\n")
    w("Every size must be an `int` between 1 and 500, and `char` must be a single non-space character. Anything else raises `TypeError` or `ValueError` with a message that says what was wrong.\n")
    w("```python\n>>> pyramid(0)\nValueError: n must be at least 1, got 0\n>>> pyramid(3, char=\"ab\")\nValueError: char must be a single non-whitespace character, got 'ab'\n```\n")
    w("Some patterns have their own limits, either because the output grows very fast or because the pattern only makes sense up to a point:\n")
    w("| Pattern | Limit | Why |")
    w("|---|---|---|")
    w("| `alphabet_diamond` | `n <= 26` | only 26 letters |")
    w("| `fibonacci_triangle` | `n <= 30` | the numbers grow quickly |")
    w("| `pascal_triangle` | `n <= 40` | the numbers grow quickly |")
    w("| `multiplication_table` | `n <= 50` | width grows with `n²` |")
    w("| `number_spiral` | `n <= 100` | width grows with `n²` |")
    w("| `heart`, `hollow_heart` | `n <= 100` | output is roughly 4n by 2n |")
    w("| `sierpinski_carpet` | `n <= 5` | `n` is a level; the size is `3^n` |")
    w("| `cantor_set` | `n <= 6` | `n` is a level; the width is `3^(n - 1)` |")
    w("")
    odd = [name for name, fn in sp.PATTERNS.items() if "rounds up" in (fn.__doc__ or "")]
    w("Patterns with a true center row or column need an odd size, so for an even `n` they round **up** to the next odd number instead of drawing something lopsided: " + ", ".join(f"`{n}`" for n in odd) + ".\n")

    w("## The ideas behind every pattern\n")
    w("Almost every pattern comes from a handful of tricks, so it helps to know them before reading the code.\n")
    w("1. **Loop over rows.** Each pattern is built row by row, and the row number `i` decides how many spaces and characters to print.")
    w("2. **Spaces, then characters.** A row is `\" \" * spaces + char * count`. Left-aligned shapes need no spaces, right-aligned ones use `n - i`, and centered ones use `n - i` spaces with `2i - 1` characters.")
    w("3. **Odd widths.** `2i - 1` produces 1, 3, 5, 7, ..., which is why pyramids end in a single-character tip and stay symmetrical.")
    w("4. **Hollow shapes are char + gap + char.** Print the first and last rows solid, and every row between as one character, the right number of spaces, and another character.")
    w("5. **Mirrored shapes reuse the top half.** Build the top half, then add it reversed (without its middle row) for the bottom half.")
    w("6. **Grids use conditions.** For X, checkerboard, letters and similar patterns, loop over every `(row, col)` cell and decide whether to draw it with a condition such as `r == c` or `(r + c) % 2 == 0`. The shared `_grid` helper does exactly this.")
    w("7. **Parity and base-3 tricks.** Checkerboards use `(r + c) % 2`, Sierpinski's triangle uses `i & j == j`, and the carpet and Cantor set look at base-3 digits.\n")

    w("## Contents\n")
    for category, names in sp.CATEGORIES.items():
        w(f"**{category}** ({len(names)})\n")
        for name in names:
            w(f"- [`{name}`](#{name})")
        w("")

    for category, names in sp.CATEGORIES.items():
        w(f"## {category}\n")
        w(CATEGORY_BLURBS[category] + "\n")
        for name in names:
            fn = sp.PATTERNS[name]
            args = sp.DEMO_ARGS.get(name, (5,))
            doc = inspect.getdoc(fn).split("\n")[0]
            w(f"### `{name}`\n")
            w(doc + "\n")
            w(f"Output for `{label_for(name)}`:\n")
            w("```\n" + fn(*args) + "\n```\n")
            w(f"**How it works:** {META[name][0]}\n")
            w("<details><summary>Source</summary>\n\n```python\n" + inspect.getsource(fn).rstrip() + "\n```\n</details>\n")

    w("## Development\n")
    w("```bash")
    w("python -m unittest -v          # run the tests")
    w("python build_readme.py         # regenerate this README")
    w("```\n")
    w("The tests sweep every pattern across sizes 1 to 12 and check for crashes, stray whitespace and blank rows. They also check exact outputs, symmetry, character counts, input validation and the command line, and they fail if this README is out of date.\n")
    w("**To add a pattern:**\n")
    w("1. Write the function in `star_patterns.py`. Start with `n, c = _size(n), _char(char)` to get validation, and return `_out(...)` or `_grid(...)`.")
    w("2. Add its name to a category in `CATEGORIES`, and a demo size to `DEMO_ARGS` if `5` isn't right for it.")
    w("3. Add an entry to `META` in `build_readme.py` explaining how it works.")
    w("4. Run `python build_readme.py`, then the tests.")

    return "\n".join(out).rstrip() + "\n"


if __name__ == "__main__":
    README.write_text(render(), encoding="utf-8")
    print(f"Wrote {README.name} ({len(sp.PATTERNS)} patterns)")
