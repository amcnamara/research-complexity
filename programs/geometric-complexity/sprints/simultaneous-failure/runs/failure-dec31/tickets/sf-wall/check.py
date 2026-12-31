"""Finite checks of the flag argument. No optimization routines or floating point."""

from collections import defaultdict
from itertools import combinations, product


def features(n):
    return tuple((i,) for i in range(n)) + tuple(combinations(range(n), 2))


def display(x):
    return tuple(x) + tuple(x[i] * x[j] for i, j in combinations(range(len(x)), 2))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def terminal_projection(words, n):
    # Keep one original word above each distinct projection.
    rep = {x: x for x in words}
    live = tuple(range(n))
    while True:
        for block in features(len(live)):
            rest = tuple(i for i in range(len(live)) if i not in block)
            fibers = defaultdict(dict)
            for x, old in rep.items():
                fibers[tuple(x[i] for i in rest)][tuple(x[i] for i in block)] = old
            if max(map(len, fibers.values())) < 2 ** len(block):
                assert 4 * len(rep) <= 3 * (2 ** len(block)) * len(fibers)
                rep = {k: next(iter(f.values())) for k, f in fibers.items()}
                live = tuple(live[i] for i in rest)
                break
        else:
            return live, rep


def integral_units(live, rep, n):
    projected = features(len(live))
    old = features(n)
    idx = {p: old.index(tuple(live[i] for i in p)) for p in projected}
    units = {}
    for p in reversed(projected):
        i = p[0]
        for x in rep:
            if any(x[j] for j in p):
                continue
            corners = [tuple(a + int(j in s) for j, a in enumerate(x))
                       for r in range(len(p) + 1) for s in combinations(p, r)]
            if all(y in rep for y in corners):
                break
        else:
            raise AssertionError("missing strong shattering witness")
        values = [display(rep[y]) for y in corners]
        u = sub(values[-1], values[0])
        if len(p) == 2:
            u = sub(sub(values[3], values[2]), sub(values[1], values[0]))
        else:
            for j, a in enumerate(x):
                if a:
                    u = sub(u, units[tuple(sorted((i, j)))])
        assert all(u[idx[q]] == (p == q) for q in projected)
        assert max(map(abs, u)) <= 2 * n
        units[p] = u

    kept = set(idx.values())
    residual = [i for i in range(len(old)) if i not in kept]
    assert len(residual) <= n * (n - len(live))
    for x in product((0, 1), repeat=n):
        v = display(x)
        z = [v[i] - sum(v[idx[p]] * units[p][i] for p in projected) for i in residual]
        assert all(abs(a) <= 1 + 2 * n * len(old) for a in z)


def density_check(n):
    cube = list(product((0, 1), repeat=n))
    counts = [0] * (n + 1)
    checked = set()
    for mask in range(1, 1 << len(cube)):
        words = [x for i, x in enumerate(cube) if mask >> i & 1]
        h = n - (len(words).bit_length() - 1)
        live, rep = terminal_projection(words, n)
        assert n - len(live) <= 6 * h
        counts[n - len(live)] += 1
        signature = live, tuple(rep.items())
        if signature not in checked:
            integral_units(live, rep, n)
            checked.add(signature)
    print(f"{sum(counts)} families, deletions 0 through {n}: {counts}")


def oriented(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def flag_check():
    # Section t=1 of the square cone, cut by the positive octant.
    square = [(1, -1), (3, 1), (1, 3), (-1, 1)]
    section = [(0, 0), (2, 0), (3, 1), (1, 3), (0, 2)]
    basis = list(combinations(square, 3))
    traces = defaultdict(set)
    for i, p in enumerate(section):
        for step in (-1, 1):
            q = section[(i + step) % len(section)]
            # A tiny step from the ray toward the adjacent ray, then toward the center.
            # The three samples span the line, the side and the plane in turn.
            u = sub(q, p)
            v = sub((1, 1), p)
            for j, tri in enumerate(basis):
                def fits(a, b):
                    # Lexicographic sign of the three exact coefficients.
                    d = sub(b, a)
                    return (oriented(a, b, p), oriented((0, 0), d, u),
                            oriented((0, 0), d, v)) >= (0, 0, 0)

                if all(fits(tri[l - 1], tri[l]) for l in range(3)):
                    traces[j].add((i, step))
    assert len(set().union(*traces.values())) == 10
    assert max(map(len, traces.values())) < 10
    assert any(len(f | g) == 10 for f, g in combinations(traces.values(), 2))
    print("Ten flags, counts per basis:", [len(traces[i]) for i in range(4)])


if __name__ == "__main__":
    density_check(4)
    flag_check()
