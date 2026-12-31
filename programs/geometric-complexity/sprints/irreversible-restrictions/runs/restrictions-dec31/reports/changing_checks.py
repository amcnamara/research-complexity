"""Exact checks on the plane, four distinct lines, and the zero space."""
from itertools import product

spaces = range(6)


def join(i, j):
    if i == j or j == 0:
        return i
    return j if i == 0 else 5


def meet(i, j):
    if i == j or j == 5:
        return i
    return j if i == 5 else 0


def dim(i):
    return (0, 1, 1, 1, 1, 2)[i]


def extra(i, j):
    return dim(join(i, j)) - dim(j)


def step():
    n = tight = drops = 0
    for a, x, w, y, z in product(spaces, repeat=5):
        lhs = extra(join(y, z), a)
        rhs = extra(join(x, w), a) + extra(z, w) + extra(y, join(x, z))
        assert lhs <= rhs
        n += 1
        drops += int(join(x, y) != y)
        tight += int(lhs == rhs)
    print("Transitions, losing prior readings, attaining equality", n, drops, tight)


def history():
    n = cycles = strict = reused = 0
    for x, y, z, w, u, v in product(spaces, repeat=6):
        h = join(join(w, u), v)
        outside = extra(x, w) + extra(y, join(x, u)) + extra(z, join(y, v))
        changes = extra(u, w) + extra(v, u)
        kept = dim(meet(z, h)) - dim(meet(z, w))
        assert extra(z, h) <= outside
        assert extra(z, w) == extra(z, h) + kept
        assert extra(z, w) <= outside + kept
        assert kept <= extra(h, w) <= changes
        n += 1
        cycles += int(v == w and w != u)
        strict += int(kept < changes)
        reused += int(extra(h, w) < changes)
    print("Two steps, nonconstant cycles, retained below changes, repeated charges",
          n, cycles, strict, reused)


if __name__ == "__main__":
    step()
    history()
