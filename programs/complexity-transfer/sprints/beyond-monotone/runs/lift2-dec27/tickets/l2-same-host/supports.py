"""Finite support, translation and projection checks on a triangle."""
from itertools import product

V = range(3)
E = range(3)
edges = ((0, 1), (0, 2), (1, 2))
stars = [sum(1 << j for j, e in enumerate(edges) if v in e) for v in V]
ports = tuple((v, x) for v in V for x in range(8) if not x & ~stars[v])


def row(x):
    return {(v, x & stars[v]) for v in V}


def column(d, r):
    return {(v, x) for v, x in ports if ((x & d).bit_count() ^ (r >> v)) & 1 == 0}


def incidence(x):
    return sum(((x & star).bit_count() & 1) << v for v, star in enumerate(stars))


def project(z, active, pins=0, selection=0, fixed=0, saved=0):
    seen = {(v, x & active) for v, x in z
            if not (x ^ selection) & pins & stars[v]}
    return {(v, x) for v, x in ports if (v, x & active) in seen
            and not (x ^ saved) & fixed & stars[v]}


def check():
    demands = (1, 2, 4, 7)
    cols = [(d, r) for d in range(8) for r in demands]
    # Every nonempty edge set of this graph has just one nontrivial component.
    canonical = [(d, r) for d, r in cols if
                 (not d and r.bit_count() == 1) or
                 (d and all(not (r >> v) & 1 or d & stars[v] for v in V))]
    generated = set()
    for t in product((0, 1), repeat=6):
        actual = {(v, x) for v, x in ports
                  if sum(t[2 * j + ((x >> j) & 1)] for j in E if v in edges[j]) % 2
                  == (v == 0)}
        generated.add(frozenset(actual))
    assert generated == {frozenset(column(*c)) for c in cols}
    for c in cols:
        assert any(column(*c) <= column(*z) for z in canonical)
    for d, r in canonical:
        orbit = []
        for a in range(8):
            shifted = {(v, x ^ (a & stars[v])) for v, x in column(d, r)}
            z = d, r ^ incidence(d & a)
            assert shifted == column(*z)
            orbit.append(z)
        target = {(d, w) for a, w in canonical if a == d and (d or w == r)}
        assert set(orbit) == target
        assert len(set(map(orbit.count, target))) == 1

    pos = neg = 0
    for A in range(8):
        for d, r in cols:
            if not d & ~A:
                assert project(column(d, r), A) == column(d, r)
        for B in range(8):
            h = A & B
            for saved in range(8):
                if saved & ~A:
                    continue
                cap = project(row(saved), A)
                for x in range(8):
                    image = project(row(x), B & ~A, h, x, A, saved)
                    assert row((x & ~A) | saved) <= image <= cap
                    pos += 1
                for d, r in cols:
                    if d & ~B:
                        continue
                    for pin in range(8):
                        if pin & ~h:
                            continue
                        adjusted = r ^ incidence(d & pin)
                        assert adjusted.bit_count() % 2
                        image = project(column(d, r), B & ~A, h, pin, A, saved)
                        assert image <= cap
                        assert image <= column(d & ~A, adjusted)
                        neg += 1
    print("raw column pairs", len(cols), "canonical", len(canonical),
          "translations", 8 * len(canonical), "positive slices", pos,
          "negative slices", neg)


if __name__ == "__main__":
    check()
