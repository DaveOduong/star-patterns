## Star Patterns

A gallery of **26** star patterns in Python, rendered at `n = 5`.

> Generated from [`star_patterns.py`](star_patterns.py). Don't edit this file by hand — run `python generate_readme.py`.

## Contents

1. [`right_triangle`](#right_triangle)
2. [`inverted_right_triangle`](#inverted_right_triangle)
3. [`mirrored_right_triangle`](#mirrored_right_triangle)
4. [`inverted_mirrored_right_triangle`](#inverted_mirrored_right_triangle)
5. [`pyramid`](#pyramid)
6. [`inverted_pyramid`](#inverted_pyramid)
7. [`diamond`](#diamond)
8. [`hollow_diamond`](#hollow_diamond)
9. [`hourglass`](#hourglass)
10. [`solid_square`](#solid_square)
11. [`hollow_square`](#hollow_square)
12. [`hollow_rectangle`](#hollow_rectangle)
13. [`hollow_pyramid`](#hollow_pyramid)
14. [`hollow_inverted_pyramid`](#hollow_inverted_pyramid)
15. [`hollow_right_triangle`](#hollow_right_triangle)
16. [`hollow_inverted_right_triangle`](#hollow_inverted_right_triangle)
17. [`butterfly`](#butterfly)
18. [`plus`](#plus)
19. [`x_pattern`](#x_pattern)
20. [`arrow`](#arrow)
21. [`christmas_tree`](#christmas_tree)
22. [`right_pascal`](#right_pascal)
23. [`left_pascal`](#left_pascal)
24. [`rhombus`](#rhombus)
25. [`hollow_rhombus`](#hollow_rhombus)
26. [`k_pattern`](#k_pattern)

## `right_triangle`

```
*
**
***
****
*****
```

<details><summary>source</summary>

```python
def right_triangle(n: int) -> str:
    """Right-aligned triangle growing downward."""
    return "\n".join("*" * i for i in range(1, n + 1))
```
</details>

## `inverted_right_triangle`

```
*****
****
***
**
*
```

<details><summary>source</summary>

```python
def inverted_right_triangle(n: int) -> str:
    """Right triangle shrinking downward."""
    return "\n".join("*" * i for i in range(n, 0, -1))
```
</details>

## `mirrored_right_triangle`

```
    *
   **
  ***
 ****
*****
```

<details><summary>source</summary>

```python
def mirrored_right_triangle(n: int) -> str:
    """Left-padded triangle (grows downward, right-aligned)."""
    return "\n".join(" " * (n - i) + "*" * i for i in range(1, n + 1))
```
</details>

## `inverted_mirrored_right_triangle`

```
*****
 ****
  ***
   **
    *
```

<details><summary>source</summary>

```python
def inverted_mirrored_right_triangle(n: int) -> str:
    """Right-aligned triangle shrinking downward."""
    return "\n".join(" " * (n - i) + "*" * i for i in range(n, 0, -1))
```
</details>

## `pyramid`

```
    *
   ***
  *****
 *******
*********
```

<details><summary>source</summary>

```python
def pyramid(n: int) -> str:
    """Centered triangle growing downward."""
    return "\n".join(" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1))
```
</details>

## `inverted_pyramid`

```
*********
 *******
  *****
   ***
    *
```

<details><summary>source</summary>

```python
def inverted_pyramid(n: int) -> str:
    """Centered triangle shrinking downward."""
    return "\n".join(" " * (i - 1) + "*" * (2 * (n - i) + 1) for i in range(1, n + 1))
```
</details>

## `diamond`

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

<details><summary>source</summary>

```python
def diamond(n: int) -> str:
    """Solid diamond made of two mirrored pyramids."""
    top = [" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1)]
    bottom = [" " * i + "*" * (2 * (n - i) - 1) for i in range(1, n)]
    return "\n".join(top + bottom)
```
</details>

## `hollow_diamond`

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

<details><summary>source</summary>

```python
def hollow_diamond(n: int) -> str:
    """Diamond outline (hollow middle)."""
    lines = []
    for i in range(1, n + 1):
        if i == 1:
            lines.append(" " * (n - i) + "*")
        else:
            lines.append(" " * (n - i) + "*" + " " * (2 * i - 3) + "*")
    for i in range(n - 1, 0, -1):
        if i == 1:
            lines.append(" " * (n - i) + "*")
        else:
            lines.append(" " * (n - i) + "*" + " " * (2 * i - 3) + "*")
    return "\n".join(lines)
```
</details>

## `hourglass`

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

<details><summary>source</summary>

```python
def hourglass(n: int) -> str:
    """Inverted pyramid stacked on top of a pyramid."""
    top = [" " * (i - 1) + "*" * (2 * (n - i) + 1) for i in range(1, n + 1)]
    bottom = [" " * (n - i) + "*" * (2 * i - 1) for i in range(2, n + 1)]
    return "\n".join(top + bottom)
```
</details>

## `solid_square`

```
*****
*****
*****
*****
*****
```

<details><summary>source</summary>

```python
def solid_square(n: int) -> str:
    """Filled n x n square."""
    return "\n".join("*" * n for _ in range(n))
```
</details>

## `hollow_square`

```
*****
*   *
*   *
*   *
*****
```

<details><summary>source</summary>

```python
def hollow_square(n: int) -> str:
    """Square outline."""
    lines = ["*" * n]
    for _ in range(n - 2):
        lines.append("*" + " " * (n - 2) + "*")
    if n > 1:
        lines.append("*" * n)
    return "\n".join(lines)
```
</details>

## `hollow_rectangle`

```
*****
*   *
*   *
*   *
*****
```

<details><summary>source</summary>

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

## `hollow_pyramid`

```
    *
   * *
  *   *
 *     *
*********
```

<details><summary>source</summary>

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

## `hollow_inverted_pyramid`

```
*********
 *     *
  *   *
   * *
    *
```

<details><summary>source</summary>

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

## `hollow_right_triangle`

```
*
* *
*  *
*   *
*****
```

<details><summary>source</summary>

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

## `hollow_inverted_right_triangle`

```
*****
*   *
*  *
* *
*
```

<details><summary>source</summary>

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

## `butterfly`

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

<details><summary>source</summary>

```python
def butterfly(n: int) -> str:
    """Two triangles facing outward (wings)."""
    lines = []
    for i in range(1, n + 1):
        lines.append("*" * i + " " * (2 * (n - i)) + "*" * i)
    for i in range(n, 0, -1):
        lines.append("*" * i + " " * (2 * (n - i)) + "*" * i)
    return "\n".join(lines)
```
</details>

## `plus`

```
  *
  *
*****
  *
  *
```

<details><summary>source</summary>

```python
def plus(n: int) -> str:
    """Cross / plus sign."""
    mid = n // 2
    return "\n".join("*" * n if i == mid else " " * mid + "*" for i in range(n))
```
</details>

## `x_pattern`

```
*   *
 * *
  *
 * *
*   *
```

<details><summary>source</summary>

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

## `arrow`

```
  *
 ***
*****
  *
  *
```

<details><summary>source</summary>

```python
def arrow(n: int) -> str:
    """Upward arrow."""
    mid = n // 2
    lines = []
    for i in range(1, mid + 2):
        lines.append(" " * (mid + 1 - i) + "*" * (2 * i - 1))
    for _ in range(n - mid - 1):
        lines.append(" " * mid + "*")
    return "\n".join(lines)
```
</details>

## `christmas_tree`

```
    *
   ***
  *****
 *******
*********
    *
    *
```

<details><summary>source</summary>

```python
def christmas_tree(n: int) -> str:
    """Pyramid with a two-line trunk."""
    lines = [" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1)]
    lines.append(" " * (n - 1) + "*")
    lines.append(" " * (n - 1) + "*")
    return "\n".join(lines)
```
</details>

## `right_pascal`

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

<details><summary>source</summary>

```python
def right_pascal(n: int) -> str:
    """Right half-diamond (Pascal-style)."""
    top = ["*" * i for i in range(1, n + 1)]
    bottom = ["*" * i for i in range(n - 1, 0, -1)]
    return "\n".join(top + bottom)
```
</details>

## `left_pascal`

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

<details><summary>source</summary>

```python
def left_pascal(n: int) -> str:
    """Left half-diamond, right-aligned."""
    top = [" " * (n - i) + "*" * i for i in range(1, n + 1)]
    bottom = [" " * (n - i) + "*" * i for i in range(n - 1, 0, -1)]
    return "\n".join(top + bottom)
```
</details>

## `rhombus`

```
    *****
   *****
  *****
 *****
*****
```

<details><summary>source</summary>

```python
def rhombus(n: int) -> str:
    """Slanted solid rhombus."""
    return "\n".join(" " * (n - i) + "*" * n for i in range(1, n + 1))
```
</details>

## `hollow_rhombus`

```
    *****
   *   *
  *   *
 *   *
*****
```

<details><summary>source</summary>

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

## `k_pattern`

```
*  *
* *
*
* *
*  *
```

<details><summary>source</summary>

```python
def k_pattern(n: int) -> str:
    """Letter K."""
    lines = []
    mid = (n - 1) / 2
    for i in range(n):
        spaces = abs(i - mid)
        lines.append("*" if spaces == 0 else "*" + " " * int(spaces) + "*")
    return "\n".join(lines)
```
</details>
