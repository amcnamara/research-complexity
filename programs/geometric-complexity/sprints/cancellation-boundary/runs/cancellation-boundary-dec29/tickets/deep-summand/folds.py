"""Exact replay of the support fold and its blocked signed implementation."""

from fractions import Fraction
from itertools import product


def fold(x, y, top, steps):
    offset = 0
    for j in range(top, top - steps, -1):
        length = 1 << j
        hinge = max(0, x + length * y)
        offset += length * hinge
        x -= 2 * hinge
    return x, offset


def branch_lines(top, steps):
    # (s, b, c, d) sends (x, y) to (sx+by, cx+dy).
    current = {(1, 0, 0, 0)}
    roots = set()
    for j in range(top, top - steps, -1):
        length = 1 << j
        updated = set(current)
        for s, b, c, d in current:
            assert abs(s) == 1
            roots.add(-s * (b + length))
            updated.add(
                (-s, -b - 2 * length, c + length * s, d + length * (b + length))
            )
        current = updated
    return roots, current


def hinges(top, steps, sign):
    """Piecewise homogeneous interpolation on y of fixed sign."""
    roots, _ = branch_lines(top, steps)
    knots = sorted({r * sign for r in roots})
    assert knots

    def values(x):
        return fold(x, sign, top, steps)

    base = knots[0] - 1
    slope = [a - b for a, b in zip(values(base), values(base - 1))]
    terms = [(s, v - base * s) for s, v in zip(slope, values(base))]
    jumps = []
    for r in knots:
        # All candidate roots are integral. No interior root in (r,r+1).
        right = [a - b for a, b in zip(values(r + 1), values(r))]
        jumps.append((r, tuple(a - b for a, b in zip(right, slope))))
        slope = right

    def evaluate(x, z):
        output = [s * x + b * z for s, b in terms]
        for r, delta in jumps:
            h = max(0, x - r * z)
            for i in range(2):
                output[i] += delta[i] * h
        return tuple(output)

    return evaluate


def compile_blocks(p, width):
    blocks = []
    for j in range(p, 0, -width):
        r = min(width, j)
        blocks.append((hinges(j, r, 1), hinges(j, r, -1)))

    def evaluate(x, y):
        acc = 0
        for plus, minus in blocks:
            upper = plus(x, max(y, 0))
            lower = minus(x, max(-y, 0))
            seam = plus(x, 0)
            x, offset = (a + b - c for a, b, c in zip(upper, lower, seam))
            acc += offset
        return acc + max(0, x + y)

    return evaluate


def winners(x, y, n):
    if n == 1:
        return {i for i in (0, 1) if i * (x + y) == max(0, x + y)}
    h = x + n * y
    prev = winners(x - 2 * max(0, h), y, n // 2)
    return (prev if h <= 0 else set()) | ({n - i for i in prev} if h >= 0 else set())


def check():
    points, ties, blocked, triplets = 0, 0, 0, 0
    for p in range(1, 9):
        n = 1 << p
        nets = [compile_blocks(p, w) for w in {1, p, p.bit_length()}]
        # Every quadratic tie with y=-1, both signs, and y=0.
        tests = set(product(range(-8, 9), range(-4, 5)))
        tests.update((x, -1) for x in range(2 * n + 1))
        tests.update(
            (Fraction(x, 3), Fraction(y, 5)) for x, y in product(range(-4, 5), repeat=2)
        )
        for x, y in tests:
            values = [i * x + i * i * y for i in range(n + 1)]
            optimum = max(values)
            best = {i for i, v in enumerate(values) if v == optimum}
            assert winners(x, y, n) == best
            for net in nets:
                assert net(x, y) == optimum
                blocked += 1
            ties += len(best) > 1
            points += 1
        for scale in (1, 3):
            for plus_segment in (0, 1):
                grid = []
                for j in range(n + 1):
                    u, v = scale * (2 * j - n + 1), scale
                    val = nets[0](u + (n - 1) * v, -v)
                    assert val == scale * j * j
                    assert (u == v) == (j == n // 2)
                    grid.append(val + plus_segment * max(u, v))
                for a, b, c in zip(grid, grid[1:], grid[2:]):
                    assert a + c - 2 * b >= 2 * scale
                    triplets += 1
                # Loss of strict inequality at half the gap parameter.
                for j in range(1, n, 2):
                    assert (
                        grid[j - 1] + grid[j + 1] - 2 * grid[j] == 2 * scale or n == 2
                    )
    print(
        f"{points} directions, {ties} tied, {blocked} blocked values, {triplets} second differences"
    )


if __name__ == "__main__":
    check()
