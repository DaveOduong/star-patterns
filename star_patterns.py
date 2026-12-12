"""star_patterns: 100+ star, number and letter patterns, each returned as a string.

Python 3.10+, no dependencies.

    >>> from star_patterns import pyramid
    >>> print(pyramid(3))
      *
     ***
    *****

Every star-based pattern takes an optional ``char`` (default ``"*"``).
Run ``python star_patterns.py --help`` for the command-line interface.
"""
from __future__ import annotations

import argparse
import difflib
import inspect
import math
import shutil
import sys

MAX_SIZE = 500  # hard upper bound on any size argument


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def _size(value, name: str = "n", *, minimum: int = 1, maximum: int = MAX_SIZE) -> int:
    """Validate a size argument."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an int, got {type(value).__name__}")
    if value < minimum:
        raise ValueError(f"{name} must be at least {minimum}, got {value}")
    if value > maximum:
        raise ValueError(f"{name} must be at most {maximum}, got {value}")
    return value


def _char(char) -> str:
    """Validate the drawing character: exactly one non-whitespace character."""
    if not isinstance(char, str) or len(char) != 1 or char.isspace():
        raise ValueError(f"char must be a single non-whitespace character, got {char!r}")
    return char


def _odd(n: int) -> int:
    """Round up to the next odd number (patterns with a true center need one)."""
    return n if n % 2 else n + 1


def _out(lines) -> str:
    """Join lines, stripping trailing whitespace from each."""
    return "\n".join(line.rstrip() for line in lines)


def _trim(lines: list[str]) -> str:
    """Drop blank rows at the top/bottom and the margin shared by every row."""
    lines = [line.rstrip() for line in lines]
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    indent = min(len(line) - len(line.lstrip()) for line in lines if line)
    return "\n".join(line[indent:] for line in lines)


def _grid(rows: int, cols: int, test, c: str) -> str:
    """Draw `c` wherever test(row, col) is true."""
    lines = (
        "".join(c if test(r, k) else " " for k in range(cols)) for r in range(rows)
    )
    return _out(lines).rstrip("\n")  # a pattern never ends with blank rows


# --------------------------------------------------------------------------- #
# Triangles
# --------------------------------------------------------------------------- #
def right_triangle(n: int, char: str = "*") -> str:
    """Left-aligned triangle growing downward."""
    n, c = _size(n), _char(char)
    return _out(c * i for i in range(1, n + 1))


def inverted_right_triangle(n: int, char: str = "*") -> str:
    """Left-aligned triangle shrinking downward."""
    n, c = _size(n), _char(char)
    return _out(c * i for i in range(n, 0, -1))


def mirrored_right_triangle(n: int, char: str = "*") -> str:
    """Right-aligned triangle growing downward."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + c * i for i in range(1, n + 1))


def inverted_mirrored_right_triangle(n: int, char: str = "*") -> str:
    """Right-aligned triangle shrinking downward."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + c * i for i in range(n, 0, -1))


def _hollow_row(i: int, n: int, c: str) -> str:
    """Row i of a hollow right triangle with n rows."""
    if i == 1 or i == n:
        return c * i
    return c + " " * (i - 2) + c


def hollow_right_triangle(n: int, char: str = "*") -> str:
    """Left-aligned right triangle outline."""
    n, c = _size(n), _char(char)
    return _out(_hollow_row(i, n, c) for i in range(1, n + 1))


def hollow_inverted_right_triangle(n: int, char: str = "*") -> str:
    """Left-aligned inverted right triangle outline."""
    n, c = _size(n), _char(char)
    return _out(_hollow_row(i, n, c) for i in range(n, 0, -1))


def hollow_mirrored_right_triangle(n: int, char: str = "*") -> str:
    """Right-aligned right triangle outline."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + _hollow_row(i, n, c) for i in range(1, n + 1))


def hollow_inverted_mirrored_right_triangle(n: int, char: str = "*") -> str:
    """Right-aligned inverted right triangle outline."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + _hollow_row(i, n, c) for i in range(n, 0, -1))


# --------------------------------------------------------------------------- #
# Pyramids, diamonds and other centered shapes
# --------------------------------------------------------------------------- #
def pyramid(n: int, char: str = "*") -> str:
    """Centered triangle growing downward."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + c * (2 * i - 1) for i in range(1, n + 1))


def inverted_pyramid(n: int, char: str = "*") -> str:
    """Centered triangle shrinking downward."""
    n, c = _size(n), _char(char)
    return _out(" " * (i - 1) + c * (2 * (n - i) + 1) for i in range(1, n + 1))


def hollow_pyramid(n: int, char: str = "*") -> str:
    """Pyramid outline with a solid base."""
    n, c = _size(n), _char(char)
    lines = []
    for i in range(1, n + 1):
        if i == 1:
            lines.append(" " * (n - i) + c)
        elif i == n:
            lines.append(c * (2 * n - 1))
        else:
            lines.append(" " * (n - i) + c + " " * (2 * i - 3) + c)
    return _out(lines)


def hollow_inverted_pyramid(n: int, char: str = "*") -> str:
    """Inverted pyramid outline with a solid top."""
    n, c = _size(n), _char(char)
    lines = []
    for i in range(n, 0, -1):
        if i == n:
            lines.append(c * (2 * i - 1))
        elif i == 1:
            lines.append(" " * (n - i) + c)
        else:
            lines.append(" " * (n - i) + c + " " * (2 * i - 3) + c)
    return _out(lines)


def diamond(n: int, char: str = "*") -> str:
    """Solid diamond made of two mirrored pyramids."""
    n, c = _size(n), _char(char)
    top = [" " * (n - i) + c * (2 * i - 1) for i in range(1, n + 1)]
    bottom = [" " * i + c * (2 * (n - i) - 1) for i in range(1, n)]
    return _out(top + bottom)


def hollow_diamond(n: int, char: str = "*") -> str:
    """Diamond outline."""
    n, c = _size(n), _char(char)
    lines = []
    for i in list(range(1, n + 1)) + list(range(n - 1, 0, -1)):
        if i == 1:
            lines.append(" " * (n - i) + c)
        else:
            lines.append(" " * (n - i) + c + " " * (2 * i - 3) + c)
    return _out(lines)


def hourglass(n: int, char: str = "*") -> str:
    """Inverted pyramid stacked on top of a pyramid."""
    n, c = _size(n), _char(char)
    top = [" " * (i - 1) + c * (2 * (n - i) + 1) for i in range(1, n + 1)]
    bottom = [" " * (n - i) + c * (2 * i - 1) for i in range(2, n + 1)]
    return _out(top + bottom)


def hollow_hourglass(n: int, char: str = "*") -> str:
    """Hourglass outline, built from the two hollow pyramids."""
    n, c = _size(n), _char(char)
    top = hollow_inverted_pyramid(n, c).split("\n")
    bottom = hollow_pyramid(n, c).split("\n")[1:]  # skip the shared tip
    return "\n".join(top + bottom)


def hexagon(n: int, char: str = "*") -> str:
    """Solid hexagon: a widening trapezoid mirrored below itself."""
    n, c = _size(n), _char(char)
    top = [" " * (n - 1 - i) + c * (n + 2 * i) for i in range(n)]
    return _out(top + top[-2::-1])


def hollow_hexagon(n: int, char: str = "*") -> str:
    """Hexagon outline."""
    n, c = _size(n), _char(char)
    top = []
    for i in range(n):
        width = n + 2 * i
        body = c * width if i == 0 else c + " " * (width - 2) + c
        top.append(" " * (n - 1 - i) + body)
    return _out(top + top[-2::-1])


def trapezoid(n: int, char: str = "*") -> str:
    """Solid trapezoid, narrow at the top and widening by 2 each row."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - 1 - i) + c * (n + 2 * i) for i in range(n))


def inverted_trapezoid(n: int, char: str = "*") -> str:
    """Solid trapezoid, wide at the top and narrowing by 2 each row."""
    n, c = _size(n), _char(char)
    return _out(" " * i + c * (3 * n - 2 - 2 * i) for i in range(n))


def hollow_trapezoid(n: int, char: str = "*") -> str:
    """Trapezoid outline."""
    n, c = _size(n), _char(char)
    lines = []
    for i in range(n):
        width = n + 2 * i
        if i == 0 or i == n - 1:
            body = c * width
        else:
            body = c + " " * (width - 2) + c
        lines.append(" " * (n - 1 - i) + body)
    return _out(lines)


def right_pascal(n: int, char: str = "*") -> str:
    """Right-pointing half diamond: a triangle growing, then shrinking."""
    n, c = _size(n), _char(char)
    return _out([c * i for i in range(1, n + 1)] + [c * i for i in range(n - 1, 0, -1)])


def left_pascal(n: int, char: str = "*") -> str:
    """Left-pointing half diamond, right-aligned."""
    n, c = _size(n), _char(char)
    rows = list(range(1, n + 1)) + list(range(n - 1, 0, -1))
    return _out(" " * (n - i) + c * i for i in rows)


def hollow_right_pascal(n: int, char: str = "*") -> str:
    """Right-pointing half diamond outline."""
    n, c = _size(n), _char(char)
    top = hollow_right_triangle(n, c).split("\n")
    bottom = hollow_inverted_right_triangle(n, c).split("\n")[1:]
    return "\n".join(top + bottom)


def hollow_left_pascal(n: int, char: str = "*") -> str:
    """Left-pointing half diamond outline."""
    n, c = _size(n), _char(char)
    top = hollow_mirrored_right_triangle(n, c).split("\n")
    bottom = hollow_inverted_mirrored_right_triangle(n, c).split("\n")[1:]
    return "\n".join(top + bottom)


def rhombus(n: int, char: str = "*") -> str:
    """Slanted solid rhombus (parallelogram)."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + c * n for i in range(1, n + 1))


def hollow_rhombus(n: int, char: str = "*") -> str:
    """Slanted rhombus outline."""
    n, c = _size(n), _char(char)
    lines = []
    for i in range(1, n + 1):
        if i == 1 or i == n or n == 1:
            lines.append(" " * (n - i) + c * n)
        else:
            lines.append(" " * (n - i) + c + " " * (n - 2) + c)
    return _out(lines)


def christmas_tree(n: int, char: str = "*") -> str:
    """Pyramid with a two-line trunk."""
    n, c = _size(n), _char(char)
    lines = [" " * (n - i) + c * (2 * i - 1) for i in range(1, n + 1)]
    lines += [" " * (n - 1) + c] * 2
    return _out(lines)


def layered_tree(n: int, char: str = "*") -> str:
    """Christmas tree with n stacked tiers and a trunk."""
    n, c = _size(n), _char(char)
    lines = []
    for tier in range(n):
        for r in range(tier + 2):  # each tier is one row taller than the last
            lines.append(" " * (n - r) + c * (2 * r + 1))
    lines += [" " * n + c] * 2
    return _out(lines)


def twin_pyramids(n: int, char: str = "*") -> str:
    """Two pyramids side by side."""
    n, c = _size(n), _char(char)
    width = 2 * n - 1
    rows = [(" " * (n - i) + c * (2 * i - 1)).ljust(width) for i in range(1, n + 1)]
    return _out(row + " " + row for row in rows)


def house(n: int, char: str = "*") -> str:
    """A house: hollow pyramid roof on a hollow body."""
    n, c = _size(n), _char(char)
    width = 2 * n - 1
    roof = hollow_pyramid(n, c).split("\n")
    body = []
    for k in range(n - 1):
        if k == n - 2:
            body.append(c * width)
        else:
            body.append(c + " " * (width - 2) + c if width > 1 else c)
    return "\n".join(roof + body)


# --------------------------------------------------------------------------- #
# Squares, rectangles and grids
# --------------------------------------------------------------------------- #
def solid_square(n: int, char: str = "*") -> str:
    """Filled n x n square."""
    n, c = _size(n), _char(char)
    return _out(c * n for _ in range(n))


def solid_rectangle(rows: int, cols: int | None = None, char: str = "*") -> str:
    """Filled rectangle; cols defaults to rows."""
    rows = _size(rows, "rows")
    cols = rows if cols is None else _size(cols, "cols")
    c = _char(char)
    return _out(c * cols for _ in range(rows))


def hollow_rectangle(rows: int, cols: int | None = None, char: str = "*") -> str:
    """Rectangle outline; cols defaults to rows."""
    rows = _size(rows, "rows")
    cols = rows if cols is None else _size(cols, "cols")
    c = _char(char)
    return _grid(rows, cols, lambda r, k: r in (0, rows - 1) or k in (0, cols - 1), c)


def hollow_square(n: int, char: str = "*") -> str:
    """Square outline."""
    return hollow_rectangle(n, n, char)


def checkerboard(n: int, char: str = "*") -> str:
    """Alternating characters and spaces."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: (r + k) % 2 == 0, c)


def concentric_squares(n: int, char: str = "*") -> str:
    """Squares nested inside each other."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: min(r, k, n - 1 - r, n - 1 - k) % 2 == 0, c)


def square_with_diagonals(n: int, char: str = "*") -> str:
    """Square outline with both diagonals drawn."""
    n, c = _size(n), _char(char)
    edge = lambda r, k: r in (0, n - 1) or k in (0, n - 1)
    return _grid(n, n, lambda r, k: edge(r, k) or r == k or r + k == n - 1, c)


def window(n: int, char: str = "*") -> str:
    """Square outline with a cross through the middle (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    edge = lambda r, k: r in (0, n - 1) or k in (0, n - 1)
    return _grid(n, n, lambda r, k: edge(r, k) or r == mid or k == mid, c)


def grid_lattice(n: int, char: str = "*") -> str:
    """Lattice of crossing lines with square holes."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: r % 2 == 0 or k % 2 == 0, c)


def horizontal_stripes(n: int, char: str = "*") -> str:
    """Alternating full rows and blank rows."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: r % 2 == 0, c)


def vertical_stripes(n: int, char: str = "*") -> str:
    """Alternating full columns and blank columns."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: k % 2 == 0, c)


def diagonal_stripes(n: int, char: str = "*") -> str:
    """Parallel diagonal lines, three cells apart."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: (r + k) % 3 == 0, c)


# --------------------------------------------------------------------------- #
# Shapes and symbols
# --------------------------------------------------------------------------- #
def butterfly(n: int, char: str = "*") -> str:
    """Two triangles facing outward (wings)."""
    n, c = _size(n), _char(char)
    rows = list(range(1, n + 1)) + list(range(n, 0, -1))
    return _out(c * i + " " * (2 * (n - i)) + c * i for i in rows)


def hollow_butterfly(n: int, char: str = "*") -> str:
    """Butterfly whose wings are hollow triangles."""
    n, c = _size(n), _char(char)
    tri = hollow_right_triangle(n, c).split("\n")
    top = [t.ljust(n) + t[::-1].rjust(n) for t in tri]
    return _out(top + top[::-1])


def plus(n: int, char: str = "*") -> str:
    """Cross / plus sign (even n rounds up to odd)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r == mid or k == mid, c)


def x_pattern(n: int, char: str = "*") -> str:
    """X shape drawn with both diagonals."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: r == k or r + k == n - 1, c)


def asterisk(n: int, char: str = "*") -> str:
    """Eight-armed asterisk: a plus sign over an X (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r == mid or k == mid or r == k or r + k == n - 1, c)


def arrow(n: int, char: str = "*") -> str:
    """Upward arrow: a pyramid head on a one-character shaft (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    head = [" " * (mid - i) + c * (2 * i + 1) for i in range(mid + 1)]
    shaft = [" " * mid + c] * (n - mid - 1)
    return _out(head + shaft)


def down_arrow(n: int, char: str = "*") -> str:
    """Downward arrow: the upward arrow flipped (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    return "\n".join(arrow(n, c).split("\n")[::-1])


def chevron_right(n: int, char: str = "*") -> str:
    """Right-pointing chevron, like '>' (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _out(" " * (mid - abs(r - mid)) + c for r in range(n))


def chevron_left(n: int, char: str = "*") -> str:
    """Left-pointing chevron, like '<' (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _out(" " * abs(r - mid) + c for r in range(n))


def chevron_up(n: int, char: str = "*") -> str:
    """Upward chevron, like '^' (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    rows = []
    for i in range(mid + 1):
        rows.append(" " * (mid - i) + c + ("" if i == 0 else " " * (2 * i - 1) + c))
    return _out(rows)


def chevron_down(n: int, char: str = "*") -> str:
    """Downward chevron, like 'v' (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    return "\n".join(chevron_up(n, c).split("\n")[::-1])


def diagonal(n: int, char: str = "*") -> str:
    """A single diagonal line from top-left to bottom-right."""
    n, c = _size(n), _char(char)
    return _out(" " * i + c for i in range(n))


def anti_diagonal(n: int, char: str = "*") -> str:
    """A single diagonal line from top-right to bottom-left."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - 1 - i) + c for i in range(n))


def zigzag(n: int, height: int = 3, char: str = "*") -> str:
    """Zigzag wave n columns wide and `height` rows tall."""
    n = _size(n)
    height = _size(height, "height", minimum=2)
    c = _char(char)
    period = 2 * (height - 1)
    grid = [[" "] * n for _ in range(height)]
    for col in range(n):
        k = col % period
        grid[k if k < height else period - k][col] = c
    return _out("".join(row) for row in grid).rstrip("\n")


def sine_wave(n: int, char: str = "*") -> str:
    """Two periods of a sine wave with amplitude n (2n + 1 rows, 8n columns)."""
    n, c = _size(n), _char(char)
    height, width = 2 * n + 1, 8 * n
    grid = [[" "] * width for _ in range(height)]
    prev = None
    for x in range(width):
        row = round(n - n * math.sin(4 * math.pi * x / (width - 1)))
        lo, hi = (row, row) if prev is None else sorted((prev, row))
        for r in range(lo, hi + 1):  # fill gaps so steep slopes stay connected
            grid[r][x] = c
        prev = row
    return _out("".join(r) for r in grid)


def circle(n: int, char: str = "*") -> str:
    """Circle outline of radius n (x is doubled so it looks round in a terminal)."""
    n, c = _size(n), _char(char)
    return _grid(
        2 * n + 1,
        4 * n + 1,
        lambda r, k: abs(math.hypot((k - 2 * n) / 2, r - n) - n) < 0.5,
        c,
    )


def solid_circle(n: int, char: str = "*") -> str:
    """Filled circle of radius n."""
    n, c = _size(n), _char(char)
    return _grid(
        2 * n + 1,
        4 * n + 1,
        lambda r, k: math.hypot((k - 2 * n) / 2, r - n) <= n + 0.25,
        c,
    )


def concentric_diamonds(n: int, char: str = "*") -> str:
    """Diamond rings that grow outward from the center (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2

    def on(r, k):
        d = abs(r - mid) + abs(k - mid)
        return d <= mid and (mid - d) % 2 == 0  # outer ring always touches the edges

    return _grid(n, n, on, c)


def _heart_mask(n: int) -> list[list[bool]]:
    """Cells inside the heart curve (x^2 + y^2 - 1)^3 - x^2 y^3 <= 0."""
    rows = 2 * n + 2
    y_top, y_bottom = 1.3, -1.15
    dy = (y_top - y_bottom) / (rows - 1)
    cols = round(2.6 / (dy / 2)) + 1  # characters are about twice as tall as wide
    mask = []
    for r in range(rows):
        y = y_top - r * dy
        line = []
        for k in range(cols):
            x = -1.3 + k * (dy / 2)
            line.append((x * x + y * y - 1) ** 3 - x * x * y ** 3 <= 0)
        mask.append(line)
    return mask


def heart(n: int, char: str = "*") -> str:
    """Solid heart drawn from the heart curve; larger n gives a smoother heart."""
    n, c = _size(n, maximum=100), _char(char)
    mask = _heart_mask(n)
    return _trim(["".join(c if cell else " " for cell in row) for row in mask])


def hollow_heart(n: int, char: str = "*") -> str:
    """Heart outline."""
    n, c = _size(n, maximum=100), _char(char)
    mask = _heart_mask(n)
    rows, cols = len(mask), len(mask[0])

    def inside(r, k):
        return 0 <= r < rows and 0 <= k < cols and mask[r][k]

    def edge(r, k):
        return inside(r, k) and not all(
            inside(r + dr, k + dk) for dr, dk in ((1, 0), (-1, 0), (0, 1), (0, -1))
        )

    return _trim(
        ["".join(c if edge(r, k) else " " for k in range(cols)) for r in range(rows)]
    )


def spiral(n: int, char: str = "*") -> str:
    """Square spiral drawn by a walker that turns right before touching itself."""
    n, c = _size(n), _char(char)
    grid = [[" "] * n for _ in range(n)]
    r = k = 0
    dr, dk = 0, 1
    grid[0][0] = c
    turns = 0
    while turns < 2:
        nr, nk = r + dr, k + dk
        ar, ak = nr + dr, nk + dk  # the cell after the next one
        free = 0 <= nr < n and 0 <= nk < n and grid[nr][nk] == " "
        touching = 0 <= ar < n and 0 <= ak < n and grid[ar][ak] == c
        if free and not touching:
            r, k = nr, nk
            grid[r][k] = c
            turns = 0
        else:
            dr, dk = dk, -dr  # turn right
            turns += 1
    return _out("".join(row) for row in grid)


# --------------------------------------------------------------------------- #
# Letters
# --------------------------------------------------------------------------- #
def letter_a(n: int, char: str = "*") -> str:
    """Letter A: two legs meeting at an apex, with a crossbar."""
    n, c = _size(n), _char(char)
    mid = n // 2

    def on(r, k):
        left, right = n - 1 - r, n - 1 + r
        return k in (left, right) or (r == mid and left <= k <= right)

    return _grid(n, 2 * n - 1, on, c)


def letter_c(n: int, char: str = "*") -> str:
    """Letter C."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: r in (0, n - 1) or k == 0, c)


def letter_e(n: int, char: str = "*") -> str:
    """Letter E."""
    n, c = _size(n), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r in (0, mid, n - 1) or k == 0, c)


def letter_f(n: int, char: str = "*") -> str:
    """Letter F."""
    n, c = _size(n), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r in (0, mid) or k == 0, c)


def letter_h(n: int, char: str = "*") -> str:
    """Letter H (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: k in (0, n - 1) or r == mid, c)


def letter_i(n: int, char: str = "*") -> str:
    """Letter I with serifs (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r in (0, n - 1) or k == mid, c)


def letter_k(n: int, char: str = "*") -> str:
    """Letter K (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    lines = []
    for i in range(n):
        gap = abs(i - mid)
        lines.append(c if gap == 0 else c + " " * gap + c)
    return _out(lines)


def letter_l(n: int, char: str = "*") -> str:
    """Letter L."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: k == 0 or r == n - 1, c)


def letter_m(n: int, char: str = "*") -> str:
    """Letter M (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(
        n,
        n,
        lambda r, k: k in (0, n - 1) or (r <= mid and (r == k or r + k == n - 1)),
        c,
    )


def letter_n(n: int, char: str = "*") -> str:
    """Letter N."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: k in (0, n - 1) or r == k, c)


def letter_p(n: int, char: str = "*") -> str:
    """Letter P."""
    n, c = _size(n), _char(char)
    mid = n // 2
    return _grid(
        n, n, lambda r, k: k == 0 or r in (0, mid) or (k == n - 1 and r <= mid), c
    )


def letter_s(n: int, char: str = "*") -> str:
    """Letter S."""
    n, c = _size(n), _char(char)
    mid = n // 2
    return _grid(
        n,
        n,
        lambda r, k: r in (0, mid, n - 1) or (k == 0 and r < mid) or (k == n - 1 and r > mid),
        c,
    )


def letter_t(n: int, char: str = "*") -> str:
    """Letter T (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r == 0 or k == mid, c)


def letter_u(n: int, char: str = "*") -> str:
    """Letter U."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: k in (0, n - 1) or r == n - 1, c)


def letter_w(n: int, char: str = "*") -> str:
    """Letter W (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(
        n,
        n,
        lambda r, k: k in (0, n - 1) or (r >= mid and (r == k or r + k == n - 1)),
        c,
    )


def letter_y(n: int, char: str = "*") -> str:
    """Letter Y (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(
        n,
        n,
        lambda r, k: (r <= mid and (r == k or r + k == n - 1)) or (r > mid and k == mid),
        c,
    )


def letter_z(n: int, char: str = "*") -> str:
    """Letter Z."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: r in (0, n - 1) or r + k == n - 1, c)


# --------------------------------------------------------------------------- #
# Numbers and alphabets
# --------------------------------------------------------------------------- #
def _letter(i: int) -> str:
    """The i-th letter (0 = A), wrapping around after Z."""
    return chr(ord("A") + i % 26)


def number_triangle(n: int) -> str:
    """Each row counts from 1 up to the row number."""
    n = _size(n)
    return _out(" ".join(str(j) for j in range(1, i + 1)) for i in range(1, n + 1))


def inverted_number_triangle(n: int) -> str:
    """Each row counts from 1 up to the row number, with the longest row first."""
    n = _size(n)
    return _out(" ".join(str(j) for j in range(1, i + 1)) for i in range(n, 0, -1))


def repeated_number_triangle(n: int) -> str:
    """Row i is the number i written i times."""
    n = _size(n)
    return _out(str(i) * i for i in range(1, n + 1))


def number_pyramid(n: int) -> str:
    """Centered pyramid where row i is the number i repeated i times."""
    n = _size(n)
    cell = len(str(n)) | 1  # odd cell width keeps centering exact
    return _out(
        " " * ((n - i) * (cell + 1) // 2) + " ".join(str(i).center(cell) for _ in range(i))
        for i in range(1, n + 1)
    )


def _palindrome(i: int) -> str:
    """1 2 ... i ... 2 1 as digits (the last digit of each number)."""
    left = "".join(str(k % 10) for k in range(1, i + 1))
    return left + left[-2::-1]


def number_palindrome_pyramid(n: int) -> str:
    """Centered pyramid of palindromes: 1, 121, 12321, ..."""
    n = _size(n)
    return _out(" " * (n - i) + _palindrome(i) for i in range(1, n + 1))


def number_diamond(n: int) -> str:
    """Diamond of palindromes: 1, 121, 12321, ... and back down."""
    n = _size(n)
    rows = list(range(1, n + 1)) + list(range(n - 1, 0, -1))
    return _out(" " * (n - i) + _palindrome(i) for i in rows)


def alphabet_triangle(n: int) -> str:
    """Row i holds the first i letters: A, AB, ABC, ... (wraps after Z)."""
    n = _size(n)
    return _out("".join(_letter(j) for j in range(i)) for i in range(1, n + 1))


def alphabet_repeated_triangle(n: int) -> str:
    """Row i is the i-th letter repeated i times: A, BB, CCC, ..."""
    n = _size(n)
    return _out(_letter(i - 1) * i for i in range(1, n + 1))


def continuous_alphabet_triangle(n: int) -> str:
    """Letters keep running across rows: A / B C / D E F / ..."""
    n = _size(n)
    letter = 0
    lines = []
    for i in range(1, n + 1):
        lines.append(" ".join(_letter(letter + j) for j in range(i)))
        letter += i
    return _out(lines)


def alphabet_pyramid(n: int) -> str:
    """Centered pyramid of palindromic letters: A, ABA, ABCBA, ..."""
    n = _size(n)
    lines = []
    for i in range(1, n + 1):
        left = "".join(_letter(j) for j in range(i))
        lines.append(" " * (n - i) + left + left[-2::-1])
    return _out(lines)


def alphabet_diamond(n: int) -> str:
    """Hollow diamond of letters from A out to the n-th letter (n <= 26)."""
    n = _size(n, maximum=26)
    top = []
    for k in range(n):
        if k == 0:
            top.append(" " * (n - 1) + "A")
        else:
            top.append(" " * (n - 1 - k) + _letter(k) + " " * (2 * k - 1) + _letter(k))
    return _out(top + top[-2::-1])


def floyd_triangle(n: int) -> str:
    """Floyd's triangle: consecutive integers filling a triangle."""
    n = _size(n)
    width = len(str(n * (n + 1) // 2))
    counter = 1
    lines = []
    for i in range(1, n + 1):
        lines.append(" ".join(str(counter + j).rjust(width) for j in range(i)))
        counter += i
    return _out(lines)


def odd_number_triangle(n: int) -> str:
    """Odd numbers 1, 3, 5, ... filling a triangle."""
    n = _size(n)
    width = len(str(n * (n + 1) - 1))
    counter = 0
    lines = []
    for i in range(1, n + 1):
        lines.append(" ".join(str(2 * (counter + j) + 1).rjust(width) for j in range(i)))
        counter += i
    return _out(lines)


def fibonacci_triangle(n: int) -> str:
    """Fibonacci numbers filling a triangle (n <= 30)."""
    n = _size(n, maximum=30)
    total = n * (n + 1) // 2
    fib = [1, 1]
    while len(fib) < total:
        fib.append(fib[-1] + fib[-2])
    width = len(str(fib[total - 1]))
    lines, index = [], 0
    for i in range(1, n + 1):
        lines.append(" ".join(str(v).rjust(width) for v in fib[index:index + i]))
        index += i
    return _out(lines)


def binary_triangle(n: int) -> str:
    """Alternating 1s and 0s in a triangle; every row ends in 1."""
    n = _size(n)
    return _out(
        "".join(str((i + j + 1) % 2) for j in range(1, i + 1)) for i in range(1, n + 1)
    )


def binary_checkerboard(n: int) -> str:
    """Square of alternating 1s and 0s."""
    n = _size(n)
    return _out("".join(str((r + k + 1) % 2) for k in range(n)) for r in range(n))


def multiplication_table(n: int) -> str:
    """n x n multiplication table with aligned columns (n <= 50)."""
    n = _size(n, maximum=50)
    width = len(str(n * n))
    return _out(
        " ".join(str(r * k).rjust(width) for k in range(1, n + 1)) for r in range(1, n + 1)
    )


def number_spiral(n: int) -> str:
    """Numbers 1..n*n arranged in a clockwise spiral (n <= 100)."""
    n = _size(n, maximum=100)
    grid = [[0] * n for _ in range(n)]
    top, bottom, left, right, value = 0, n - 1, 0, n - 1, 1
    while top <= bottom and left <= right:
        for k in range(left, right + 1):
            grid[top][k] = value
            value += 1
        top += 1
        for r in range(top, bottom + 1):
            grid[r][right] = value
            value += 1
        right -= 1
        if top <= bottom:
            for k in range(right, left - 1, -1):
                grid[bottom][k] = value
                value += 1
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                grid[r][left] = value
                value += 1
            left += 1
    width = len(str(n * n))
    return _out(" ".join(str(v).rjust(width) for v in row) for row in grid)


def latin_square(n: int) -> str:
    """Each row is the previous row rotated left by one."""
    n = _size(n)
    width = len(str(n))
    return _out(
        " ".join(str((r + k) % n + 1).rjust(width) for k in range(n)) for r in range(n)
    )


def pascal_triangle(n: int) -> str:
    """Pascal's triangle, centered (n <= 40)."""
    n = _size(n, maximum=40)
    rows = [[1]]
    for _ in range(n - 1):
        prev = rows[-1]
        rows.append([1] + [a + b for a, b in zip(prev, prev[1:])] + [1])
    cell = len(str(max(rows[-1]))) | 1  # odd cell width keeps centering exact
    return _out(
        " " * ((n - 1 - i) * (cell + 1) // 2) + " ".join(str(v).center(cell) for v in row)
        for i, row in enumerate(rows)
    )


# --------------------------------------------------------------------------- #
# Fractals
# --------------------------------------------------------------------------- #
def sierpinski(n: int, char: str = "*") -> str:
    """Sierpinski triangle with n rows (use a power of two for a complete shape)."""
    n, c = _size(n), _char(char)
    return _out(
        " " * (n - 1 - i) + " ".join(c if (i & j) == j else " " for j in range(i + 1))
        for i in range(n)
    )


def sierpinski_carpet(n: int, char: str = "*") -> str:
    """Sierpinski carpet at recursion level n (size 3^n; n <= 5)."""
    n, c = _size(n, "level", maximum=5), _char(char)
    size = 3 ** n

    def hole(r, k):
        while r or k:
            if r % 3 == 1 and k % 3 == 1:
                return True
            r //= 3
            k //= 3
        return False

    return _grid(size, size, lambda r, k: not hole(r, k), c)


def cantor_set(n: int, char: str = "*") -> str:
    """Cantor set: a line repeatedly losing its middle third (n levels, n <= 6)."""
    n, c = _size(n, "levels", maximum=6), _char(char)
    width = 3 ** (n - 1)

    def keep(level, col):
        for d in range(level):
            if (col // 3 ** (n - 2 - d)) % 3 == 1:
                return False
        return True

    return _grid(n, width, lambda r, k: keep(r, k), c)


# --------------------------------------------------------------------------- #
# Registry (drives the CLI, the README generator and the tests)
# --------------------------------------------------------------------------- #
CATEGORIES: dict[str, list[str]] = {
    "Triangles": [
        "right_triangle", "inverted_right_triangle", "mirrored_right_triangle",
        "inverted_mirrored_right_triangle", "hollow_right_triangle",
        "hollow_inverted_right_triangle", "hollow_mirrored_right_triangle",
        "hollow_inverted_mirrored_right_triangle",
    ],
    "Pyramids, diamonds and centered shapes": [
        "pyramid", "inverted_pyramid", "hollow_pyramid", "hollow_inverted_pyramid",
        "diamond", "hollow_diamond", "hourglass", "hollow_hourglass", "hexagon",
        "hollow_hexagon", "trapezoid", "inverted_trapezoid", "hollow_trapezoid",
        "right_pascal", "left_pascal", "hollow_right_pascal", "hollow_left_pascal",
        "rhombus", "hollow_rhombus", "christmas_tree", "layered_tree",
        "twin_pyramids", "house",
    ],
    "Squares, rectangles and grids": [
        "solid_square", "hollow_square", "solid_rectangle", "hollow_rectangle",
        "checkerboard", "concentric_squares", "square_with_diagonals", "window",
        "grid_lattice", "horizontal_stripes", "vertical_stripes", "diagonal_stripes",
    ],
    "Shapes and symbols": [
        "butterfly", "hollow_butterfly", "plus", "x_pattern", "asterisk", "arrow",
        "down_arrow", "chevron_right", "chevron_left", "chevron_up", "chevron_down",
        "diagonal", "anti_diagonal", "zigzag", "sine_wave", "circle", "solid_circle",
        "concentric_diamonds", "heart", "hollow_heart", "spiral",
    ],
    "Letters": [
        "letter_a", "letter_c", "letter_e", "letter_f", "letter_h", "letter_i",
        "letter_k", "letter_l", "letter_m", "letter_n", "letter_p", "letter_s",
        "letter_t", "letter_u", "letter_w", "letter_y", "letter_z",
    ],
    "Numbers and alphabets": [
        "number_triangle", "inverted_number_triangle", "repeated_number_triangle",
        "number_pyramid", "number_palindrome_pyramid", "number_diamond",
        "alphabet_triangle", "alphabet_repeated_triangle",
        "continuous_alphabet_triangle", "alphabet_pyramid", "alphabet_diamond",
        "floyd_triangle", "odd_number_triangle", "fibonacci_triangle",
        "binary_triangle", "binary_checkerboard", "multiplication_table",
        "number_spiral", "latin_square", "pascal_triangle",
    ],
    "Fractals": ["sierpinski", "sierpinski_carpet", "cantor_set"],
}

PATTERNS = {name: globals()[name] for names in CATEGORIES.values() for name in names}

# Arguments used for demos (README, `--all`). Anything not listed uses (5,).
DEMO_ARGS: dict[str, tuple[int, ...]] = {
    "hexagon": (4,), "hollow_hexagon": (4,), "trapezoid": (4,),
    "inverted_trapezoid": (4,), "hollow_trapezoid": (4,),
    "solid_rectangle": (3, 9), "hollow_rectangle": (4, 9),
    "concentric_squares": (9,), "window": (7,), "diagonal_stripes": (7,),
    "zigzag": (9,), "sine_wave": (3,), "concentric_diamonds": (9,),
    "spiral": (9,), "layered_tree": (3,), "sierpinski": (8,),
    "sierpinski_carpet": (2,), "cantor_set": (4,), "heart": (8,),
    "hollow_heart": (8,), "circle": (5,), "solid_circle": (5,),
}


def takes_char(name: str) -> bool:
    """True if the pattern accepts a `char` argument."""
    return "char" in inspect.signature(PATTERNS[name]).parameters


# --------------------------------------------------------------------------- #
# Command line
# --------------------------------------------------------------------------- #
def _print_list() -> None:
    for category, names in CATEGORIES.items():
        print(f"{category} ({len(names)})")
        for name in names:
            print(f"  {name}")
        print()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="star_patterns",
        description="Print a star pattern. Example: python star_patterns.py pyramid 7 -c '#'",
    )
    parser.add_argument("name", nargs="?", help="pattern name (see --list)")
    parser.add_argument("sizes", nargs="*", type=int, help="size arguments, e.g. 7 (or 4 9 for rectangles)")
    parser.add_argument("-c", "--char", help="character to draw with (default: *)")
    parser.add_argument("-l", "--list", action="store_true", help="list every pattern")
    parser.add_argument("--all", action="store_true", help="print every pattern with its demo size")
    args = parser.parse_args(argv)

    if args.list:
        _print_list()
        return 0

    if args.all:
        for name, fn in PATTERNS.items():
            kwargs = {"char": args.char} if args.char and takes_char(name) else {}
            print(f"== {name} ==")
            print(fn(*DEMO_ARGS.get(name, (5,)), **kwargs))
            print()
        return 0

    if not args.name:
        parser.print_usage(sys.stderr)
        print("Use --list to see the available patterns.", file=sys.stderr)
        return 2

    if args.name not in PATTERNS:
        close = difflib.get_close_matches(args.name, PATTERNS, n=3)
        hint = f" Did you mean: {', '.join(close)}?" if close else " Use --list to see them all."
        print(f"Unknown pattern {args.name!r}.{hint}", file=sys.stderr)
        return 2

    fn = PATTERNS[args.name]
    if args.char and not takes_char(args.name):
        print(f"{args.name} draws numbers or letters and does not take --char.", file=sys.stderr)
        return 2

    sizes = tuple(args.sizes) or DEMO_ARGS.get(args.name, (5,))
    kwargs = {"char": args.char} if args.char else {}
    try:
        result = fn(*sizes, **kwargs)
    except (TypeError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    columns = shutil.get_terminal_size(fallback=(80, 24)).columns
    widest = max(len(line) for line in result.split("\n"))
    if widest > columns:
        print(
            f"Warning: output is {widest} characters wide but the terminal is {columns}; "
            "lines may wrap.",
            file=sys.stderr,
        )
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
