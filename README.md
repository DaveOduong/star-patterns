# Star Patterns

**104** star, number and letter patterns in pure Python. Each one is a function that takes a size `n` and returns the pattern as a string. Every output in this file was produced by running the code, and every pattern has a short explanation of how it works.

- Python 3.10+, no dependencies
- Every drawing pattern accepts a custom `char`
- Inputs are validated with clear errors, and every pattern works from `n = 1` upward
- Comes with a command-line tool and a test suite

## Quick start

```python
from star_patterns import pyramid, hollow_diamond, floyd_triangle

print(pyramid(5))
print(hollow_diamond(4, char="#"))
print(floyd_triangle(4))
```

Every function returns a string with no trailing newline and no trailing spaces on any line, so it is safe to `print`, write to a file or compare in a test.

## Command line

```bash
python star_patterns.py pyramid 7              # draw a pattern
python star_patterns.py pyramid 7 -c '#'       # with a custom character
python star_patterns.py hollow_rectangle 4 12  # patterns with two sizes
python star_patterns.py pyramid                # no size: uses the demo size
python star_patterns.py --list                 # list every pattern by category
python star_patterns.py --all                  # print the whole gallery
```

A mistyped name gets suggestions (`pyrmid` suggests `pyramid`), and bad sizes print a one-line error instead of a traceback. If the output is wider than your terminal, a warning is printed so you know why it looks wrapped.

## Sizes, limits and edge cases

Every size must be an `int` between 1 and 500, and `char` must be a single non-space character. Anything else raises `TypeError` or `ValueError` with a message that says what was wrong.

```python
>>> pyramid(0)
ValueError: n must be at least 1, got 0
>>> pyramid(3, char="ab")
ValueError: char must be a single non-whitespace character, got 'ab'
```

Some patterns have their own limits, either because the output grows very fast or because the pattern only makes sense up to a point:

| Pattern | Limit | Why |
|---|---|---|
| `alphabet_diamond` | `n <= 26` | only 26 letters |
| `fibonacci_triangle` | `n <= 30` | the numbers grow quickly |
| `pascal_triangle` | `n <= 40` | the numbers grow quickly |
| `multiplication_table` | `n <= 50` | width grows with `n²` |
| `number_spiral` | `n <= 100` | width grows with `n²` |
| `heart`, `hollow_heart` | `n <= 100` | output is roughly 4n by 2n |
| `sierpinski_carpet` | `n <= 5` | `n` is a level; the size is `3^n` |
| `cantor_set` | `n <= 6` | `n` is a level; the width is `3^(n - 1)` |

Patterns with a true center row or column need an odd size, so for an even `n` they round **up** to the next odd number instead of drawing something lopsided: `window`, `plus`, `asterisk`, `arrow`, `down_arrow`, `chevron_right`, `chevron_left`, `chevron_up`, `chevron_down`, `concentric_diamonds`, `letter_h`, `letter_i`, `letter_k`, `letter_m`, `letter_t`, `letter_w`, `letter_y`.

## The ideas behind every pattern

Almost every pattern comes from a handful of tricks, so it helps to know them before reading the code.

1. **Loop over rows.** Each pattern is built row by row, and the row number `i` decides how many spaces and characters to print.
2. **Spaces, then characters.** A row is `" " * spaces + char * count`. Left-aligned shapes need no spaces, right-aligned ones use `n - i`, and centered ones use `n - i` spaces with `2i - 1` characters.
3. **Odd widths.** `2i - 1` produces 1, 3, 5, 7, ..., which is why pyramids end in a single-character tip and stay symmetrical.
4. **Hollow shapes are char + gap + char.** Print the first and last rows solid, and every row between as one character, the right number of spaces, and another character.
5. **Mirrored shapes reuse the top half.** Build the top half, then add it reversed (without its middle row) for the bottom half.
6. **Grids use conditions.** For X, checkerboard, letters and similar patterns, loop over every `(row, col)` cell and decide whether to draw it with a condition such as `r == c` or `(r + c) % 2 == 0`. The shared `_grid` helper does exactly this.
7. **Parity and base-3 tricks.** Checkerboards use `(r + c) % 2`, Sierpinski's triangle uses `i & j == j`, and the carpet and Cantor set look at base-3 digits.

## Contents

**Triangles** (8)

- [`right_triangle`](#right_triangle)
- [`inverted_right_triangle`](#inverted_right_triangle)
- [`mirrored_right_triangle`](#mirrored_right_triangle)
- [`inverted_mirrored_right_triangle`](#inverted_mirrored_right_triangle)
- [`hollow_right_triangle`](#hollow_right_triangle)
- [`hollow_inverted_right_triangle`](#hollow_inverted_right_triangle)
- [`hollow_mirrored_right_triangle`](#hollow_mirrored_right_triangle)
- [`hollow_inverted_mirrored_right_triangle`](#hollow_inverted_mirrored_right_triangle)

**Pyramids, diamonds and centered shapes** (23)

- [`pyramid`](#pyramid)
- [`inverted_pyramid`](#inverted_pyramid)
- [`hollow_pyramid`](#hollow_pyramid)
- [`hollow_inverted_pyramid`](#hollow_inverted_pyramid)
- [`diamond`](#diamond)
- [`hollow_diamond`](#hollow_diamond)
- [`hourglass`](#hourglass)
- [`hollow_hourglass`](#hollow_hourglass)
- [`hexagon`](#hexagon)
- [`hollow_hexagon`](#hollow_hexagon)
- [`trapezoid`](#trapezoid)
- [`inverted_trapezoid`](#inverted_trapezoid)
- [`hollow_trapezoid`](#hollow_trapezoid)
- [`right_pascal`](#right_pascal)
- [`left_pascal`](#left_pascal)
- [`hollow_right_pascal`](#hollow_right_pascal)
- [`hollow_left_pascal`](#hollow_left_pascal)
- [`rhombus`](#rhombus)
- [`hollow_rhombus`](#hollow_rhombus)
- [`christmas_tree`](#christmas_tree)
- [`layered_tree`](#layered_tree)
- [`twin_pyramids`](#twin_pyramids)
- [`house`](#house)

**Squares, rectangles and grids** (12)

- [`solid_square`](#solid_square)
- [`hollow_square`](#hollow_square)
- [`solid_rectangle`](#solid_rectangle)
- [`hollow_rectangle`](#hollow_rectangle)
- [`checkerboard`](#checkerboard)
- [`concentric_squares`](#concentric_squares)
- [`square_with_diagonals`](#square_with_diagonals)
- [`window`](#window)
- [`grid_lattice`](#grid_lattice)
- [`horizontal_stripes`](#horizontal_stripes)
- [`vertical_stripes`](#vertical_stripes)
- [`diagonal_stripes`](#diagonal_stripes)

**Shapes and symbols** (21)

- [`butterfly`](#butterfly)
- [`hollow_butterfly`](#hollow_butterfly)
- [`plus`](#plus)
- [`x_pattern`](#x_pattern)
- [`asterisk`](#asterisk)
- [`arrow`](#arrow)
- [`down_arrow`](#down_arrow)
- [`chevron_right`](#chevron_right)
- [`chevron_left`](#chevron_left)
- [`chevron_up`](#chevron_up)
- [`chevron_down`](#chevron_down)
- [`diagonal`](#diagonal)
- [`anti_diagonal`](#anti_diagonal)
- [`zigzag`](#zigzag)
- [`sine_wave`](#sine_wave)
- [`circle`](#circle)
- [`solid_circle`](#solid_circle)
- [`concentric_diamonds`](#concentric_diamonds)
- [`heart`](#heart)
- [`hollow_heart`](#hollow_heart)
- [`spiral`](#spiral)

**Letters** (17)

- [`letter_a`](#letter_a)
- [`letter_c`](#letter_c)
- [`letter_e`](#letter_e)
- [`letter_f`](#letter_f)
- [`letter_h`](#letter_h)
- [`letter_i`](#letter_i)
- [`letter_k`](#letter_k)
- [`letter_l`](#letter_l)
- [`letter_m`](#letter_m)
- [`letter_n`](#letter_n)
- [`letter_p`](#letter_p)
- [`letter_s`](#letter_s)
- [`letter_t`](#letter_t)
- [`letter_u`](#letter_u)
- [`letter_w`](#letter_w)
- [`letter_y`](#letter_y)
- [`letter_z`](#letter_z)

**Numbers and alphabets** (20)

- [`number_triangle`](#number_triangle)
- [`inverted_number_triangle`](#inverted_number_triangle)
- [`repeated_number_triangle`](#repeated_number_triangle)
- [`number_pyramid`](#number_pyramid)
- [`number_palindrome_pyramid`](#number_palindrome_pyramid)
- [`number_diamond`](#number_diamond)
- [`alphabet_triangle`](#alphabet_triangle)
- [`alphabet_repeated_triangle`](#alphabet_repeated_triangle)
- [`continuous_alphabet_triangle`](#continuous_alphabet_triangle)
- [`alphabet_pyramid`](#alphabet_pyramid)
- [`alphabet_diamond`](#alphabet_diamond)
- [`floyd_triangle`](#floyd_triangle)
- [`odd_number_triangle`](#odd_number_triangle)
- [`fibonacci_triangle`](#fibonacci_triangle)
- [`binary_triangle`](#binary_triangle)
- [`binary_checkerboard`](#binary_checkerboard)
- [`multiplication_table`](#multiplication_table)
- [`number_spiral`](#number_spiral)
- [`latin_square`](#latin_square)
- [`pascal_triangle`](#pascal_triangle)

**Fractals** (3)

- [`sierpinski`](#sierpinski)
- [`sierpinski_carpet`](#sierpinski_carpet)
- [`cantor_set`](#cantor_set)

## Triangles

Right-angled triangles in all four orientations, solid and hollow.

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

**How it works:** Row `i` is `i` characters. Nothing needs padding because the shape hugs the left edge.

<details><summary>Source</summary>

```python
def right_triangle(n: int, char: str = "*") -> str:
    """Left-aligned triangle growing downward."""
    n, c = _size(n), _char(char)
    return _out(c * i for i in range(1, n + 1))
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

**How it works:** Same rows as `right_triangle`, but the loop counts down with `range(n, 0, -1)`.

<details><summary>Source</summary>

```python
def inverted_right_triangle(n: int, char: str = "*") -> str:
    """Left-aligned triangle shrinking downward."""
    n, c = _size(n), _char(char)
    return _out(c * i for i in range(n, 0, -1))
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

**How it works:** Pad each row with `n - i` spaces before its `i` characters, so every row is `n` wide and the shape hugs the right edge.

<details><summary>Source</summary>

```python
def mirrored_right_triangle(n: int, char: str = "*") -> str:
    """Right-aligned triangle growing downward."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + c * i for i in range(1, n + 1))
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

**How it works:** The mirrored triangle with the loop reversed. Padding is still `n - i`, so the right edge stays flat while the rows shrink.

<details><summary>Source</summary>

```python
def inverted_mirrored_right_triangle(n: int, char: str = "*") -> str:
    """Right-aligned triangle shrinking downward."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + c * i for i in range(n, 0, -1))
```
</details>

### `hollow_right_triangle`

Left-aligned right triangle outline.

Output for `n = 5`:

```
*
**
* *
*  *
*****
```

**How it works:** Hollow shapes follow one rule: the first and last rows are solid, and every row between is `char + gap + char`. Here the gap is `i - 2` spaces, which is 0 on row 2, so that row is `**`. The shared helper `_hollow_row` produces each row.

<details><summary>Source</summary>

```python
def hollow_right_triangle(n: int, char: str = "*") -> str:
    """Left-aligned right triangle outline."""
    n, c = _size(n), _char(char)
    return _out(_hollow_row(i, n, c) for i in range(1, n + 1))
```
</details>

### `hollow_inverted_right_triangle`

Left-aligned inverted right triangle outline.

Output for `n = 5`:

```
*****
*  *
* *
**
*
```

**How it works:** The same `_hollow_row` helper run from `n` down to 1. The top row (`i == n`) and the tip (`i == 1`) are the solid ones.

<details><summary>Source</summary>

```python
def hollow_inverted_right_triangle(n: int, char: str = "*") -> str:
    """Left-aligned inverted right triangle outline."""
    n, c = _size(n), _char(char)
    return _out(_hollow_row(i, n, c) for i in range(n, 0, -1))
```
</details>

### `hollow_mirrored_right_triangle`

Right-aligned right triangle outline.

Output for `n = 5`:

```
    *
   **
  * *
 *  *
*****
```

**How it works:** `_hollow_row` plus `n - i` leading spaces, which pushes the outline against the right edge.

<details><summary>Source</summary>

```python
def hollow_mirrored_right_triangle(n: int, char: str = "*") -> str:
    """Right-aligned right triangle outline."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + _hollow_row(i, n, c) for i in range(1, n + 1))
```
</details>

### `hollow_inverted_mirrored_right_triangle`

Right-aligned inverted right triangle outline.

Output for `n = 5`:

```
*****
 *  *
  * *
   **
    *
```

**How it works:** The previous pattern with the rows in reverse order.

<details><summary>Source</summary>

```python
def hollow_inverted_mirrored_right_triangle(n: int, char: str = "*") -> str:
    """Right-aligned inverted right triangle outline."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + _hollow_row(i, n, c) for i in range(n, 0, -1))
```
</details>

## Pyramids, diamonds and centered shapes

Centered shapes. The core formula is `n - i` spaces followed by `2i - 1` characters.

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

**How it works:** Row `i` has `2i - 1` characters (1, 3, 5, ...) and `n - i` leading spaces to center them. Many patterns below reuse this formula.

<details><summary>Source</summary>

```python
def pyramid(n: int, char: str = "*") -> str:
    """Centered triangle growing downward."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + c * (2 * i - 1) for i in range(1, n + 1))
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

**How it works:** Row `i` has `i - 1` leading spaces (the indent grows) and `2(n - i) + 1` characters (the width shrinks).

<details><summary>Source</summary>

```python
def inverted_pyramid(n: int, char: str = "*") -> str:
    """Centered triangle shrinking downward."""
    n, c = _size(n), _char(char)
    return _out(" " * (i - 1) + c * (2 * (n - i) + 1) for i in range(1, n + 1))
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

**How it works:** Row 1 is a single character and the last row is solid (`2n - 1` wide). Rows in between are `char + (2i - 3) spaces + char`, because a centered row of width `2i - 1` has an interior two narrower than its width.

<details><summary>Source</summary>

```python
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

**How it works:** The hollow pyramid upside down: a solid top row, a one-character tip, and `char + gap + char` rows between.

<details><summary>Source</summary>

```python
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
```
</details>

### `diamond`

Solid diamond made of two mirrored pyramids.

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

**How it works:** A pyramid on top, then the same pyramid without its widest row, flipped, underneath. The bottom half uses `range(1, n)` so the widest row isn't printed twice.

<details><summary>Source</summary>

```python
def diamond(n: int, char: str = "*") -> str:
    """Solid diamond made of two mirrored pyramids."""
    n, c = _size(n), _char(char)
    top = [" " * (n - i) + c * (2 * i - 1) for i in range(1, n + 1)]
    bottom = [" " * i + c * (2 * (n - i) - 1) for i in range(1, n)]
    return _out(top + bottom)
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

**How it works:** Loops over the row sizes `1..n` and then `n-1..1`, so each size appears once going down and once coming back. Size 1 is a single character; every other row is `char + gap + char`.

<details><summary>Source</summary>

```python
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
```
</details>

### `hourglass`

Inverted pyramid stacked on top of a pyramid.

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

**How it works:** An inverted pyramid on top. The bottom half is a pyramid starting at row 2, so the single-character tip isn't printed twice.

<details><summary>Source</summary>

```python
def hourglass(n: int, char: str = "*") -> str:
    """Inverted pyramid stacked on top of a pyramid."""
    n, c = _size(n), _char(char)
    top = [" " * (i - 1) + c * (2 * (n - i) + 1) for i in range(1, n + 1)]
    bottom = [" " * (n - i) + c * (2 * i - 1) for i in range(2, n + 1)]
    return _out(top + bottom)
```
</details>

### `hollow_hourglass`

Hourglass outline, built from the two hollow pyramids.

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

**How it works:** Reuses `hollow_inverted_pyramid` for the top and `hollow_pyramid` for the bottom, dropping the bottom's first row (the tip) because the top already ends with it.

<details><summary>Source</summary>

```python
def hollow_hourglass(n: int, char: str = "*") -> str:
    """Hourglass outline, built from the two hollow pyramids."""
    n, c = _size(n), _char(char)
    top = hollow_inverted_pyramid(n, c).split("\n")
    bottom = hollow_pyramid(n, c).split("\n")[1:]  # skip the shared tip
    return "\n".join(top + bottom)
```
</details>

### `hexagon`

Solid hexagon: a widening trapezoid mirrored below itself.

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

**How it works:** A trapezoid that grows by 2 each row (`n + 2i` characters, `n - 1 - i` padding) followed by itself reversed. `top[-2::-1]` walks back up from the second-to-last row so the widest row isn't repeated.

<details><summary>Source</summary>

```python
def hexagon(n: int, char: str = "*") -> str:
    """Solid hexagon: a widening trapezoid mirrored below itself."""
    n, c = _size(n), _char(char)
    top = [" " * (n - 1 - i) + c * (n + 2 * i) for i in range(n)]
    return _out(top + top[-2::-1])
```
</details>

### `hollow_hexagon`

Hexagon outline.

Output for `n = 4`:

```
   ****
  *    *
 *      *
*        *
 *      *
  *    *
   ****
```

**How it works:** The hexagon with only its edges drawn: the top row is solid and every wider row is `char + gap + char`. Mirroring with `top[-2::-1]` makes the bottom edge solid too.

<details><summary>Source</summary>

```python
def hollow_hexagon(n: int, char: str = "*") -> str:
    """Hexagon outline."""
    n, c = _size(n), _char(char)
    top = []
    for i in range(n):
        width = n + 2 * i
        body = c * width if i == 0 else c + " " * (width - 2) + c
        top.append(" " * (n - 1 - i) + body)
    return _out(top + top[-2::-1])
```
</details>

### `trapezoid`

Solid trapezoid, narrow at the top and widening by 2 each row.

Output for `n = 4`:

```
   ****
  ******
 ********
**********
```

**How it works:** The top half of the hexagon: widths `n, n + 2, n + 4, ...` with `n - 1 - i` spaces of padding keeping it centered.

<details><summary>Source</summary>

```python
def trapezoid(n: int, char: str = "*") -> str:
    """Solid trapezoid, narrow at the top and widening by 2 each row."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - 1 - i) + c * (n + 2 * i) for i in range(n))
```
</details>

### `inverted_trapezoid`

Solid trapezoid, wide at the top and narrowing by 2 each row.

Output for `n = 4`:

```
**********
 ********
  ******
   ****
```

**How it works:** Widths start at `3n - 2` and shrink by 2 while the indent grows by 1 per row, so the slanted sides mirror `trapezoid`.

<details><summary>Source</summary>

```python
def inverted_trapezoid(n: int, char: str = "*") -> str:
    """Solid trapezoid, wide at the top and narrowing by 2 each row."""
    n, c = _size(n), _char(char)
    return _out(" " * i + c * (3 * n - 2 - 2 * i) for i in range(n))
```
</details>

### `hollow_trapezoid`

Trapezoid outline.

Output for `n = 4`:

```
   ****
  *    *
 *      *
**********
```

**How it works:** A trapezoid where the top and bottom rows are solid and rows between are `char + gap + char`.

<details><summary>Source</summary>

```python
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
```
</details>

### `right_pascal`

Right-pointing half diamond: a triangle growing, then shrinking.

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

**How it works:** A growing triangle followed by a shrinking one, both left-aligned. Tutorials often call this "Pascal" because of its shape, not because it contains numbers.

<details><summary>Source</summary>

```python
def right_pascal(n: int, char: str = "*") -> str:
    """Right-pointing half diamond: a triangle growing, then shrinking."""
    n, c = _size(n), _char(char)
    return _out([c * i for i in range(1, n + 1)] + [c * i for i in range(n - 1, 0, -1)])
```
</details>

### `left_pascal`

Left-pointing half diamond, right-aligned.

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

**How it works:** The same half diamond, right-aligned with `n - i` padding.

<details><summary>Source</summary>

```python
def left_pascal(n: int, char: str = "*") -> str:
    """Left-pointing half diamond, right-aligned."""
    n, c = _size(n), _char(char)
    rows = list(range(1, n + 1)) + list(range(n - 1, 0, -1))
    return _out(" " * (n - i) + c * i for i in rows)
```
</details>

### `hollow_right_pascal`

Right-pointing half diamond outline.

Output for `n = 5`:

```
*
**
* *
*  *
*****
*  *
* *
**
*
```

**How it works:** Top half from `hollow_right_triangle`, bottom half from `hollow_inverted_right_triangle` minus its first row, so the widest row appears only once.

<details><summary>Source</summary>

```python
def hollow_right_pascal(n: int, char: str = "*") -> str:
    """Right-pointing half diamond outline."""
    n, c = _size(n), _char(char)
    top = hollow_right_triangle(n, c).split("\n")
    bottom = hollow_inverted_right_triangle(n, c).split("\n")[1:]
    return "\n".join(top + bottom)
```
</details>

### `hollow_left_pascal`

Left-pointing half diamond outline.

Output for `n = 5`:

```
    *
   **
  * *
 *  *
*****
 *  *
  * *
   **
    *
```

**How it works:** The right-aligned versions of the same two halves, again skipping the duplicated widest row.

<details><summary>Source</summary>

```python
def hollow_left_pascal(n: int, char: str = "*") -> str:
    """Left-pointing half diamond outline."""
    n, c = _size(n), _char(char)
    top = hollow_mirrored_right_triangle(n, c).split("\n")
    bottom = hollow_inverted_mirrored_right_triangle(n, c).split("\n")[1:]
    return "\n".join(top + bottom)
```
</details>

### `rhombus`

Slanted solid rhombus (parallelogram).

Output for `n = 5`:

```
    *****
   *****
  *****
 *****
*****
```

**How it works:** Every row is exactly `n` characters. Only the leading padding (`n - i`) changes, shifting each row one space left.

<details><summary>Source</summary>

```python
def rhombus(n: int, char: str = "*") -> str:
    """Slanted solid rhombus (parallelogram)."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - i) + c * n for i in range(1, n + 1))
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

**How it works:** A rhombus with the hollow rule: solid first and last rows, and `n - 2` spaces between the edge characters on the rows in between.

<details><summary>Source</summary>

```python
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

**How it works:** A normal pyramid followed by two trunk rows: a single character at the center column (`n - 1` spaces in).

<details><summary>Source</summary>

```python
def christmas_tree(n: int, char: str = "*") -> str:
    """Pyramid with a two-line trunk."""
    n, c = _size(n), _char(char)
    lines = [" " * (n - i) + c * (2 * i - 1) for i in range(1, n + 1)]
    lines += [" " * (n - 1) + c] * 2
    return _out(lines)
```
</details>

### `layered_tree`

Christmas tree with n stacked tiers and a trunk.

Output for `n = 3 tiers`:

```
   *
  ***
   *
  ***
 *****
   *
  ***
 *****
*******
   *
   *
```

**How it works:** Tier `t` is a short pyramid with `t + 2` rows, centered inside the width of the biggest tier. Stacking tiers, each starting narrow again, gives the layered look, and two trunk rows finish it.

<details><summary>Source</summary>

```python
def layered_tree(n: int, char: str = "*") -> str:
    """Christmas tree with n stacked tiers and a trunk."""
    n, c = _size(n), _char(char)
    lines = []
    for tier in range(n):
        for r in range(tier + 2):  # each tier is one row taller than the last
            lines.append(" " * (n - r) + c * (2 * r + 1))
    lines += [" " * n + c] * 2
    return _out(lines)
```
</details>

### `twin_pyramids`

Two pyramids side by side.

Output for `n = 5`:

```
    *         *
   ***       ***
  *****     *****
 *******   *******
********* *********
```

**How it works:** Builds each pyramid row at full width with `ljust`, then prints the row twice with a space between.

<details><summary>Source</summary>

```python
def twin_pyramids(n: int, char: str = "*") -> str:
    """Two pyramids side by side."""
    n, c = _size(n), _char(char)
    width = 2 * n - 1
    rows = [(" " * (n - i) + c * (2 * i - 1)).ljust(width) for i in range(1, n + 1)]
    return _out(row + " " + row for row in rows)
```
</details>

### `house`

A house: hollow pyramid roof on a hollow body.

Output for `n = 5`:

```
    *
   * *
  *   *
 *     *
*********
*       *
*       *
*       *
*********
```

**How it works:** A hollow pyramid for the roof (its solid base doubles as the eaves), then `n - 1` rows of walls (`char + gap + char`) ending in a solid floor.

<details><summary>Source</summary>

```python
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
```
</details>

## Squares, rectangles and grids

Box shapes, nested squares and repeating grids.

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

**How it works:** `n` rows of `n` characters.

<details><summary>Source</summary>

```python
def solid_square(n: int, char: str = "*") -> str:
    """Filled n x n square."""
    n, c = _size(n), _char(char)
    return _out(c * n for _ in range(n))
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

**How it works:** A square is a rectangle with equal sides, so this simply calls `hollow_rectangle(n, n)`.

<details><summary>Source</summary>

```python
def hollow_square(n: int, char: str = "*") -> str:
    """Square outline."""
    return hollow_rectangle(n, n, char)
```
</details>

### `solid_rectangle`

Filled rectangle; cols defaults to rows.

Output for `rows = 3, cols = 9`:

```
*********
*********
*********
```

**How it works:** `rows` rows of `cols` characters. `cols` defaults to `rows`.

<details><summary>Source</summary>

```python
def solid_rectangle(rows: int, cols: int | None = None, char: str = "*") -> str:
    """Filled rectangle; cols defaults to rows."""
    rows = _size(rows, "rows")
    cols = rows if cols is None else _size(cols, "cols")
    c = _char(char)
    return _out(c * cols for _ in range(rows))
```
</details>

### `hollow_rectangle`

Rectangle outline; cols defaults to rows.

Output for `rows = 4, cols = 9`:

```
*********
*       *
*       *
*********
```

**How it works:** Uses the grid helper: a cell is drawn if it is in the first or last row or the first or last column. This also handles one-row and one-column rectangles, which the star-gap-star rule would draw too wide.

<details><summary>Source</summary>

```python
def hollow_rectangle(rows: int, cols: int | None = None, char: str = "*") -> str:
    """Rectangle outline; cols defaults to rows."""
    rows = _size(rows, "rows")
    cols = rows if cols is None else _size(cols, "cols")
    c = _char(char)
    return _grid(rows, cols, lambda r, k: r in (0, rows - 1) or k in (0, cols - 1), c)
```
</details>

### `checkerboard`

Alternating characters and spaces.

Output for `n = 5`:

```
* * *
 * *
* * *
 * *
* * *
```

**How it works:** A cell is drawn when `row + col` is even. This parity trick is the standard way to make any alternating grid.

<details><summary>Source</summary>

```python
def checkerboard(n: int, char: str = "*") -> str:
    """Alternating characters and spaces."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: (r + k) % 2 == 0, c)
```
</details>

### `concentric_squares`

Squares nested inside each other.

Output for `n = 9`:

```
*********
*       *
* ***** *
* *   * *
* * * * *
* *   * *
* ***** *
*       *
*********
```

**How it works:** A cell's distance from the nearest edge is `min(r, c, n-1-r, n-1-c)`. Drawing the cells where that distance is even gives nested square rings.

<details><summary>Source</summary>

```python
def concentric_squares(n: int, char: str = "*") -> str:
    """Squares nested inside each other."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: min(r, k, n - 1 - r, n - 1 - k) % 2 == 0, c)
```
</details>

### `square_with_diagonals`

Square outline with both diagonals drawn.

Output for `n = 5`:

```
*****
** **
* * *
** **
*****
```

**How it works:** The outline plus both diagonals: a cell is drawn when it is on an edge, on the main diagonal (`r == c`) or on the anti-diagonal (`r + c == n - 1`).

<details><summary>Source</summary>

```python
def square_with_diagonals(n: int, char: str = "*") -> str:
    """Square outline with both diagonals drawn."""
    n, c = _size(n), _char(char)
    edge = lambda r, k: r in (0, n - 1) or k in (0, n - 1)
    return _grid(n, n, lambda r, k: edge(r, k) or r == k or r + k == n - 1, c)
```
</details>

### `window`

Square outline with a cross through the middle (even n rounds up).

Output for `n = 7`:

```
*******
*  *  *
*  *  *
*******
*  *  *
*  *  *
*******
```

**How it works:** The outline plus the middle row and middle column. Even `n` is rounded up to odd so there is a true center.

<details><summary>Source</summary>

```python
def window(n: int, char: str = "*") -> str:
    """Square outline with a cross through the middle (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    edge = lambda r, k: r in (0, n - 1) or k in (0, n - 1)
    return _grid(n, n, lambda r, k: edge(r, k) or r == mid or k == mid, c)
```
</details>

### `grid_lattice`

Lattice of crossing lines with square holes.

Output for `n = 5`:

```
*****
* * *
*****
* * *
*****
```

**How it works:** A cell is drawn when its row or its column is even, leaving a regular grid of one-cell holes.

<details><summary>Source</summary>

```python
def grid_lattice(n: int, char: str = "*") -> str:
    """Lattice of crossing lines with square holes."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: r % 2 == 0 or k % 2 == 0, c)
```
</details>

### `horizontal_stripes`

Alternating full rows and blank rows.

Output for `n = 5`:

```
*****

*****

*****
```

**How it works:** Draws every row whose index is even; the other rows stay blank.

<details><summary>Source</summary>

```python
def horizontal_stripes(n: int, char: str = "*") -> str:
    """Alternating full rows and blank rows."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: r % 2 == 0, c)
```
</details>

### `vertical_stripes`

Alternating full columns and blank columns.

Output for `n = 5`:

```
* * *
* * *
* * *
* * *
* * *
```

**How it works:** Draws every column whose index is even.

<details><summary>Source</summary>

```python
def vertical_stripes(n: int, char: str = "*") -> str:
    """Alternating full columns and blank columns."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: k % 2 == 0, c)
```
</details>

### `diagonal_stripes`

Parallel diagonal lines, three cells apart.

Output for `n = 7`:

```
*  *  *
  *  *
 *  *
*  *  *
  *  *
 *  *
*  *  *
```

**How it works:** A cell is drawn when `(row + col) % 3 == 0`, which makes parallel diagonals three cells apart. Change the 3 to change the spacing.

<details><summary>Source</summary>

```python
def diagonal_stripes(n: int, char: str = "*") -> str:
    """Parallel diagonal lines, three cells apart."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: (r + k) % 3 == 0, c)
```
</details>

## Shapes and symbols

Symmetry, diagonals, curves and a few recognizable symbols.

### `butterfly`

Two triangles facing outward (wings).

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

**How it works:** Each row is `i` characters, `2(n - i)` spaces and `i` characters again. Sizes run `1..n` then `n..1`, so the two middle rows are identical.

<details><summary>Source</summary>

```python
def butterfly(n: int, char: str = "*") -> str:
    """Two triangles facing outward (wings)."""
    n, c = _size(n), _char(char)
    rows = list(range(1, n + 1)) + list(range(n, 0, -1))
    return _out(c * i + " " * (2 * (n - i)) + c * i for i in rows)
```
</details>

### `hollow_butterfly`

Butterfly whose wings are hollow triangles.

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

**How it works:** Builds the left wing from `hollow_right_triangle`, mirrors each row with `[::-1]` and joins the halves with `ljust` and `rjust`. The bottom half is the top reversed.

<details><summary>Source</summary>

```python
def hollow_butterfly(n: int, char: str = "*") -> str:
    """Butterfly whose wings are hollow triangles."""
    n, c = _size(n), _char(char)
    tri = hollow_right_triangle(n, c).split("\n")
    top = [t.ljust(n) + t[::-1].rjust(n) for t in tri]
    return _out(top + top[::-1])
```
</details>

### `plus`

Cross / plus sign (even n rounds up to odd).

Output for `n = 5`:

```
  *
  *
*****
  *
  *
```

**How it works:** The middle row is solid and every other row has one character in the middle column. Even `n` is rounded up so the cross has a true center.

<details><summary>Source</summary>

```python
def plus(n: int, char: str = "*") -> str:
    """Cross / plus sign (even n rounds up to odd)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r == mid or k == mid, c)
```
</details>

### `x_pattern`

X shape drawn with both diagonals.

Output for `n = 5`:

```
*   *
 * *
  *
 * *
*   *
```

**How it works:** A cell is drawn when it is on the main diagonal (`r == c`) or the anti-diagonal (`r + c == n - 1`).

<details><summary>Source</summary>

```python
def x_pattern(n: int, char: str = "*") -> str:
    """X shape drawn with both diagonals."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: r == k or r + k == n - 1, c)
```
</details>

### `asterisk`

Eight-armed asterisk: a plus sign over an X (even n rounds up).

Output for `n = 5`:

```
* * *
 ***
*****
 ***
* * *
```

**How it works:** The union of the plus and the X: middle row, middle column and both diagonals. Even `n` is rounded up to odd.

<details><summary>Source</summary>

```python
def asterisk(n: int, char: str = "*") -> str:
    """Eight-armed asterisk: a plus sign over an X (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r == mid or k == mid or r == k or r + k == n - 1, c)
```
</details>

### `arrow`

Upward arrow: a pyramid head on a one-character shaft (even n rounds up).

Output for `n = 5`:

```
  *
 ***
*****
  *
  *
```

**How it works:** A small pyramid for the head (`mid + 1` rows) followed by shaft rows with a single character in the middle column. Even `n` is rounded up to odd.

<details><summary>Source</summary>

```python
def arrow(n: int, char: str = "*") -> str:
    """Upward arrow: a pyramid head on a one-character shaft (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    head = [" " * (mid - i) + c * (2 * i + 1) for i in range(mid + 1)]
    shaft = [" " * mid + c] * (n - mid - 1)
    return _out(head + shaft)
```
</details>

### `down_arrow`

Downward arrow: the upward arrow flipped (even n rounds up).

Output for `n = 5`:

```
  *
  *
*****
 ***
  *
```

**How it works:** The upward arrow with its rows reversed.

<details><summary>Source</summary>

```python
def down_arrow(n: int, char: str = "*") -> str:
    """Downward arrow: the upward arrow flipped (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    return "\n".join(arrow(n, c).split("\n")[::-1])
```
</details>

### `chevron_right`

Right-pointing chevron, like '>' (even n rounds up).

Output for `n = 5`:

```
*
 *
  *
 *
*
```

**How it works:** Row `r` is indented by `mid - |r - mid|`: 0 at the top, growing to `mid` at the center, then shrinking again, which draws a `>`.

<details><summary>Source</summary>

```python
def chevron_right(n: int, char: str = "*") -> str:
    """Right-pointing chevron, like '>' (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _out(" " * (mid - abs(r - mid)) + c for r in range(n))
```
</details>

### `chevron_left`

Left-pointing chevron, like '<' (even n rounds up).

Output for `n = 5`:

```
  *
 *
*
 *
  *
```

**How it works:** The mirror of `chevron_right`: the indent is `|r - mid|`, largest at the ends and 0 in the middle, which draws a `<`.

<details><summary>Source</summary>

```python
def chevron_left(n: int, char: str = "*") -> str:
    """Left-pointing chevron, like '<' (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _out(" " * abs(r - mid) + c for r in range(n))
```
</details>

### `chevron_up`

Upward chevron, like '^' (even n rounds up).

Output for `n = 5`:

```
  *
 * *
*   *
```

**How it works:** The top half of a hollow pyramid without its base: one character at the apex, then two characters spreading outward by one column per row.

<details><summary>Source</summary>

```python
def chevron_up(n: int, char: str = "*") -> str:
    """Upward chevron, like '^' (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    rows = []
    for i in range(mid + 1):
        rows.append(" " * (mid - i) + c + ("" if i == 0 else " " * (2 * i - 1) + c))
    return _out(rows)
```
</details>

### `chevron_down`

Downward chevron, like 'v' (even n rounds up).

Output for `n = 5`:

```
*   *
 * *
  *
```

**How it works:** The upward chevron with its rows reversed.

<details><summary>Source</summary>

```python
def chevron_down(n: int, char: str = "*") -> str:
    """Downward chevron, like 'v' (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    return "\n".join(chevron_up(n, c).split("\n")[::-1])
```
</details>

### `diagonal`

A single diagonal line from top-left to bottom-right.

Output for `n = 5`:

```
*
 *
  *
   *
    *
```

**How it works:** One character per row, indented one more space each row.

<details><summary>Source</summary>

```python
def diagonal(n: int, char: str = "*") -> str:
    """A single diagonal line from top-left to bottom-right."""
    n, c = _size(n), _char(char)
    return _out(" " * i + c for i in range(n))
```
</details>

### `anti_diagonal`

A single diagonal line from top-right to bottom-left.

Output for `n = 5`:

```
    *
   *
  *
 *
*
```

**How it works:** The same line, but indented `n - 1 - i`, so it runs from the top-right down to the bottom-left.

<details><summary>Source</summary>

```python
def anti_diagonal(n: int, char: str = "*") -> str:
    """A single diagonal line from top-right to bottom-left."""
    n, c = _size(n), _char(char)
    return _out(" " * (n - 1 - i) + c for i in range(n))
```
</details>

### `zigzag`

Zigzag wave n columns wide and `height` rows tall.

Output for `n = 9 columns, height = 3`:

```
*   *   *
 * * * *
  *   *
```

**How it works:** The row of each column follows a triangle wave with period `2 * (height - 1)`: it goes down to the last row and bounces back up. `k if k < height else period - k` produces the bounce.

<details><summary>Source</summary>

```python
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
```
</details>

### `sine_wave`

Two periods of a sine wave with amplitude n (2n + 1 rows, 8n columns).

Output for `n = 3 (amplitude)`:

```
  ***         ***
 ** **       ** **
 *   **     **   *
**    **    *    **    *
       *   **     **   *
       ** **       ** **
        ***         ***
```

**How it works:** For each column, `n - n * sin(x)` gives the row (flipped so peaks point up), with `x` covering two full periods. Each column also fills the gap between its row and the previous column's row so steep sections stay connected.

<details><summary>Source</summary>

```python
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
```
</details>

### `circle`

Circle outline of radius n (x is doubled so it looks round in a terminal).

Output for `n = 5 (radius)`:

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

**How it works:** Draws every cell whose distance from the center is within 0.5 of the radius. Terminal characters are about twice as tall as wide, so the x distance is halved and the grid is `4n + 1` columns wide to look round.

<details><summary>Source</summary>

```python
def circle(n: int, char: str = "*") -> str:
    """Circle outline of radius n (x is doubled so it looks round in a terminal)."""
    n, c = _size(n), _char(char)
    return _grid(
        2 * n + 1,
        4 * n + 1,
        lambda r, k: abs(math.hypot((k - 2 * n) / 2, r - n) - n) < 0.5,
        c,
    )
```
</details>

### `solid_circle`

Filled circle of radius n.

Output for `n = 5 (radius)`:

```
       *******
    *************
  *****************
 *******************
*********************
*********************
*********************
 *******************
  *****************
    *************
       *******
```

**How it works:** The same distance test as `circle`, but drawing every cell at or inside the radius.

<details><summary>Source</summary>

```python
def solid_circle(n: int, char: str = "*") -> str:
    """Filled circle of radius n."""
    n, c = _size(n), _char(char)
    return _grid(
        2 * n + 1,
        4 * n + 1,
        lambda r, k: math.hypot((k - 2 * n) / 2, r - n) <= n + 0.25,
        c,
    )
```
</details>

### `concentric_diamonds`

Diamond rings that grow outward from the center (even n rounds up).

Output for `n = 9`:

```
    *
   * *
  * * *
 * * * *
* * * * *
 * * * *
  * * *
   * *
    *
```

**How it works:** Uses Manhattan distance `|r - mid| + |c - mid|` from the center. Cells whose distance has the same parity as `mid` form diamond rings, and the outermost ring touches all four edges. Even `n` is rounded up.

<details><summary>Source</summary>

```python
def concentric_diamonds(n: int, char: str = "*") -> str:
    """Diamond rings that grow outward from the center (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2

    def on(r, k):
        d = abs(r - mid) + abs(k - mid)
        return d <= mid and (mid - d) % 2 == 0  # outer ring always touches the edges

    return _grid(n, n, on, c)
```
</details>

### `heart`

Solid heart drawn from the heart curve; larger n gives a smoother heart.

Output for `n = 8`:

```
    *********     *********
  ************* *************
 *****************************
*******************************
*******************************
*******************************
*******************************
 *****************************
  ***************************
   *************************
    ***********************
      *******************
        ***************
           *********
              ****
```

**How it works:** Tests every cell against the heart curve `(x² + y² - 1)³ - x²y³ <= 0`. Rows and columns are scaled so the shape looks right in a terminal (about 2 columns per row), and blank margins are trimmed. Values below about 3 look blocky.

<details><summary>Source</summary>

```python
def heart(n: int, char: str = "*") -> str:
    """Solid heart drawn from the heart curve; larger n gives a smoother heart."""
    n, c = _size(n, maximum=100), _char(char)
    mask = _heart_mask(n)
    return _trim(["".join(c if cell else " " for cell in row) for row in mask])
```
</details>

### `hollow_heart`

Heart outline.

Output for `n = 8`:

```
    *********     *********
  **         ** **         **
 *             *             *
*                             *
*                             *
*                             *
*                             *
 *                           *
  *                         *
   *                       *
    **                   **
      **               **
        ***         ***
           ***    **
              ****
```

**How it works:** Computes the same filled heart, then keeps only the cells that touch at least one outside neighbor (above, below, left or right).

<details><summary>Source</summary>

```python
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
```
</details>

### `spiral`

Square spiral drawn by a walker that turns right before touching itself.

Output for `n = 9`:

```
*********
        *
******* *
*     * *
* *** * *
* *   * *
* ***** *
*       *
*********
```

**How it works:** A walker starts at the top-left and moves forward. It turns right when the next cell is taken, or when the cell after it is already drawn (which would make two lines touch). It stops after two turns in a row without moving.

<details><summary>Source</summary>

```python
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
```
</details>

## Letters

Block letters drawn on an `n x n` grid.

### `letter_a`

Letter A: two legs meeting at an apex, with a crossbar.

Output for `n = 5`:

```
    *
   * *
  *****
 *     *
*       *
```

**How it works:** Two legs start together at the apex and spread one column per row (`n - 1 - r` and `n - 1 + r`). The crossbar fills the span between them on the middle row. The letter is `2n - 1` columns wide.

<details><summary>Source</summary>

```python
def letter_a(n: int, char: str = "*") -> str:
    """Letter A: two legs meeting at an apex, with a crossbar."""
    n, c = _size(n), _char(char)
    mid = n // 2

    def on(r, k):
        left, right = n - 1 - r, n - 1 + r
        return k in (left, right) or (r == mid and left <= k <= right)

    return _grid(n, 2 * n - 1, on, c)
```
</details>

### `letter_c`

Letter C.

Output for `n = 5`:

```
*****
*
*
*
*****
```

**How it works:** A solid top row, a solid bottom row and the left column.

<details><summary>Source</summary>

```python
def letter_c(n: int, char: str = "*") -> str:
    """Letter C."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: r in (0, n - 1) or k == 0, c)
```
</details>

### `letter_e`

Letter E.

Output for `n = 5`:

```
*****
*
*****
*
*****
```

**How it works:** The C plus a solid middle row.

<details><summary>Source</summary>

```python
def letter_e(n: int, char: str = "*") -> str:
    """Letter E."""
    n, c = _size(n), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r in (0, mid, n - 1) or k == 0, c)
```
</details>

### `letter_f`

Letter F.

Output for `n = 5`:

```
*****
*
*****
*
*
```

**How it works:** An E without its bottom row.

<details><summary>Source</summary>

```python
def letter_f(n: int, char: str = "*") -> str:
    """Letter F."""
    n, c = _size(n), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r in (0, mid) or k == 0, c)
```
</details>

### `letter_h`

Letter H (even n rounds up).

Output for `n = 5`:

```
*   *
*   *
*****
*   *
*   *
```

**How it works:** The left and right columns plus a solid middle row. Even `n` is rounded up so the crossbar is centered.

<details><summary>Source</summary>

```python
def letter_h(n: int, char: str = "*") -> str:
    """Letter H (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: k in (0, n - 1) or r == mid, c)
```
</details>

### `letter_i`

Letter I with serifs (even n rounds up).

Output for `n = 5`:

```
*****
  *
  *
  *
*****
```

**How it works:** Solid top and bottom rows (the serifs) joined by the middle column. Even `n` is rounded up to odd.

<details><summary>Source</summary>

```python
def letter_i(n: int, char: str = "*") -> str:
    """Letter I with serifs (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r in (0, n - 1) or k == mid, c)
```
</details>

### `letter_k`

Letter K (even n rounds up).

Output for `n = 5`:

```
*  *
* *
*
* *
*  *
```

**How it works:** The gap between the two characters is the row's distance from the middle row, `|i - mid|`. It shrinks to 0 at the center and grows again, drawing both arms. Even `n` is rounded up.

<details><summary>Source</summary>

```python
def letter_k(n: int, char: str = "*") -> str:
    """Letter K (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    lines = []
    for i in range(n):
        gap = abs(i - mid)
        lines.append(c if gap == 0 else c + " " * gap + c)
    return _out(lines)
```
</details>

### `letter_l`

Letter L.

Output for `n = 5`:

```
*
*
*
*
*****
```

**How it works:** The left column plus a solid bottom row.

<details><summary>Source</summary>

```python
def letter_l(n: int, char: str = "*") -> str:
    """Letter L."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: k == 0 or r == n - 1, c)
```
</details>

### `letter_m`

Letter M (even n rounds up).

Output for `n = 5`:

```
*   *
** **
* * *
*   *
*   *
```

**How it works:** Left and right columns, plus both diagonals drawn on the top half only so they meet in the middle. Even `n` is rounded up.

<details><summary>Source</summary>

```python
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
```
</details>

### `letter_n`

Letter N.

Output for `n = 5`:

```
*   *
**  *
* * *
*  **
*   *
```

**How it works:** Left and right columns joined by the main diagonal.

<details><summary>Source</summary>

```python
def letter_n(n: int, char: str = "*") -> str:
    """Letter N."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: k in (0, n - 1) or r == k, c)
```
</details>

### `letter_p`

Letter P.

Output for `n = 5`:

```
*****
*   *
*****
*
*
```

**How it works:** The left column, a solid top and middle row, and the right column on the top half only.

<details><summary>Source</summary>

```python
def letter_p(n: int, char: str = "*") -> str:
    """Letter P."""
    n, c = _size(n), _char(char)
    mid = n // 2
    return _grid(
        n, n, lambda r, k: k == 0 or r in (0, mid) or (k == n - 1 and r <= mid), c
    )
```
</details>

### `letter_s`

Letter S.

Output for `n = 5`:

```
*****
*
*****
    *
*****
```

**How it works:** Solid top, middle and bottom rows, with the left column filling the top half and the right column filling the bottom half.

<details><summary>Source</summary>

```python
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
```
</details>

### `letter_t`

Letter T (even n rounds up).

Output for `n = 5`:

```
*****
  *
  *
  *
  *
```

**How it works:** A solid top row and the middle column. Even `n` is rounded up.

<details><summary>Source</summary>

```python
def letter_t(n: int, char: str = "*") -> str:
    """Letter T (even n rounds up)."""
    n, c = _odd(_size(n)), _char(char)
    mid = n // 2
    return _grid(n, n, lambda r, k: r == 0 or k == mid, c)
```
</details>

### `letter_u`

Letter U.

Output for `n = 5`:

```
*   *
*   *
*   *
*   *
*****
```

**How it works:** Left and right columns joined by a solid bottom row.

<details><summary>Source</summary>

```python
def letter_u(n: int, char: str = "*") -> str:
    """Letter U."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: k in (0, n - 1) or r == n - 1, c)
```
</details>

### `letter_w`

Letter W (even n rounds up).

Output for `n = 5`:

```
*   *
*   *
* * *
** **
*   *
```

**How it works:** An M turned upside down: both columns plus diagonals drawn on the bottom half only. Even `n` is rounded up.

<details><summary>Source</summary>

```python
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
```
</details>

### `letter_y`

Letter Y (even n rounds up).

Output for `n = 5`:

```
*   *
 * *
  *
  *
  *
```

**How it works:** Both diagonals on the top half meeting in the middle, then the middle column for the rest. Even `n` is rounded up.

<details><summary>Source</summary>

```python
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

**How it works:** Solid top and bottom rows joined by the anti-diagonal (`r + c == n - 1`).

<details><summary>Source</summary>

```python
def letter_z(n: int, char: str = "*") -> str:
    """Letter Z."""
    n, c = _size(n), _char(char)
    return _grid(n, n, lambda r, k: r in (0, n - 1) or r + k == n - 1, c)
```
</details>

## Numbers and alphabets

The same shapes filled with digits or letters instead of a drawing character. These take no `char` argument.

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

**How it works:** A right triangle where row `i` joins the numbers `1..i` with spaces.

<details><summary>Source</summary>

```python
def number_triangle(n: int) -> str:
    """Each row counts from 1 up to the row number."""
    n = _size(n)
    return _out(" ".join(str(j) for j in range(1, i + 1)) for i in range(1, n + 1))
```
</details>

### `inverted_number_triangle`

Each row counts from 1 up to the row number, with the longest row first.

Output for `n = 5`:

```
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1
```

**How it works:** The same rows in the opposite order, with the longest row first.

<details><summary>Source</summary>

```python
def inverted_number_triangle(n: int) -> str:
    """Each row counts from 1 up to the row number, with the longest row first."""
    n = _size(n)
    return _out(" ".join(str(j) for j in range(1, i + 1)) for i in range(n, 0, -1))
```
</details>

### `repeated_number_triangle`

Row i is the number i written i times.

Output for `n = 5`:

```
1
22
333
4444
55555
```

**How it works:** `str(i) * i`: the number `i` written `i` times, so row 3 is `333`.

<details><summary>Source</summary>

```python
def repeated_number_triangle(n: int) -> str:
    """Row i is the number i written i times."""
    n = _size(n)
    return _out(str(i) * i for i in range(1, n + 1))
```
</details>

### `number_pyramid`

Centered pyramid where row i is the number i repeated i times.

Output for `n = 5`:

```
    1
   2 2
  3 3 3
 4 4 4 4
5 5 5 5 5
```

**How it works:** Row `i` is the number `i` repeated `i` times with spaces between, centered. Each number is padded to an odd cell width so centering stays exact even when numbers have two or more digits.

<details><summary>Source</summary>

```python
def number_pyramid(n: int) -> str:
    """Centered pyramid where row i is the number i repeated i times."""
    n = _size(n)
    cell = len(str(n)) | 1  # odd cell width keeps centering exact
    return _out(
        " " * ((n - i) * (cell + 1) // 2) + " ".join(str(i).center(cell) for _ in range(i))
        for i in range(1, n + 1)
    )
```
</details>

### `number_palindrome_pyramid`

Centered pyramid of palindromes: 1, 121, 12321, ...

Output for `n = 5`:

```
    1
   121
  12321
 1234321
123454321
```

**How it works:** Builds `1..i` as digits, then appends the same string reversed without its last character (`left[-2::-1]`) to make a palindrome. Numbers above 9 contribute their last digit so the pyramid stays narrow.

<details><summary>Source</summary>

```python
def number_palindrome_pyramid(n: int) -> str:
    """Centered pyramid of palindromes: 1, 121, 12321, ..."""
    n = _size(n)
    return _out(" " * (n - i) + _palindrome(i) for i in range(1, n + 1))
```
</details>

### `number_diamond`

Diamond of palindromes: 1, 121, 12321, ... and back down.

Output for `n = 5`:

```
    1
   121
  12321
 1234321
123454321
 1234321
  12321
   121
    1
```

**How it works:** The palindrome pyramid followed by itself going back down, skipping the duplicated widest row.

<details><summary>Source</summary>

```python
def number_diamond(n: int) -> str:
    """Diamond of palindromes: 1, 121, 12321, ... and back down."""
    n = _size(n)
    rows = list(range(1, n + 1)) + list(range(n - 1, 0, -1))
    return _out(" " * (n - i) + _palindrome(i) for i in rows)
```
</details>

### `alphabet_triangle`

Row i holds the first i letters: A, AB, ABC, ... (wraps after Z).

Output for `n = 5`:

```
A
AB
ABC
ABCD
ABCDE
```

**How it works:** `chr(ord("A") + j)` turns a number into a letter, so this is the number triangle in letters. After Z it wraps back to A.

<details><summary>Source</summary>

```python
def alphabet_triangle(n: int) -> str:
    """Row i holds the first i letters: A, AB, ABC, ... (wraps after Z)."""
    n = _size(n)
    return _out("".join(_letter(j) for j in range(i)) for i in range(1, n + 1))
```
</details>

### `alphabet_repeated_triangle`

Row i is the i-th letter repeated i times: A, BB, CCC, ...

Output for `n = 5`:

```
A
BB
CCC
DDDD
EEEEE
```

**How it works:** Row `i` repeats the i-th letter `i` times.

<details><summary>Source</summary>

```python
def alphabet_repeated_triangle(n: int) -> str:
    """Row i is the i-th letter repeated i times: A, BB, CCC, ..."""
    n = _size(n)
    return _out(_letter(i - 1) * i for i in range(1, n + 1))
```
</details>

### `continuous_alphabet_triangle`

Letters keep running across rows: A / B C / D E F / ...

Output for `n = 5`:

```
A
B C
D E F
G H I J
K L M N O
```

**How it works:** A running letter counter carries over from row to row, like Floyd's triangle but with letters.

<details><summary>Source</summary>

```python
def continuous_alphabet_triangle(n: int) -> str:
    """Letters keep running across rows: A / B C / D E F / ..."""
    n = _size(n)
    letter = 0
    lines = []
    for i in range(1, n + 1):
        lines.append(" ".join(_letter(letter + j) for j in range(i)))
        letter += i
    return _out(lines)
```
</details>

### `alphabet_pyramid`

Centered pyramid of palindromic letters: A, ABA, ABCBA, ...

Output for `n = 5`:

```
    A
   ABA
  ABCBA
 ABCDCBA
ABCDEDCBA
```

**How it works:** Letters `A..i` followed by the same letters reversed without the peak, centered with `n - i` padding.

<details><summary>Source</summary>

```python
def alphabet_pyramid(n: int) -> str:
    """Centered pyramid of palindromic letters: A, ABA, ABCBA, ..."""
    n = _size(n)
    lines = []
    for i in range(1, n + 1):
        left = "".join(_letter(j) for j in range(i))
        lines.append(" " * (n - i) + left + left[-2::-1])
    return _out(lines)
```
</details>

### `alphabet_diamond`

Hollow diamond of letters from A out to the n-th letter (n <= 26).

Output for `n = 5`:

```
    A
   B B
  C   C
 D     D
E       E
 D     D
  C   C
   B B
    A
```

**How it works:** The letter for row `k` sits at both edges with `2k - 1` spaces between them (row 0 is a lone `A`), then the rows are mirrored. Limited to 26 because there are only 26 letters.

<details><summary>Source</summary>

```python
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
```
</details>

### `floyd_triangle`

Floyd's triangle: consecutive integers filling a triangle.

Output for `n = 5`:

```
 1
 2  3
 4  5  6
 7  8  9 10
11 12 13 14 15
```

**How it works:** A single counter keeps increasing across rows. Each number is right-justified to the width of the largest one (`n(n + 1) / 2`) so the columns line up.

<details><summary>Source</summary>

```python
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
```
</details>

### `odd_number_triangle`

Odd numbers 1, 3, 5, ... filling a triangle.

Output for `n = 5`:

```
 1
 3  5
 7  9 11
13 15 17 19
21 23 25 27 29
```

**How it works:** Floyd's triangle with the sequence swapped for the odd numbers `2k + 1`.

<details><summary>Source</summary>

```python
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
```
</details>

### `fibonacci_triangle`

Fibonacci numbers filling a triangle (n <= 30).

Output for `n = 5`:

```
  1
  1   2
  3   5   8
 13  21  34  55
 89 144 233 377 610
```

**How it works:** Floyd's triangle again, filled with Fibonacci numbers. Limited to `n <= 30` because the numbers grow quickly.

<details><summary>Source</summary>

```python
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
```
</details>

### `binary_triangle`

Alternating 1s and 0s in a triangle; every row ends in 1.

Output for `n = 5`:

```
1
01
101
0101
10101
```

**How it works:** Each cell is `(i + j + 1) % 2`, so digits alternate within a row and each row starts with the opposite digit of the row above. Every row ends in `1`.

<details><summary>Source</summary>

```python
def binary_triangle(n: int) -> str:
    """Alternating 1s and 0s in a triangle; every row ends in 1."""
    n = _size(n)
    return _out(
        "".join(str((i + j + 1) % 2) for j in range(1, i + 1)) for i in range(1, n + 1)
    )
```
</details>

### `binary_checkerboard`

Square of alternating 1s and 0s.

Output for `n = 5`:

```
10101
01010
10101
01010
10101
```

**How it works:** The same parity trick as `checkerboard`, printing `1` and `0` instead of characters and spaces.

<details><summary>Source</summary>

```python
def binary_checkerboard(n: int) -> str:
    """Square of alternating 1s and 0s."""
    n = _size(n)
    return _out("".join(str((r + k + 1) % 2) for k in range(n)) for r in range(n))
```
</details>

### `multiplication_table`

n x n multiplication table with aligned columns (n <= 50).

Output for `n = 5`:

```
 1  2  3  4  5
 2  4  6  8 10
 3  6  9 12 15
 4  8 12 16 20
 5 10 15 20 25
```

**How it works:** Cell `(r, c)` is `r * c`, right-justified to the width of the largest product.

<details><summary>Source</summary>

```python
def multiplication_table(n: int) -> str:
    """n x n multiplication table with aligned columns (n <= 50)."""
    n = _size(n, maximum=50)
    width = len(str(n * n))
    return _out(
        " ".join(str(r * k).rjust(width) for k in range(1, n + 1)) for r in range(1, n + 1)
    )
```
</details>

### `number_spiral`

Numbers 1..n*n arranged in a clockwise spiral (n <= 100).

Output for `n = 5`:

```
 1  2  3  4  5
16 17 18 19  6
15 24 25 20  7
14 23 22 21  8
13 12 11 10  9
```

**How it works:** Fills the grid clockwise: across the top, down the right side, back along the bottom and up the left side, then shrinks the boundaries inward and repeats.

<details><summary>Source</summary>

```python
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
```
</details>

### `latin_square`

Each row is the previous row rotated left by one.

Output for `n = 5`:

```
1 2 3 4 5
2 3 4 5 1
3 4 5 1 2
4 5 1 2 3
5 1 2 3 4
```

**How it works:** Cell `(r, c)` is `(r + c) % n + 1`, so each row is the previous row rotated left by one. Every number appears exactly once in every row and column.

<details><summary>Source</summary>

```python
def latin_square(n: int) -> str:
    """Each row is the previous row rotated left by one."""
    n = _size(n)
    width = len(str(n))
    return _out(
        " ".join(str((r + k) % n + 1).rjust(width) for k in range(n)) for r in range(n)
    )
```
</details>

### `pascal_triangle`

Pascal's triangle, centered (n <= 40).

Output for `n = 5`:

```
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
```

**How it works:** Each row begins and ends with 1, and each middle value is the sum of the two above it (`zip(prev, prev[1:])`). The cell width is forced odd so rows center exactly even with multi-digit numbers. Limited to 40 rows.

<details><summary>Source</summary>

```python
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
```
</details>

## Fractals

Patterns that repeat at every scale.

### `sierpinski`

Sierpinski triangle with n rows (use a power of two for a complete shape).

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

**How it works:** Row `i` is a row of Pascal's triangle with the odd numbers marked. Instead of computing the values it uses a bit trick: cell `j` is drawn when `i & j == j`. Use a power of two for `n` to get a complete shape.

<details><summary>Source</summary>

```python
def sierpinski(n: int, char: str = "*") -> str:
    """Sierpinski triangle with n rows (use a power of two for a complete shape)."""
    n, c = _size(n), _char(char)
    return _out(
        " " * (n - 1 - i) + " ".join(c if (i & j) == j else " " for j in range(i + 1))
        for i in range(n)
    )
```
</details>

### `sierpinski_carpet`

Sierpinski carpet at recursion level n (size 3^n; n <= 5).

Output for `n = 2 (level)`:

```
*********
* ** ** *
*********
***   ***
* *   * *
***   ***
*********
* ** ** *
*********
```

**How it works:** A cell is a hole if, in base 3, there is a digit position where both its row digit and column digit are 1. The grid is `3^n` wide, so `n` is the recursion level, not the size.

<details><summary>Source</summary>

```python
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
```
</details>

### `cantor_set`

Cantor set: a line repeatedly losing its middle third (n levels, n <= 6).

Output for `n = 4 (levels)`:

```
***************************
*********         *********
***   ***         ***   ***
* *   * *         * *   * *
```

**How it works:** Each row removes the middle third of every remaining segment. A column survives row `k` if none of its first `k` base-3 digits equals 1. The width is `3^(n - 1)`.

<details><summary>Source</summary>

```python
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
```
</details>

## Development

```bash
python -m unittest -v          # run the tests
python build_readme.py         # regenerate this README
```

The tests sweep every pattern across sizes 1 to 12 and check for crashes, stray whitespace and blank rows. They also check exact outputs, symmetry, character counts, input validation and the command line, and they fail if this README is out of date.

**To add a pattern:**

1. Write the function in `star_patterns.py`. Start with `n, c = _size(n), _char(char)` to get validation, and return `_out(...)` or `_grid(...)`.
2. Add its name to a category in `CATEGORIES`, and a demo size to `DEMO_ARGS` if `5` isn't right for it.
3. Add an entry to `META` in `build_readme.py` explaining how it works.
4. Run `python build_readme.py`, then the tests.
