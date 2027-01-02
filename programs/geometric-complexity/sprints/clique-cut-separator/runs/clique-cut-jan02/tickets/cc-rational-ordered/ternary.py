"""Exact tests of the ternary description, the residual readout and the Hamming bound."""
from itertools import product, combinations
from math import comb
from boxes import Grid, g, trade, total, clique, reading, pairs


def hit(t, x):
    return g(sum(i == v for i, v in zip(t, x)))


def copy_test():
    checks = 0
    for outputs in product((0, 1), repeat=3):
        for sizes in product(range(4), repeat=6):
            copies = list(zip(sizes[::2], sizes[1::2]))
            chosen = [w for i, v in enumerate(outputs)
                      if (w := copies[i][v]-min(copies[i]))]
            fixed = sum(map(min, copies))
            u = sum(w[v] for w, v in zip(copies, outputs))
            assert u == fixed+sum(chosen)
            if fixed:
                val = (g(fixed)+(fixed-1)*sum(chosen)+sum(comb(w, 2) for w in chosen)
                       + sum(a*b for a, b in combinations(chosen, 2)))
            else:
                val = (g(len(chosen))+sum(g(w) for w in chosen)
                       + sum(a*b-1 for a, b in combinations(chosen, 2)))
            assert val == g(u)
            checks += 1
    return checks


def patterns(f, h):
    """Both possibilities given the mixed coefficient signs of one long term."""
    def read(*indices):
        return f[tuple(int(i in indices) for i in range(h))]

    mixed = {(i, j): read(i, j)-read(i)-read(j)+read() for i, j in combinations(range(h), 2)}
    active = sorted({i for e, w in mixed.items() if w for i in e})
    if active:
        i = active[0]
        for first in (0, 1):
            t = [-1]*h
            t[i] = first
            for j in active[1:]:
                t[j] = first ^ int(mixed[i, j] < 0)
            yield tuple(t)


def columns():
    grid = Grid(5, [(1, 1)]*3)
    M = grid.markers
    F = grid.fill
    h = grid.m
    checks = 0
    for t in product((-1, 0, 1), repeat=h):
        tags = [grid.ends[i, j][0] for i, j in enumerate(t) if j >= 0]
        change = total((1, trade(*M, *F[:2])),
                       *((-1, trade(l, M[0], *F[:2])) for l in tags),
                       *((1, trade(i, j, *F[:2])) for i, j in combinations(tags, 2)))
        assert all(sum(v for e, v in change.items() if i in e) == 0
                   for i in range(3*grid.r))
        Y = total((1, grid.H), (1, change))
        f = {x: reading(grid, Y, x) for x in grid.cuts}
        assert all(f[x] == hit(t, x) for x in f)
        A = frozenset(tags+F[:grid.r-len(tags)])
        correction = grid.kernel.represent(total((1, change), (-1, clique(A))))
        assert all(abs(w) < grid.B**13 for w in correction.values())
        assert total((1, grid.H), (1, pairs(correction)), (1, clique(A))) == Y
        if len(tags) >= 2:
            assert t in set(patterns(f, h))
        checks += 1
    return checks


def distance():
    # For a slot touching all selected coordinates, enforce the 2b bound on
    # each one-hit cut. Bits 0 and 1 of a label set indicate its two polarities.
    h, b = 5, 2
    count = 0
    far = 0
    for t in product((-1, 0, 1), repeat=h):
        if max(t) == -1:
            continue
        for supported in product(range(4), repeat=h):
            if any(v >= 0 and not a for v, a in zip(t, supported)):
                continue
            wrong = [int(bool(a & (1 << (1-v)))) if v >= 0 else int(bool(a))
                     for v, a in zip(t, supported)]
            if any(sum(wrong)-wrong[i]+int(bool(supported[i] & (1 << v))) > 2*b
                   for i, v in enumerate(t) if v >= 0):
                continue
            guess = tuple(-1 if a == 0 else int(not (a & 1)) for a in supported)
            d = sum(p != v for p, v in zip(guess, t))
            assert d <= 2*b+1
            far = max(far, d)
            count += 1
    return count, far


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Multiplicity identities", copy_test())
    print("Fixed-profile columns", columns())
    print("Slot patterns and largest distance after one-hit tests", *distance())
