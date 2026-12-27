"""Exact small controls. Run with python3 -B check.py."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod


D = 5
H = D**3
SLOPES = (1, 2, 3)
FIELD = range(D)
BASE = list(product(FIELD, repeat=2))


def offsets(t):
    return [(y-t*x) % D for x, y in BASE]


@lru_cache(maxsize=None)
def worst_pixel(a, b, c):
    # Minimize the slack in (2) exactly over 0 <= g <= 10/7.
    # This interval includes the entire range up to sqrt(2).
    ps = (a*b, b*c, c*a)
    g = min(F(10, 7), max(F(0), (51*sum(ps)-1)/152))
    return 51*sum((g-p)**2 for p in ps) - (g-1)**2


def stability():
    labels = [offsets(t) for t in SLOPES]
    for s, t in combinations(labels, 2):
        assert set(zip(s, t)) == set(BASE)
    # Rational functions with mean square one. Include both sides of
    # the 4/5 cutoff, zero coordinates, and nonconstant full support.
    fs = [(F(1),)*D]
    for numer, denom in [((2, 1, 0, 0, 0), 1), ((5, 1, 1, 3, 3), 3),
                         ((7, 5, 1, 5, 5), 5)]:
        f = tuple(F(a, denom) for a in numer)
        fs.extend(f[j:]+f[:j] for j in FIELD)
    assert all(sum(x*x for x in f) == D for f in fs)
    assert F(10, 7)**2 > 2
    counts = Counter()
    for functions in product(fs, repeat=3):
        values = [[f[i] for i in js] for f, js in zip(functions, labels)]
        slack = sum(worst_pixel(*abc) for abc in zip(*values))
        assert slack >= 0
        mu = [sum(f)/D for f in functions]
        counts["large" if max(mu) > F(4, 5) else "small"] += 1
        centered = sum(prod(x-y for x, y in zip(abc, mu)) for abc in zip(*values))
        counts["nonzero triple moment"] += centered != 0
        counts["equality"] += slack == 0
    assert counts["large"] and counts["small"] and counts["nonzero triple moment"]
    assert counts["equality"] == 1
    print("rational offset triples:", len(fs)**3, dict(counts))

    # At cap 2 take u_j=sqrt(2) on the zero event of bit j.
    # Evaluate the pair products without storing an irrational number.
    parity = [(a, b, a ^ b) for a, b in product((0, 1), repeat=2)]
    for j, k in combinations(range(3), 2):
        assert {(v[j], v[k]) for v in parity} == set(product((0, 1), repeat=2))
        assert all(2*(v[j] == v[k] == 0) == 2*(v == (0, 0, 0)) for v in parity)
    assert sum((2*(v == (0, 0, 0))-1)**2 for v in parity) == len(parity)
    print("relaxed cap 2: all three squared errors 0, target squared distance 1")


def constants():
    r = F(50063, 100000)
    assert r < F(708, 1000)**2
    assert 2*r-1 < F(2, 459)*(1-F(708, 1000))
    assert F(1, 12) <= 1-F(10, 7)*F(4, 5)**2
    assert 51*3*F(1, 12)**2 >= 1
    for rho in (F(1, 6), F(1, 5)):
        vertical = F(3, 5) + F(2, 5)*rho
        horizontal = F(2, 5) + F(3, 5)*(F(1, 3)+F(2, 3)*rho)
        assert horizontal == vertical >= F(2, 3)
    print("rational bounds: lower > 0.50063, limiting coverage 2/3")


# Explicit finite protocol. Each of the 6 selected planes has 25 rows.
# At least one of 26 disjoint excluded groups avoids its addressed letters.
POINTS = tuple(product(FIELD, repeat=3))
ROWS = frozenset(range(H))
LAYERS = [frozenset(u for u, (_, _, z) in enumerate(POINTS) if z == l)
          for l in FIELD]
MIXED = {t: [frozenset(u for u, (x, y, _) in enumerate(POINTS)
                       if (y-t*x) % D == l) for l in FIELD] for t in SLOPES}
V = [frozenset(u for u, (x, y, _) in enumerate(POINTS) if (x, y) == v) for v in BASE]
LINES = V + [plane & layer for t in SLOPES for plane in MIXED[t] for layer in LAYERS]
LISTS = [ROWS - set(range(4*i, 4*i+4)) for i in range(26)]


def selections():
    for t, j in product(SLOPES, FIELD):
        yield 2, LAYERS + [MIXED[t][j]]
        yield 3, MIXED[t] + [LAYERS[j]]


def supplier(word, planes):
    name = 0
    for plane in planes:
        need = {word[u] for u in plane}
        choice = next(j for j, keep in enumerate(LISTS) if need <= keep)
        name = name*26 + choice
    assert 0 <= name < 26**6 < 2**H
    return name


def observer_state(name, planes):
    lists = {}
    for plane in reversed(planes):
        name, choice = divmod(name, 26)
        lists[plane] = LISTS[choice]
    assert name == 0
    return lists


def observer(lists, req, table):
    # Use an even-parity table with its last bit omitted in the report.
    for plane, keep in lists.items():
        if req <= plane:
            extended = table & sum(1 << i for i in keep)
            if extended.bit_count() % 2:
                extended |= 1 << min(ROWS-keep)
            return extended & ((1 << (H-1))-1)
    return 0


def reader(report, letters):
    assert 0 <= report < 2**(H-1)
    extended = report | ((report.bit_count() % 2) << (H-1))
    return tuple((extended >> i) & 1 for i in letters)


def plane_score():
    # Test the exact plane version of blocks.md. Each horizontal line
    # contributes one bit and each vertical line two bits to the mask.
    def family(planes):
        masks = [sum(1 << i for i, s in enumerate(LINES+V) if s <= plane)
                 for plane in planes]
        draws = [(0, 0)]
        for mask in masks:
            draws += [(cover | mask, n+1) for cover, n in draws]
        return draws

    groups = [family(LAYERS)] + [family(MIXED[t]) for t in SLOPES]
    count = tight = 0
    for (a, i), (b, j), (c, k), (d, l) in product(*groups):
        score = (a | b | c | d).bit_count()
        bound = D*D + 2*D*(i+j+k+l)
        assert score <= bound
        tight += score == bound
        count += 1
    assert count == 2**(4*D)
    for _, planes in selections():
        hits = sum(any(s <= p for p in planes) for s in LINES+V)
        assert hits == D*D + 2*D*len(planes)
    print("plane collections:", count, "tight scores:", tight)


def protocol():
    assert len(set(LINES)) == 4*D**2 and all(len(s) == D for s in LINES)
    assert Counter(u for s in LINES for u in s) == Counter({u: 4 for u in ROWS})
    assert max(Counter(pair for s in LINES for pair in combinations(sorted(s), 2)).values()) == 1
    requests = LINES + [frozenset((u,)) for u in ROWS]
    words = [list(range(H)), [H-1]*H, [x for x, _, _ in POINTS],
             [(3*x + 2*y + z) % 2 for x, y, z in POINTS]]
    ones = 2**H - 1
    tables = (0, ones, ones//3)
    draws = list(selections())
    mass = sum(w for w, _ in draws)
    assert mass == 75
    n = 0
    for word in words:
        hits = Counter()
        coverage = Counter()
        for w, planes in draws:
            assert len(planes) == 6 and all(len(plane) == D**2 for plane in planes)
            assert sum(map(len, planes)) == 150 and frozenset.union(*planes) == ROWS
            name = supplier(word, planes)  # before table and demand
            lists = observer_state(name, planes)
            assert all(word[u] in keep for plane, keep in lists.items() for u in plane)
            for s in requests:
                selected = any(s <= plane for plane in planes)
                coverage[s] += w*selected
                letters = [word[u] for u in sorted(s)]
                for table in tables:
                    report = observer(lists, s, table)
                    got = reader(report, letters)
                    truth = tuple((table >> i) & 1 for i in letters)
                    assert not selected or got == truth
                    hits[s, table] += w*(got == truth)
                    n += 1
        for s in requests:
            target = F(17, 25) if len(s) == D else F(1)
            assert F(coverage[s], mass) == F(hits[s, ones], mass) == target
            assert all(F(hits[s, t], mass) >= target for t in tables)
    print("finite protocol:", n, "cases,", len(draws), "draws, batch 17/25, singleton 1")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    constants()
    stability()
    plane_score()
    protocol()
