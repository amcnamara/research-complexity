"""Finite replays for the one-isolate count, using the historical graph reader."""

from collections import Counter
from dataclasses import replace
from fractions import Fraction
from hashlib import sha256
from itertools import accumulate, product
from pathlib import Path
from random import Random
import sys

# Pin the graph interface at 96da699c. replay.py itself pins the upstream fixtures.
old = (Path(__file__).resolve().parents[5] / "bounded-invariance" / "runs"
       / "logic-dec27" / "tickets" / "logic-clock-squares")
for f, digest in (
    ("replay", "41a1921e6d76802a5478d8f53781a438df3962a733fdaba9a7423a1792ed392a"),
    ("pointed", "6b46a8c73b647fab7add5e50482c51a9070661d7c2565e3a117b1e2a8e171565"),
):
    assert sha256((old / (f + ".py")).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(old))
from replay import fixture, graph, labels, positions, rule, size, voters
from squares import digits, local_digits


def weight(src, dst):
    choices = 0
    for p, q in ((2, 1), (1, 3)):
        sums = list(accumulate((p*u - q*v for u, v in zip(src, dst)), initial=0))
        choices += max(0, 4 - (max(sums) - min(sums)))
    return choices


def decorations(w):
    words = list(product(range(1, 7), repeat=w))
    ways = [1] * len(words)
    for _ in range(w - 1):
        ways = [sum(a * weight(src, dst) for src, a in zip(words, ways))
                for dst in words]
    return sum(ways) * 2 * 4**(w+1)


def direct_two():
    # Generate a first row, solve for the second digits, then count final fields.
    pairs = ((2, 1), (1, 3))
    n = 0
    for (d, e), (p, q), (a, b, c) in product(product(range(1, 7), repeat=2),
                                             pairs, product(range(-1, 3), repeat=3)):
        x, r = divmod(p*d - b + a, q)
        y, s = divmod(p*e - c + b, q)
        if r or s or min(x, y) < 1 or max(x, y) > 6:
            continue
        for (u, v), (l, m, h) in product(pairs, product(range(-1, 3), repeat=3)):
            assert local_digits([[(d, p, q, a, b), (e, p, q, b, c)],
                                 [(x, u, v, l, m), (y, u, v, m, h)]])
            n += 1
    return n


def peaks(w):
    a = Fraction(1)
    rows = []
    for j in range(w-1):
        if 3 < a <= 5:
            rows.append(j)
        a = 2*a if a <= 3 else a/3
    assert len(rows) >= (w+1)//5
    assert all(j+1 < k <= j+5 for j, k in zip(rows, rows[1:]))
    return rows


def vary(base, selected, bits):
    """Alter carry indices 0 through w independently, including both endpoints."""
    w = len(base)
    rows = [row.copy() for row in base]
    for j, ss in zip(selected, bits, strict=True):
        for i, (l, r) in enumerate(zip(ss, ss[1:])):
            x, p, q, a, b = rows[j-1][i]
            d, u, v, c, e = rows[j][i]
            assert (p, q, u, v) == (2, 1, 1, 3)
            rows[j-1][i] = x, p, q, a+l, b+r
            rows[j][i] = d+l-r, u, v, c-l, e-r
    assert local_digits(rows)
    assert rows[-1] == base[-1]
    # Decode the choices from incoming carries alone.
    for j, ss in zip(selected, bits, strict=True):
        changes = [rows[j-1][i][3] - base[j-1][i][3] for i in range(w)]
        changes.append(rows[j-1][-1][4] - base[j-1][-1][4])
        assert tuple(changes) == ss


def digit_tests():
    counts = [decorations(w) for w in range(1, 4)]
    assert counts[0] == 192
    assert counts[1] == direct_two()
    print("A_1 through A_3", counts)
    rng = Random(41)
    checked = 0
    for w in range(1, 65):
        base, selected = digits(w, w), peaks(w)
        assert local_digits(base)
        k = (w+1)*len(selected)
        if k <= 10:
            vectors = product((0, 1), repeat=k)
        else:
            vectors = [(0,)*k, (1,)*k] + [tuple(rng.randrange(2) for _ in range(k))
                                         for _ in range(3)]
        for vector in vectors:
            bits = [vector[i:i+w+1] for i in range(0, k, w+1)]
            vary(base, selected, bits)
            checked += 1
    print("independent prefix choices checked", checked)


def refine(graphs):
    # Joint unpointed colour refinement. Distinct final colours in each graph
    # force rigidity. Different histograms certify nonisomorphism.
    colours = [[0] * len(g) for g in graphs]
    classes = 1
    while True:
        ids = {}
        updated = []
        for g, old_colours in zip(graphs, colours):
            def colour(i):
                key = old_colours[i], tuple(sorted(old_colours[x] for x in g[i]))
                return ids.setdefault(key, len(ids))
            updated.append([colour(i) for i in range(len(g))])
        colours = updated
        if len(ids) == classes:
            break
        classes = len(ids)
    for row in colours:
        assert len(set(row)) == len(row)
    return [Counter(row) for row in colours]


def graph_tests():
    table = fixture(1)[1]
    table[2] = table[0]  # two different instruction indices, identical effects
    table[3] = (0, None, None)  # optional initial stop
    check = rule(table)

    def tag(cell, index):
        return replace(cell, data=(index, *cell.data[1:]))

    one = [tag(labels(1)[0], 3)]
    other = [replace(one[0], digit=(6, 1, 3, 2, -1))]
    two = labels(2)
    same_effect = [tag(x, 2) if x.y else x for x in two]
    # The last row has a free multiplier and open horizontal endpoints.
    terminal = two[:2] + [replace(cell, digit=(cell.digit[0], 1, 3, a, b))
                           for cell, (a, b) in zip(two[2:], [(2, -1), (-1, 0)])]
    mixed = [same_effect[0], *two[1:]]
    bad = [*terminal[:3], replace(terminal[3], digit=(terminal[3].digit[0], 1, 3, 0, 0))]
    wrong_digit = [*terminal[:3], replace(terminal[3], digit=(6, 1, 3, -1, 0))]
    fixtures = [one, other, two, same_effect, terminal, mixed, bad, wrong_digit]
    alphabet = list(dict.fromkeys(x for xs in fixtures for x in xs))
    c = size(10 + len(alphabet))

    def sample(xs, valid, seed, *, broken=False):
        w = 1 if len(xs) == 1 else 2
        h, v = positions(w)
        if broken:
            v[0], v[1] = v[1], v[0]
        g, expected = graph(xs, h, v, alphabet, 1, 1, seed)
        assert len(g) == 2*c*w*w
        hits = voters(g, alphabet, check, 1)
        assert (2*len(hits) == len(g)) == valid
        if valid:
            assert hits == expected
        return g

    for good in ([one, other], [two, same_effect, terminal]):
        gs = [sample(xs, True, i) for i, xs in enumerate(good)]
        hist = refine(gs + [sample(good[0], True, 317)])
        assert hist[0] == hist[-1]
        assert all(h != k for i, h in enumerate(hist[:-1]) for k in hist[:i])
    for xs in (mixed, bad, wrong_digit):
        sample(xs, False, 180)
    sample(two, False, 181, broken=True)
    print("11 shuffled graphs, 7 valid and rigid, 4 rejected, fixture c =", c)


if __name__ == "__main__":
    digit_tests()
    graph_tests()
