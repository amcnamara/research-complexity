"""Integer checks on the grid section, at shorter field widths."""
from fractions import Fraction
from itertools import combinations, product
from random import Random


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i, a in enumerate(v):
            if not a:
                continue
            if i not in pivots:
                pivots[i] = [z/a for z in v]
                break
            for j in range(i, len(v)):
                v[j] -= a*pivots[i][j]
    return len(pivots)


def edge(i, j):
    return min(i, j), max(i, j)


def folded(x):
    value = 0
    for j, a in enumerate(reversed(x)):
        value = (2*a-1)*((1 << j) + value)
    return value


def switch_grid(r):
    w = 7
    edges = list(combinations(range(3*r), 2))
    p, q = 2*r, 2*r+1
    fillers = list(range(q+1, q+1+r-3))
    cells = [(((2*i, 2*j), (2*i+1, 2*j+1)),
              ((2*i, 2*j+1), (2*i+1, 2*j)))
             for i, j in combinations(range(r), 2)]
    t = len(cells)
    payload = {e for cell in cells for bit in cell for e in bit}
    tag = {edge(i, j) for i in range(2*r) for j in (p, q)}
    words = list(product(range(2), repeat=t))
    all_bits = list(product(edges, range(2), range(w)))
    special = [(e, 0, 0) for e in sorted(tag)]
    middle = [v for v in all_bits if v not in special]
    rng = Random(1234)
    rng.shuffle(special)
    rng.shuffle(middle)
    h = len(special)//2
    order = special[:h] + middle + special[h:]
    values = {}
    count = pairs = 0
    for i, b in product(range(t), range(2)):
        ab = cells[i][b][0]
        S = {p, *ab}
        for z in words:
            data = dict.fromkeys(edges, 0)
            # Use ordinary pin completion, then replace a fixed clique
            # independently of whether it occurs.
            def add(vertices, delta):
                assert len(set(vertices)) == r
                for e in combinations(sorted(vertices), 2):
                    data[e] += delta

            for j, a in enumerate(z):
                for e in cells[j][a]:
                    add([*fillers, *e, p], 1)
            add([*fillers, *ab, p], -1)
            add([*fillers, *ab, q], 1)
            assert min(data.values()) >= 0
            mass = Fraction(sum(data.values()), r*(r-1)//2)
            inc = sum(v*((a in S)+(c in S)) for (a, c), v in data.items())
            internal = sum(v for e, v in data.items() if set(e) <= S)
            loss = mass - Fraction(inc, r-1) + internal
            assert loss == (z[i] == b) - 1
            neg = {e: int(p in e and e in tag and r % 2 == 1) for e in edges}
            names = {e: (v+neg[e], neg[e]) for e, v in data.items()}
            assert all(0 <= y < 1 << w for fields in names.values() for y in fields)
            raw = tuple((names[e][s] >> k) & 1 for e, s, k in order)
            val = sum((data[e] + (1 << w)) << ((w+1)*k) for k, e in enumerate(edges))
            values[i, b, z] = raw, folded(raw), val
            if (0, 0, z) in values:
                old = values[0, 0, z][0]
                assert old[h:-h] == raw[h:-h]
            count += 1
        for x in words:
            for y in words:
                if x[i] != b or y[i] == b:
                    continue
                a, f, u = values[i, b, x]
                c, g, v = values[i, b, y]
                _, f0, u0 = values[0, 0, x]
                _, g0, v0 = values[0, 0, y]
                assert (f-g)**2 == (f0-g0)**2 > 0
                assert u-v == u0-v0 != 0
                assert sum(s ^ t for s, t in zip(a, c)) == 4*sum(s ^ t for s, t in zip(x, y))
                pairs += 1
    assert len(payload) == 4*t
    return count, pairs


def shares(t):
    words = list(product(range(2), repeat=t))
    n = len(words)
    first, fractional = [], []
    for i in range(t):
        pref = [x for x in words if x[i]]
        other = [y for y in words if not y[i]]
        first.append(rank([[int(x[:i] == y[:i]) for y in other] for x in pref]))
        fractional.append(rank([[Fraction(1, sum(a ^ b for a, b in zip(x, y)))
                                 for y in other] for x in pref]))
    assert first == [2**i for i in range(t)]
    assert fractional == [n//2]*t
    assert rank([[int(x != y) for y in words] for x in words]) == n
    return first, fractional


if __name__ == "__main__":
    for r in (3, 4):
        print("Names and comparisons", r, switch_grid(r))
    print("Ranks on oriented halves", shares(6))
