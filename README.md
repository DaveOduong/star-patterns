# Star Patterns

A gallery of **43** star, number and letter patterns in pure Python. Each one is a function that takes a size `n` and returns the pattern as a string. Every output below comes from running the code, and every pattern has a short explanation of how it works.

## Quick start

```python
from star_patterns import pyramid, hollow_diamond

print(pyramid(5))
print(hollow_diamond(4))
```

Requires Python 3.10 or newer (for the `int | None` type hint in `hollow_rectangle`). There are no dependencies.

## The ideas behind every pattern

Almost every pattern comes from a handful of tricks, so it helps to know them before reading the code.

1. **Loop over rows.** Each pattern is built row by row, and the row number `i` decides how many spaces and stars to print.
2. **Spaces then stars.** A row is `" " * spaces + "*" * stars`. Left-aligned shapes need no spaces, right-aligned ones use `n - i` spaces, and centered ones use `n - i` spaces with `2i - 1` stars.
3. **Odd widths.** `2i - 1` produces 1, 3, 5, 7, ... stars, which is why pyramids always have a single star at the tip and stay symmetrical.
4. **Hollow shapes are star + gap + star.** Print the first and last rows solid, and for every row in between print one star, the right number of spaces, and another star.
5. **Mirrored shapes reuse the top half.** Build the top half, then add it reversed (or reversed without its middle row) for the bottom half.
6. **Grids use conditions.** For X, checkerboard, and similar patterns, loop over every `(row, col)` cell and decide whether it is a star using a condition such as `i == j` or `(i + j) % 2 == 0`.

> **Tip:** patterns marked "best with odd `n`" have a true center row or column, so an even `n` leaves them slightly lopsided.

## Contents

**Triangles**

- [`right_triangle`](#right_triangle)
- [`inverted_right_triangle`](#inverted_right_triangle)
- [`mirrored_right_triangle`](#mirrored_right_triangle)
- [`inverted_mirrored_right_triangle`](#inverted_mirrored_right_triangle)
- [`hollow_right_triangle`](#hollow_right_triangle)
- [`hollow_inverted_right_triangle`](#hollow_inverted_right_triangle)

**Pyramids and diamonds**

- [`pyramid`](#pyramid)
- [`inverted_pyramid`](#inverted_pyramid)
- [`hollow_pyramid`](#hollow_pyramid)
- [`hollow_inverted_pyramid`](#hollow_inverted_pyramid)
- [`diamond`](#diamond)
- [`hollow_diamond`](#hollow_diamond)
- [`hourglass`](#hourglass)
- [`hollow_hourglass`](#hollow_hourglass)
- [`hexagon`](#hexagon)
- [`right_pascal`](#right_pascal)
- [`left_pascal`](#left_pascal)
- [`rhombus`](#rhombus)
- [`hollow_rhombus`](#hollow_rhombus)
- [`christmas_tree`](#christmas_tree)

**Squares and rectangles**

- [`solid_square`](#solid_square)
- [`hollow_square`](#hollow_square)
- [`hollow_rectangle`](#hollow_rectangle)
- [`checkerboard`](#checkerboard)

**Shapes, symbols and letters**

- [`butterfly`](#butterfly)
- [`hollow_butterfly`](#hollow_butterfly)
- [`plus`](#plus)
- [`x_pattern`](#x_pattern)
- [`arrow`](#arrow)
- [`diagonal`](#diagonal)
- [`zigzag`](#zigzag)
- [`circle`](#circle)
- [`spiral`](#spiral)
- [`letter_z`](#letter_z)
- [`letter_h`](#letter_h)
- [`k_pattern`](#k_pattern)

**Numbers and letters**

- [`number_triangle`](#number_triangle)
- [`number_pyramid`](#number_pyramid)
- [`alphabet_triangle`](#alphabet_triangle)
- [`floyd_triangle`](#floyd_triangle)
- [`binary_triangle`](#binary_triangle)
- [`pascal_triangle`](#pascal_triangle)

**Fractals**

- [`sierpinski`](#sierpinski)

## Triangles

Right-angled triangles in all four orientations, plus outlines.

### `right_triangle`

Left-aligned triangle growing downward.

Output for `n = 5`:

```
*
**
***
****
*****
```

**How it works:** Row `i` is just `i` stars. No spaces are needed because the pattern hugs the left edge.

<details><summary>Source</summary>

```python
def right_triangle(n: int) -> str:
    """Left-aligned triangle growing downward."""
    return "\n".join("*" * i for i in range(1, n + 1))
```
</details>

### `inverted_right_triangle`

Left-aligned triangle shrinking downward.

Output for `n = 5`:

```
*****
****
***
**
*
```

**How it works:** Same idea as above, but the loop counts **down** from `n` to 1 using `range(n, 0, -1)`.

<details><summary>Source</summary>

```python
def inverted_right_triangle(n: int) -> str:
    """Left-aligned triangle shrinking downward."""
    return "\n".join("*" * i for i in range(n, 0, -1))
```
</details>

### `mirrored_right_triangle`

Right-aligned triangle growing downward.

Output for `n = 5`:

```
    *
   **
  ***
 ****
*****
```

**How it works:** To push stars against the right edge, pad each row with `n - i` spaces first, then add `i` stars. Every row ends up exactly `n` characters wide.

<details><summary>Source</summary>

```python
def mirrored_right_triangle(n: int) -> str:
    """Right-aligned triangle growing downward."""
    return "\n".join(" " * (n - i) + "*" * i for i in range(1, n + 1))
```
</details>

### `inverted_mirrored_right_triangle`

Right-aligned triangle shrinking downward.

Output for `n = 5`:

```
*****
 ****
  ***
   **
    *
```

**How it works:** The mirrored triangle with the loop reversed. Padding is still `n - i`, so the right edge stays flat while the stars shrink.

<details><summary>Source</summary>

```python
def inverted_mirrored_right_triangle(n: int) -> str:
    """Right-aligned triangle shrinking downward."""
    return "\n".join(" " * (n - i) + "*" * i for i in range(n, 0, -1))
```
</details>

### `hollow_right_triangle`

Right triangle outline.

Output for `n = 5`:

```
*
**
* *
*  *
*****
```

**How it works:** Hollow shapes follow one rule: the **first and last rows are solid**, and every row in between is `star + gap + star`. Here the gap is `i - 2` spaces, which is 0 on row 2, so that row is `**`.

<details><summary>Source</summary>

```python
def hollow_right_triangle(n: int) -> str:
    """Right triangle outline."""
    lines = []
    for i in range(1, n + 1):
        if i == 1 or i == n:
            lines.append("*" * i)
        else:
            lines.append("*" + " " * (i - 2) + "*")
    return "\n".join(lines)
```
</details>

### `hollow_inverted_right_triangle`

Inverted right triangle outline.

Output for `n = 5`:

```
*****
*  *
* *
**
*
```

**How it works:** The same star-gap-star rule, run from `n` down to 1. The top row (`i == n`) and the tip (`i == 1`) are the solid rows.

<details><summary>Source</summary>

```python
def hollow_inverted_right_triangle(n: int) -> str:
    """Inverted right triangle outline."""
    lines = []
    for i in range(n, 0, -1):
        if i == n or i == 1:
            lines.append("*" * i)
        else:
            lines.append("*" + " " * (i - 2) + "*")
    return "\n".join(lines)
```
</details>

## Pyramids and diamonds

Centered shapes. The core formula is `n - i` spaces followed by `2i - 1` stars.

### `pyramid`

Centered triangle growing downward.

Output for `n = 5`:

```
    *
   ***
  *****
 *******
*********
```

**How it works:** Row `i` has `2i - 1` stars (1, 3, 5, ...) and `n - i` leading spaces to center them. This formula is reused by most of the patterns below.

<details><summary>Source</summary>

```python
def pyramid(n: int) -> str:
    """Centered triangle growing downward."""
    return "\n".join(" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1))
```
</details>

### `inverted_pyramid`

Centered triangle shrinking downward.

Output for `n = 5`:

```
*********
 *******
  *****
   ***
    *
```

**How it works:** Row `i` has `i - 1` leading spaces (the indent grows) and `2(n - i) + 1` stars (the width shrinks).

<details><summary>Source</summary>

```python
def inverted_pyramid(n: int) -> str:
    """Centered triangle shrinking downward."""
    return "\n".join(" " * (i - 1) + "*" * (2 * (n - i) + 1) for i in range(1, n + 1))
```
</details>

### `hollow_pyramid`

Pyramid outline with a solid base.

Output for `n = 5`:

```
    *
   * *
  *   *
 *     *
*********
```

**How it works:** Row 1 is a single star. The last row is solid (`2n - 1` stars). Rows in between are `star + (2i - 3) spaces + star`, because the gap inside a pyramid row of width `2i - 1` is two less than the width.

<details><summary>Source</summary>

```python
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
```
</details>

### `hollow_inverted_pyramid`

Inverted pyramid outline with a solid top.

Output for `n = 5`:

```
*********
 *     *
  *   *
   * *
    *
```

**How it works:** The hollow pyramid upside down: solid first row, a single-star tip at the end, and star-gap-star rows between.

<details><summary>Source</summary>

```python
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
```
</details>

### `diamond`

Solid diamond.

Output for `n = 5`:

```
    *
   ***
  *****
 *******
*********
 *******
  *****
   ***
    *
```

**How it works:** A pyramid on top, then the same pyramid minus its widest row, flipped, underneath. `range(1, n)` for the bottom half avoids printing the widest row twice.

<details><summary>Source</summary>

```python
def diamond(n: int) -> str:
    """Solid diamond made of two mirrored pyramids."""
    top = [" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1)]
    bottom = [" " * i + "*" * (2 * (n - i) - 1) for i in range(1, n)]
    return "\n".join(top + bottom)
```
</details>

### `hollow_diamond`

Diamond outline.

Output for `n = 5`:

```
    *
   * *
  *   *
 *     *
*       *
 *     *
  *   *
   * *
    *
```

**How it works:** Loops through the row numbers `1..n` then `n-1..1`, so each size appears once going up and once coming down. Row 1 is a lone star and every other row is star-gap-star.

<details><summary>Source</summary>

```python
def hollow_diamond(n: int) -> str:
    """Diamond outline (hollow middle)."""
    lines = []
    for i in list(range(1, n + 1)) + list(range(n - 1, 0, -1)):
        if i == 1:
            lines.append(" " * (n - i) + "*")
        else:
            lines.append(" " * (n - i) + "*" + " " * (2 * i - 3) + "*")
    return "\n".join(lines)
```
</details>

### `hourglass`

Inverted pyramid stacked on a pyramid.

Output for `n = 5`:

```
*********
 *******
  *****
   ***
    *
   ***
  *****
 *******
*********
```

**How it works:** The top half is an inverted pyramid. The bottom half is a pyramid starting from row 2, so the single-star tip isn't printed twice.

<details><summary>Source</summary>

```python
def hourglass(n: int) -> str:
    """Inverted pyramid stacked on top of a pyramid."""
    top = [" " * (i - 1) + "*" * (2 * (n - i) + 1) for i in range(1, n + 1)]
    bottom = [" " * (n - i) + "*" * (2 * i - 1) for i in range(2, n + 1)]
    return "\n".join(top + bottom)
```
</details>

### `hollow_hourglass`

Hourglass outline.

Output for `n = 5`:

```
*********
 *     *
  *   *
   * *
    *
   * *
  *   *
 *     *
*********
```

**How it works:** Reuses the two hollow pyramids: the hollow inverted pyramid on top, and the hollow pyramid below with its first row (the tip) dropped.

<details><summary>Source</summary>

```python
def hollow_hourglass(n: int) -> str:
    """Hourglass outline, built from the two hollow pyramids."""
    top = hollow_inverted_pyramid(n).split("\n")
    bottom = hollow_pyramid(n).split("\n")[1:]  # skip the shared tip
    return "\n".join(top + bottom)
```
</details>

### `hexagon`

Solid hexagon.

Output for `n = 4`:

```
   ****
  ******
 ********
**********
 ********
  ******
   ****
```

**How it works:** A trapezoid that widens by 2 each row (`n + 2i` stars, `n - 1 - i` spaces of padding), followed by itself reversed. `top[-2::-1]` walks back up from the second-to-last row, skipping the widest row.

<details><summary>Source</summary>

```python
def hexagon(n: int) -> str:
    """Solid hexagon: a widening trapezoid mirrored below itself."""
    top = [" " * (n - 1 - i) + "*" * (n + 2 * i) for i in range(n)]
    return "\n".join(top + top[-2::-1])
```
</details>

### `right_pascal`

Right-pointing half diamond.

Output for `n = 5`:

```
*
**
***
****
*****
****
***
**
*
```

**How it works:** A growing triangle followed by a shrinking one, both left-aligned. Often called "Pascal" in tutorials because of its shape, not its numbers.

<details><summary>Source</summary>

```python
def right_pascal(n: int) -> str:
    """Right-pointing half diamond (a triangle growing, then shrinking)."""
    top = ["*" * i for i in range(1, n + 1)]
    bottom = ["*" * i for i in range(n - 1, 0, -1)]
    return "\n".join(top + bottom)
```
</details>

### `left_pascal`

Left-pointing half diamond.

Output for `n = 5`:

```
    *
   **
  ***
 ****
*****
 ****
  ***
   **
    *
```

**How it works:** The same shape right-aligned using `n - i` padding.

<details><summary>Source</summary>

```python
def left_pascal(n: int) -> str:
    """Left-pointing half diamond, right-aligned."""
    top = [" " * (n - i) + "*" * i for i in range(1, n + 1)]
    bottom = [" " * (n - i) + "*" * i for i in range(n - 1, 0, -1)]
    return "\n".join(top + bottom)
```
</details>

### `rhombus`

Slanted solid rhombus.

Output for `n = 5`:

```
    *****
   *****
  *****
 *****
*****
```

**How it works:** Every row is exactly `n` stars. Only the leading padding changes (`n - i`), which makes each row shift one space left.

<details><summary>Source</summary>

```python
def rhombus(n: int) -> str:
    """Slanted solid rhombus (parallelogram)."""
    return "\n".join(" " * (n - i) + "*" * n for i in range(1, n + 1))
```
</details>

### `hollow_rhombus`

Slanted rhombus outline.

Output for `n = 5`:

```
    *****
   *   *
  *   *
 *   *
*****
```

**How it works:** The rhombus with the star-gap-star rule: solid first and last rows, and `n - 2` spaces of gap in between.

<details><summary>Source</summary>

```python
def hollow_rhombus(n: int) -> str:
    """Slanted rhombus outline."""
    lines = []
    for i in range(1, n + 1):
        if i == 1 or i == n:
            lines.append(" " * (n - i) + "*" * n)
        else:
            lines.append(" " * (n - i) + "*" + " " * (n - 2) + "*")
    return "\n".join(lines)
```
</details>

### `christmas_tree`

Pyramid with a two-line trunk.

Output for `n = 5`:

```
    *
   ***
  *****
 *******
*********
    *
    *
```

**How it works:** A normal pyramid, then two extra rows with a single star at the center column (`n - 1` spaces).

<details><summary>Source</summary>

```python
def christmas_tree(n: int) -> str:
    """Pyramid with a two-line trunk."""
    lines = [" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1)]
    lines.append(" " * (n - 1) + "*")
    lines.append(" " * (n - 1) + "*")
    return "\n".join(lines)
```
</details>

## Squares and rectangles

Box shapes and grids.

### `solid_square`

Filled n x n square.

Output for `n = 5`:

```
*****
*****
*****
*****
*****
```

**How it works:** `n` rows, each `"*" * n`.

<details><summary>Source</summary>

```python
def solid_square(n: int) -> str:
    """Filled n x n square."""
    return "\n".join("*" * n for _ in range(n))
```
</details>

### `hollow_square`

Square outline.

Output for `n = 5`:

```
*****
*   *
*   *
*   *
*****
```

**How it works:** A square is a rectangle with `rows == cols`, so it simply calls `hollow_rectangle(n, n)`.

<details><summary>Source</summary>

```python
def hollow_square(n: int) -> str:
    """Square outline."""
    return hollow_rectangle(n, n)
```
</details>

### `hollow_rectangle`

Rectangle outline; `cols` defaults to `rows`.

Output for `rows = 4, cols = 9`:

```
*********
*       *
*       *
*********
```

**How it works:** Solid top row, then `rows - 2` rows of `star + (cols - 2) spaces + star`, then a solid bottom row. The `rows > 1` check stops a 1-row rectangle printing its single line twice.

<details><summary>Source</summary>

```python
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
```
</details>

### `checkerboard`

Alternating stars and spaces.

Output for `n = 5`:

```
* * *
 * *
* * *
 * *
* * *
```

**How it works:** A cell is a star when `row + col` is even. This parity trick is the standard way to make any alternating grid.

<details><summary>Source</summary>

```python
def checkerboard(n: int) -> str:
    """Alternating stars and spaces."""
    return "\n".join(
        "".join("*" if (i + j) % 2 == 0 else " " for j in range(n)).rstrip()
        for i in range(n)
    )
```
</details>

## Shapes, symbols and letters

Patterns built from diagonals and symmetry. Odd `n` gives the cleanest results where noted.

### `butterfly`

Two triangles facing outward.

Output for `n = 5`:

```
*        *
**      **
***    ***
****  ****
**********
**********
****  ****
***    ***
**      **
*        *
```

**How it works:** Each row is `i` stars, `2(n - i)` spaces, then `i` stars. The sizes go `1..n` and then `n..1`, so the two middle rows are identical.

<details><summary>Source</summary>

```python
def butterfly(n: int) -> str:
    """Two triangles facing outward (wings)."""
    lines = []
    for i in list(range(1, n + 1)) + list(range(n, 0, -1)):
        lines.append("*" * i + " " * (2 * (n - i)) + "*" * i)
    return "\n".join(lines)
```
</details>

### `hollow_butterfly`

Butterfly with hollow wings.

Output for `n = 5`:

```
*        *
**      **
* *    * *
*  *  *  *
**********
**********
*  *  *  *
* *    * *
**      **
*        *
```

**How it works:** Builds the left half from `hollow_right_triangle`, then mirrors each row with `[::-1]` and glues the halves together using `ljust` and `rjust`. The finished top half is then reversed to make the bottom.

<details><summary>Source</summary>

```python
def hollow_butterfly(n: int) -> str:
    """Butterfly whose wings are hollow triangles."""
    tri = hollow_right_triangle(n).split("\n")
    top = [t.ljust(n) + t[::-1].rjust(n) for t in tri]
    return "\n".join(top + top[::-1])
```
</details>

### `plus`

Plus sign. Best with odd `n`.

Output for `n = 5`:

```
  *
  *
*****
  *
  *
```

**How it works:** The middle row is `n` stars. Every other row is one star placed at the middle column (`n // 2` spaces in).

<details><summary>Source</summary>

```python
def plus(n: int) -> str:
    """Cross / plus sign (looks best with odd n)."""
    mid = n // 2
    return "\n".join("*" * n if i == mid else " " * mid + "*" for i in range(n))
```
</details>

### `x_pattern`

X shape. Best with odd `n`.

Output for `n = 5`:

```
*   *
 * * 
  *  
 * * 
*   *
```

**How it works:** Walks every cell of the grid and draws a star when it sits on the main diagonal (`i == j`) or the anti-diagonal (`i + j == n - 1`).

<details><summary>Source</summary>

```python
def x_pattern(n: int) -> str:
    """X shape via diagonal indexes."""
    lines = []
    for i in range(n):
        line = ""
        for j in range(n):
            line += "*" if (i == j or i + j == n - 1) else " "
        lines.append(line)
    return "\n".join(lines)
```
</details>

### `arrow`

Upward arrow. Best with odd `n`.

Output for `n = 5`:

```
  *
 ***
*****
  *
  *
```

**How it works:** A small pyramid for the head (`mid + 1` rows), then a shaft of single stars at the center column for the remaining rows.

<details><summary>Source</summary>

```python
def arrow(n: int) -> str:
    """Upward arrow: a pyramid head on a one-star shaft."""
    mid = n // 2
    lines = []
    for i in range(1, mid + 2):
        lines.append(" " * (mid + 1 - i) + "*" * (2 * i - 1))
    for _ in range(n - mid - 1):
        lines.append(" " * mid + "*")
    return "\n".join(lines)
```
</details>

### `diagonal`

A single diagonal line.

Output for `n = 5`:

```
*
 *
  *
   *
    *
```

**How it works:** One star per row, indented one more space each time.

<details><summary>Source</summary>

```python
def diagonal(n: int) -> str:
    """A single backslash-style diagonal line."""
    return "\n".join(" " * i + "*" for i in range(n))
```
</details>

### `zigzag`

Zigzag wave, `n` columns wide.

Output for `n = 9 columns, height = 3`:

```
*   *   *
 * * * *
  *   *
```

**How it works:** The row of each column follows a triangle wave with period `2 * (height - 1)`: it moves down to the last row and bounces back up. `k if k < height else period - k` produces that bounce.

<details><summary>Source</summary>

```python
def zigzag(n: int, height: int = 3) -> str:
    """Zigzag wave n columns wide and `height` rows tall."""
    period = 2 * (height - 1)
    grid = [[" "] * n for _ in range(height)]
    for col in range(n):
        k = col % period
        row = k if k < height else period - k
        grid[row][col] = "*"
    return "\n".join("".join(r).rstrip() for r in grid)
```
</details>

### `circle`

Circle of radius `n`.

Output for `n = 5`:

```
      *********
   ***         ***
 ***             ***
**                 **
**                 **
*                   *
**                 **
**                 **
 ***             ***
   ***         ***
      *********
```

**How it works:** Marks every point whose distance from the center is within 0.5 of the radius. Terminal characters are roughly twice as tall as wide, so x is scaled by 1/2 and the picture is drawn `4n + 1` characters wide to look round.

<details><summary>Source</summary>

```python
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
```
</details>

### `spiral`

Square spiral.

Output for `n = 7`:

```
*******
      *
***** *
*   * *
* *** *
*     *
*******
```

**How it works:** A walker starts at the top-left and moves forward. It turns right whenever the next cell is taken or the cell after it is already a star (which would make the lines touch). It stops after two turns in a row with no move.

<details><summary>Source</summary>

```python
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
```
</details>

### `letter_z`

Letter Z.

Output for `n = 5`:

```
*****
   *
  *
 *
*****
```

**How it works:** Solid top and bottom rows, with a single star on the anti-diagonal (`n - 1 - i` spaces) between them.

<details><summary>Source</summary>

```python
def letter_z(n: int) -> str:
    """Letter Z."""
    return "\n".join(
        "*" * n if i in (0, n - 1) else " " * (n - 1 - i) + "*" for i in range(n)
    )
```
</details>

### `letter_h`

Letter H. Best with odd `n`.

Output for `n = 5`:

```
*   *
*   *
*****
*   *
*   *
```

**How it works:** Every row is star-gap-star, except the middle row, which is fully solid to form the crossbar.

<details><summary>Source</summary>

```python
def letter_h(n: int) -> str:
    """Letter H."""
    return "\n".join(
        "*" * n if i == n // 2 else "*" + " " * (n - 2) + "*" for i in range(n)
    )
```
</details>

### `k_pattern`

Letter K. Best with odd `n`.

Output for `n = 5`:

```
*  *
* *
*
* *
*  *
```

**How it works:** The gap between the two stars is the row's distance from the middle row (`abs(i - mid)`). That distance shrinks to zero at the middle and grows again, which draws the two arms.

<details><summary>Source</summary>

```python
def k_pattern(n: int) -> str:
    """Letter K (looks best with odd n)."""
    mid = n // 2
    lines = []
    for i in range(n):
        gap = abs(i - mid)
        lines.append("*" if gap == 0 else "*" + " " * gap + "*")
    return "\n".join(lines)
```
</details>

## Numbers and letters

The same shapes, filled with digits or letters instead of stars.

### `number_triangle`

Each row counts from 1 up to the row number.

Output for `n = 5`:

```
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
```

**How it works:** A right triangle where row `i` joins the numbers `1..i`.

<details><summary>Source</summary>

```python
def number_triangle(n: int) -> str:
    """Each row counts from 1 up to the row number."""
    return "\n".join(" ".join(str(j) for j in range(1, i + 1)) for i in range(1, n + 1))
```
</details>

### `number_pyramid`

Pyramid of repeated digits (use `n <= 9`).

Output for `n = 5`:

```
    1
   2 2
  3 3 3
 4 4 4 4
5 5 5 5 5
```

**How it works:** Row `i` is the digit `i` repeated `i` times with spaces between, padded by `n - i` so it centers. The spaces between digits make row `i` exactly `2i - 1` characters wide.

<details><summary>Source</summary>

```python
def number_pyramid(n: int) -> str:
    """Centered pyramid where row i is the digit i repeated i times (n <= 9)."""
    return "\n".join(
        " " * (n - i) + " ".join(str(i) for _ in range(i)) for i in range(1, n + 1)
    )
```
</details>

### `alphabet_triangle`

Row `i` holds the first `i` letters (use `n <= 26`).

Output for `n = 5`:

```
A
AB
ABC
ABCD
ABCDE
```

**How it works:** `chr(ord("A") + j)` converts a number into a letter, so this is the number triangle in letter form.

<details><summary>Source</summary>

```python
def alphabet_triangle(n: int) -> str:
    """Row i holds the first i letters of the alphabet (n <= 26)."""
    return "\n".join(
        "".join(chr(ord("A") + j) for j in range(i)) for i in range(1, n + 1)
    )
```
</details>

### `floyd_triangle`

Consecutive integers filling a triangle.

Output for `n = 5`:

```
 1
 2  3
 4  5  6
 7  8  9 10
11 12 13 14 15
```

**How it works:** A single counter keeps increasing across rows. Each number is right-justified to the width of the biggest one (`n(n+1)/2`) so the columns line up.

<details><summary>Source</summary>

```python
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
```
</details>

### `binary_triangle`

Alternating 1s and 0s.

Output for `n = 5`:

```
1
01
101
0101
10101
```

**How it works:** Each cell is `(i + j + 1) % 2`, so the digits alternate across a row and each row starts with the opposite of the row above. Every row ends in `1`.

<details><summary>Source</summary>

```python
def binary_triangle(n: int) -> str:
    """Alternating 1s and 0s; each row starts with the opposite digit of the row above."""
    return "\n".join(
        "".join(str((i + j + 1) % 2) for j in range(1, i + 1)) for i in range(1, n + 1)
    )
```
</details>

### `pascal_triangle`

Pascal's triangle, centered.

Output for `n = 5`:

```
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
```

**How it works:** Each row starts and ends with 1, and every value in between is the sum of the two numbers above it (`zip(prev, prev[1:])`). Cell width is forced to an odd number so each row can be centered exactly, even once two-digit numbers appear.

<details><summary>Source</summary>

```python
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
```
</details>

## Fractals

### `sierpinski`

Sierpinski triangle.

Output for `n = 8`:

```
       *
      * *
     *   *
    * * * *
   *       *
  * *     * *
 *   *   *   *
* * * * * * * *
```

**How it works:** Row `i` is a row of Pascal's triangle with odd numbers marked. Instead of computing the values, it uses a bit trick: cell `j` is filled when `i & j == j`. Use a power of two for `n` to get a complete shape.

<details><summary>Source</summary>

```python
def sierpinski(n: int) -> str:
    """Sierpinski triangle: a cell is filled when (row & col) == col."""
    return "\n".join(
        " " * (n - 1 - i)
        + " ".join("*" if (i & j) == j else " " for j in range(i + 1)).rstrip()
        for i in range(n)
    )
```
</details>
