"""Exact projections at n=32, preserving a common width budget.

Each block table includes every ternary mask on its chosen coordinates.
Combine counts and exact maxima by width to test the full Cartesian product.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, prod

N = 32
Q = 2*N//3
EPS = F(1, 2**N)
# Activities on the penultimate and final layers have distinct labels.
X = tuple(range(2*N))
Y = tuple(range(2*N, 4*N))
ONE, ZERO = "constant", "end"
H = N+EPS
LINKS = {
    "shrink": (X+(ONE,)*N, Y+Y, 2*H),
    "end": (Y, (ONE,)*N, H),
    "optional": ((ONE,)*(N+1), tuple(("z", j) for j in range(N)), F(N)),
}
A = [Y[-1], ("end", 0, 63, 1), ("end", 1, 0, 63),
     ("shrink", 0, 95, 1), ("shrink", 1, 0, 95),
     ("shrink", 1, 127, 95), ("shrink", 1, 63, 94),
     ("end", 1, 0, 62), X[-1]]
B = [("z", 0), ("z", 31), ("optional", 0, 32, 1),
     ("optional", 1, 0, 32), ("optional", 1, 0, 31),
     ("optional", 1, 31, 31), ("optional", 0, 31, 31),
     ("optional", 1, 31, 32)]
P = [(0, 0), (1, 1), (0, 1), (0, 2), (0, 30), (1, 31), (0, 31), (1, 2)]


def sources(keys, names):
    """Find every raw link source fully specified in the projection."""
    found = set()
    for name in names:
        l, r, _ = LINKS[name]

        def at(side, p, j):
            if j == 0:
                return (l, r)[side][p]
            if j == len((r, l)[side]):
                return ZERO
            return name, side, p, j

        def include(coords, check):
            vs = set(coords)-{ONE, ZERO}
            if not vs.issubset(keys):
                return
            for values in product(range(2), repeat=len(vs)):
                d = dict(zip(vs, values)) | {ONE: 1, ZERO: 0}
                if check(*(d[v] for v in coords)):
                    found.add((name, tuple(sorted((keys.index(v), d[v]) for v in vs))))

        for i, j in product(range(len(l)), range(len(r))):
            a = (at(0, i, j), at(0, i, j+1))
            b = (at(1, j, i), at(1, j, i+1))
            include(a, lambda x, y: x < y)
            include(b, lambda x, y: x < y)
            include(a+b, lambda u, v, x, y: (u > v) != (x > y))
    return found


def pyramid_sources():
    for i, (a, b) in enumerate(P):
        if a == b:
            yield "pebble", ((i, 0),)
        elif (a+1, b) in P and (a, b-1) in P:
            yield "pebble", ((i, 0), (P.index((a+1, b)), 1), (P.index((a, b-1)), 1))
    yield "pebble", ((P.index((0, N-1)), 1),)


def choices(key):
    if key[0] == "z":
        _, j = key
        return [("optional", i, j) for i in range(N+1)]
    link, side, p, start = key
    return [(link, j, p) if side else (link, p, j)
            for j in range(start, len(LINKS[link][1-side]))]


@cache
def falling(x, k):
    return prod(x-i for i in range(k))


@cache
def layer(r, s):
    return (F(falling(N+2*EPS, r), falling(2*N, r))
            * F(falling(H, s), falling(2*N, s)))


def positive(block, fixed):
    if block == "P":
        # All short intervals together need only the six vertices under
        # [0,2]. Each long interval needs at least 31 pebbles on its own.
        return F(all(j-i <= 2 for i, j in fixed))
    required = {x for x in fixed if isinstance(x, int)}
    tests = [choices(v) for v in fixed if v not in required]
    # Evaluate all compatible choices together, sorted by the number of
    # distinct edges and distinct activity requirements in the two layers.
    counts = Counter()
    seen = set()
    for pick in product(*tests):
        edges = frozenset(pick)
        rows = {(l, i) for l, i, _ in edges}
        cols = {(l, j) for l, _, j in edges}
        if len(rows) != len(edges) or len(cols) != len(edges):
            continue
        assert edges not in seen
        seen.add(edges)
        support = required.copy()
        ranks = Counter()
        for l, i, j in edges:
            ranks[l] += 1
            if block == "A":
                support.update((LINKS[l][0][i], LINKS[l][1][j]))
        r, s = len(support.intersection(X)), len(support.intersection(Y))
        counts[r, s, ranks["shrink"], ranks["end"], ranks["optional"]] += 1
    moment = comparison = F(0)
    for (r, s, u, v, k), mult in counts.items():
        val = mult * layer(r, s) / (falling(2*H, u)*falling(H, v))
        moment += val / falling(N, k)
        comparison += val / falling(N+1, k)
    assert 0 <= comparison <= 1
    assert comparison <= moment <= 3*comparison
    return moment

def table(name, coords, sources):
    d = len(coords)
    sources = list(sources)
    assert sources

    @cache
    def moment(mask):
        # Digit 2 means unspecified.
        if 0 not in mask:
            return positive(name, [v for v, bit in zip(coords, mask) if bit == 1])
        i = mask.index(0)
        return (moment(mask[:i]+(2,)+mask[i+1:])
                - moment(mask[:i]+(1,)+mask[i+1:]))

    stats = defaultdict(lambda: [0, F(0), 0])
    for mask in product(range(3), repeat=d):
        m = moment(mask)
        hit = {l for l, event in sources if all(mask[i] == bit for i, bit in event)}
        if hit-{"end"}:
            assert m == 0
        cap = 2**mask.count(0)
        assert abs(m) <= cap * (EPS if hit else 3 if name == "B" else 1)
        key = d-mask.count(2), bool(hit)
        row = stats[key]
        row[0] += 1
        row[1] = max(row[1], abs(m))
        row[2] += m != 0
    assert moment((2,)*d) == 1
    print(name, d, "variables", len(sources), "sources", 3**d, "masks")
    return stats, moment


def run():
    a, am = table("A", A, sources(A, ["shrink", "end"]))
    b, bm = table("B", B, sources(B, ["optional"]))
    p, pm = table("P", P, pyramid_sources())
    all_masks = tagged = full = live = 0
    peak = F(0)
    for entry in product(a.items(), b.items(), p.items()):
        width = sum(k[0] for k, _ in entry)
        if width > Q:
            continue
        count = prod(x[0] for _, x in entry)
        all_masks += count
        if not any(k[1] for k, _ in entry):
            continue
        tagged += count
        maximum = prod(x[1] for _, x in entry)
        assert maximum <= 3*EPS*(1 << width)
        if all(k[0] for k, _ in entry):
            full += count
            peak = max(peak, maximum)
            live += prod(x[2] for _, x in entry)
    dimension = len(A)+len(B)+len(P)
    assert all_masks == sum(comb(dimension, j)*2**j for j in range(Q+1))
    assert tagged > full > live > 0
    print("all masks, containing source, touching all three, nonzero among these")
    print(all_masks, tagged, full, live, "peak", peak)
    adverse = am((1, 0, 0)+(2,)*6)*bm((0,)+(2,)*7)*pm((1,)+(2,)*7)
    assert adverse == -EPS/(2*N*N)
    print("negative example", adverse)
    # Saturation by distinct optional activities. All s of them positive
    # observe s independent port names, including at the claimed budget.
    for s in range(Q+1):
        def active(j):
            return F(falling(N+1, j), falling(N, j))
        assert active(s) == F(N+1, N+1-s) <= 3
        unused = sum((-1)**j*comb(s, j)*active(j) for j in range(s+1))
        assert unused == F((-1)**s, comb(N, s))
    print("budget", Q, "all active", active(Q), "all unused", unused)


if __name__ == "__main__":
    run()
