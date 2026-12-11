"""A collection of 43 star / character patterns. Every function returns a string."""
from __future__ import annotations

import math


# --------------------------------------------------------------------------- #
# Triangles
# --------------------------------------------------------------------------- #
def right_triangle(n: int) -> str:
    """Left-aligned triangle growing downward."""
    return "\n".join("*" * i for i in range(1, n + 1))


def inverted_right_triangle(n: int) -> str:
    """Left-aligned triangle shrinking downward."""
    return "\n".join("*" * i for i in range(n, 0, -1))


def mirrored_right_triangle(n: int) -> str:
    """Right-aligned triangle growing downward."""
    return "\n".join(" " * (n - i) + "*" * i for i in range(1, n + 1))


def inverted_mirrored_right_triangle(n: int) -> str:
    """Right-aligned triangle shrinking downward."""
    return "\n".join(" " * (n - i) + "*" * i for i in range(n, 0, -1))


def hollow_right_triangle(n: int) -> str:
    """Right triangle outline."""
    lines = []
    for i in range(1, n + 1):
        if i == 1 or i == n:
            lines.append("*" * i)
        else:
            lines.append("*" + " " * (i - 2) + "*")
    return "\n".join(lines)


def hollow_inverted_right_triangle(n: int) -> str:
    """Inverted right triangle outline."""
    lines = []
    for i in range(n, 0, -1):
        if i == n or i == 1:
            lines.append("*" * i)
        else:
            lines.append("*" + " " * (i - 2) + "*")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Pyramids and diamonds
# --------------------------------------------------------------------------- #
def pyramid(n: int) -> str:
    """Centered triangle growing downward."""
    return "\n".join(" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1))


def inverted_pyramid(n: int) -> str:
    """Centered triangle shrinking downward."""
    return "\n".join(" " * (i - 1) + "*" * (2 * (n - i) + 1) for i in range(1, n + 1))


def hollow_pyramid(n: int) -> str:
    """Pyramid outline (hollow middle, solid base)."""
    lines = []
    for i in range(1, n + 1):
        if i == 1:
            lines.append(" " * (n - i) + "*")
        elif i == n:
            lines.append("*" * (2 * n - 1))
        else:
            lines.append(" " * (n - i) + "*" + " " * (2 * i - 3) + "*")
    return "\n".join(lines)


def hollow_inverted_pyramid(n: int) -> str:
    """Inverted pyramid outline (solid base, hollow middle)."""
    lines = []
    for i in range(n, 0, -1):
        if i == n:
            lines.append("*" * (2 * i - 1))
        elif i == 1:
            lines.append(" " * (n - i) + "*")
        else:
            lines.append(" " * (n - i) + "*" + " " * (2 * i - 3) + "*")
    return "\n".join(lines)


def diamond(n: int) -> str:
    """Solid diamond made of two mirrored pyramids."""
    top = [" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1)]
    bottom = [" " * i + "*" * (2 * (n - i) - 1) for i in range(1, n)]
    return "\n".join(top + bottom)


def hollow_diamond(n: int) -> str:
    """Diamond outline (hollow middle)."""
    lines = []
    for i in list(range(1, n + 1)) + list(range(n - 1, 0, -1)):
        if i == 1:
            lines.append(" " * (n - i) + "*")
        else:
            lines.append(" " * (n - i) + "*" + " " * (2 * i - 3) + "*")
    return "\n".join(lines)


def hourglass(n: int) -> str:
    """Inverted pyramid stacked on top of a pyramid."""
    top = [" " * (i - 1) + "*" * (2 * (n - i) + 1) for i in range(1, n + 1)]
    bottom = [" " * (n - i) + "*" * (2 * i - 1) for i in range(2, n + 1)]
    return "\n".join(top + bottom)


def hollow_hourglass(n: int) -> str:
    """Hourglass outline, built from the two hollow pyramids."""
    top = hollow_inverted_pyramid(n).split("\n")
    bottom = hollow_pyramid(n).split("\n")[1:]  # skip the shared tip
    return "\n".join(top + bottom)


def hexagon(n: int) -> str:
    """Solid hexagon: a widening trapezoid mirrored below itself."""
    top = [" " * (n - 1 - i) + "*" * (n + 2 * i) for i in range(n)]
    return "\n".join(top + top[-2::-1])


def right_pascal(n: int) -> str:
    """Right-pointing half diamond (a triangle growing, then shrinking)."""
    top = ["*" * i for i in range(1, n + 1)]
    bottom = ["*" * i for i in range(n - 1, 0, -1)]
    return "\n".join(top + bottom)


def left_pascal(n: int) -> str:
    """Left-pointing half diamond, right-aligned."""
    top = [" " * (n - i) + "*" * i for i in range(1, n + 1)]
    bottom = [" " * (n - i) + "*" * i for i in range(n - 1, 0, -1)]
    return "\n".join(top + bottom)


def rhombus(n: int) -> str:
    """Slanted solid rhombus (parallelogram)."""
    return "\n".join(" " * (n - i) + "*" * n for i in range(1, n + 1))


def hollow_rhombus(n: int) -> str:
    """Slanted rhombus outline."""
    lines = []
    for i in range(1, n + 1):
        if i == 1 or i == n:
            lines.append(" " * (n - i) + "*" * n)
        else:
            lines.append(" " * (n - i) + "*" + " " * (n - 2) + "*")
    return "\n".join(lines)


def christmas_tree(n: int) -> str:
    """Pyramid with a two-line trunk."""
    lines = [" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1)]
    lines.append(" " * (n - 1) + "*")
    lines.append(" " * (n - 1) + "*")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Squares and rectangles
# --------------------------------------------------------------------------- #
def solid_square(n: int) -> str:
    """Filled n x n square."""
    return "\n".join("*" * n for _ in range(n))


def hollow_square(n: int) -> str:
    """Square outline."""
    return hollow_rectangle(n, n)


def hollow_rectangle(rows: int, cols: int | None = None) -> str:
    """Rectangle outline; cols defaults to rows."""
    if cols is None:
        cols = rows
    lines = ["*" * cols]
    for _ in range(rows - 2):
        lines.append("*" + " " * (cols - 2) + "*")
    if rows > 1:
        lines.append("*" * cols)
    return "\n".join(lines)


def checkerboard(n: int) -> str:
    """Alternating stars and spaces."""
    return "\n".join(
        "".join("*" if (i + j) % 2 == 0 else " " for j in range(n)).rstrip()
        for i in range(n)
    )


# --------------------------------------------------------------------------- #
# Shapes, symbols and letters
# --------------------------------------------------------------------------- #
def butterfly(n: int) -> str:
    """Two triangles facing outward (wings)."""
    lines = []
    for i in list(range(1, n + 1)) + list(range(n, 0, -1)):
        lines.append("*" * i + " " * (2 * (n - i)) + "*" * i)
    return "\n".join(lines)


def hollow_butterfly(n: int) -> str:
    """Butterfly whose wings are hollow triangles."""
    tri = hollow_right_triangle(n).split("\n")
    top = [t.ljust(n) + t[::-1].rjust(n) for t in tri]
    return "\n".join(top + top[::-1])


def plus(n: int) -> str:
    """Cross / plus sign (looks best with odd n)."""
    mid = n // 2
    return "\n".join("*" * n if i == mid else " " * mid + "*" for i in range(n))


def x_pattern(n: int) -> str:
    """X shape via diagonal indexes."""
    lines = []
    for i in range(n):
        line = ""
        for j in range(n):
            line += "*" if (i == j or i + j == n - 1) else " "
        lines.append(line)
    return "\n".join(lines)


def arrow(n: int) -> str:
    """Upward arrow: a pyramid head on a one-star shaft."""
    mid = n // 2
    lines = []
    for i in range(1, mid + 2):
        lines.append(" " * (mid + 1 - i) + "*" * (2 * i - 1))
    for _ in range(n - mid - 1):
        lines.append(" " * mid + "*")
    return "\n".join(lines)


def diagonal(n: int) -> str:
    """A single backslash-style diagonal line."""
    return "\n".join(" " * i + "*" for i in range(n))


def zigzag(n: int, height: int = 3) -> str:
    """Zigzag wave n columns wide and `height` rows tall."""
    period = 2 * (height - 1)
    grid = [[" "] * n for _ in range(height)]
    for col in range(n):
        k = col % period
        row = k if k < height else period - k
        grid[row][col] = "*"
    return "\n".join("".join(r).rstrip() for r in grid)


def circle(n: int) -> str:
    """Circle of radius n; x is doubled because characters are about 2x taller than wide."""
    lines = []
    for y in range(-n, n + 1):
        row = ""
        for x in range(-2 * n, 2 * n + 1):
            dist = math.hypot(x / 2, y)
            row += "*" if abs(dist - n) < 0.5 else " "
        lines.append(row.rstrip())
    return "\n".join(lines)


def spiral(n: int) -> str:
    """Square spiral drawn by a walker that turns right whenever it would touch itself."""
    grid = [[" "] * n for _ in range(n)]
    r = c = 0
    dr, dc = 0, 1
    grid[0][0] = "*"
    turns = 0
    while turns < 2:
        nr, nc = r + dr, c + dc
        ar, ac = nr + dr, nc + dc  # the cell *after* the next one
        free = 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == " "
        touching = 0 <= ar < n and 0 <= ac < n and grid[ar][ac] == "*"
        if free and not touching:
            r, c = nr, nc
            grid[r][c] = "*"
            turns = 0
        else:
            dr, dc = dc, -dr  # turn right
            turns += 1
    return "\n".join("".join(row).rstrip() for row in grid)


def letter_z(n: int) -> str:
    """Letter Z."""
    return "\n".join(
        "*" * n if i in (0, n - 1) else " " * (n - 1 - i) + "*" for i in range(n)
    )


def letter_h(n: int) -> str:
    """Letter H."""
    return "\n".join(
        "*" * n if i == n // 2 else "*" + " " * (n - 2) + "*" for i in range(n)
    )


def k_pattern(n: int) -> str:
    """Letter K (looks best with odd n)."""
    mid = n // 2
    lines = []
    for i in range(n):
        gap = abs(i - mid)
        lines.append("*" if gap == 0 else "*" + " " * gap + "*")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Numbers and letters
# --------------------------------------------------------------------------- #
def number_triangle(n: int) -> str:
    """Each row counts from 1 up to the row number."""
    return "\n".join(" ".join(str(j) for j in range(1, i + 1)) for i in range(1, n + 1))


def number_pyramid(n: int) -> str:
    """Centered pyramid where row i is the digit i repeated i times (n <= 9)."""
    return "\n".join(
        " " * (n - i) + " ".join(str(i) for _ in range(i)) for i in range(1, n + 1)
    )


def alphabet_triangle(n: int) -> str:
    """Row i holds the first i letters of the alphabet (n <= 26)."""
    return "\n".join(
        "".join(chr(ord("A") + j) for j in range(i)) for i in range(1, n + 1)
    )


def floyd_triangle(n: int) -> str:
    """Floyd's triangle: consecutive integers filling a triangle."""
    width = len(str(n * (n + 1) // 2))
    counter = 1
    lines = []
    for i in range(1, n + 1):
        row = []
        for _ in range(i):
            row.append(str(counter).rjust(width))
            counter += 1
        lines.append(" ".join(row))
    return "\n".join(lines)


def binary_triangle(n: int) -> str:
    """Alternating 1s and 0s; each row starts with the opposite digit of the row above."""
    return "\n".join(
        "".join(str((i + j + 1) % 2) for j in range(1, i + 1)) for i in range(1, n + 1)
    )


def pascal_triangle(n: int) -> str:
    """Pascal's triangle, centered."""
    rows = [[1]]
    for _ in range(n - 1):
        prev = rows[-1]
        rows.append([1] + [a + b for a, b in zip(prev, prev[1:])] + [1])
    cell = len(str(max(rows[-1]))) | 1  # force an odd cell width so centering stays exact
    lines = []
    for i, row in enumerate(rows):
        pad = (n - 1 - i) * (cell + 1) // 2
        lines.append(" " * pad + " ".join(str(v).center(cell) for v in row))
    return "\n".join(line.rstrip() for line in lines)


# --------------------------------------------------------------------------- #
# Fractals
# --------------------------------------------------------------------------- #
def sierpinski(n: int) -> str:
    """Sierpinski triangle: a cell is filled when (row & col) == col."""
    return "\n".join(
        " " * (n - 1 - i)
        + " ".join("*" if (i & j) == j else " " for j in range(i + 1)).rstrip()
        for i in range(n)
    )
