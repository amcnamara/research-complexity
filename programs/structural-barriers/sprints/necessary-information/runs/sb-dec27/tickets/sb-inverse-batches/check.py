"""Exact finite tests for inverse batch capture. Run with python3 -B check.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, prod


def injection_counts():
    # Three distinct letters drawn from six. Each reference list has size
    # two. Intersecting it with a second list can also leave one or zero.
    letters = range(6)
    lists = [frozenset(s) for j in range(3) for s in combinations(letters, j)]
    triples = {t: list(permutations(t)) for t in combinations(letters, 3)}
    counts = dict()
    # Compare positive integers after raising to powers divisible by every
    # occurring degree, so no real roots or floating point values are used.
    def power(j):
        return factorial(j)**(6//j) if j else 0

    products = 0
    tested = 0
    for a, b, c in product(lists, repeat=3):
        deg = [int(i in a) + int(i in b) + int(i in c) for i in letters]
        n = 0
        for chosen, orders in triples.items():
            valid = sum(i in a and j in b and k in c for i, j, k in orders)
            assert valid**6 <= prod(power(deg[i]) for i in chosen)
            n += valid
            tested += 1
        # Complete to a square matrix with three unrestricted rows.
        assert (n*factorial(3))**6 <= power(6)**3 * prod(power(len(t)) for t in (a,b,c))
        if len(a) == len(b) == len(c) == 2:
            counts.setdefault(tuple(sorted(deg)), []).append(n)
        products += 1
    assert set(counts[(0, 0, 0, 0, 3, 3)]) == {0}
    assert set(counts[(1, 1, 1, 1, 1, 1)]) == {8}
    print("injection products:", products, "conditional column counts:", tested)


def sparse_tests():
    # Four cyclic pairs, all discrepancies 0, 1/2 or 1 at each incidence.
    # Use units of 1/2. At price 3/2 the sparse premise covers up to two slots.
    rows = range(4)
    families = [tuple(i for i in rows if mask >> i & 1) for mask in range(16)]
    optimum_count = 0
    cases = 0
    for values in product(range(3), repeat=8):
        d = [[0]*4 for _ in rows]
        for i in rows:
            d[i][i], d[i][(i+1) % 4] = values[2*i:2*i+2]
        charges = [tuple(max((d[j][u] for j in family), default=0) for u in rows)
                   for family in families]
        totals = [sum(e) for e in charges]
        sparse = max(total for total, f in zip(totals, families) if len(f) <= 2)
        scores = [total - 3*len(f) for total, f in zip(totals, families)]
        optimum = max(scores)
        for f, e, score in zip(families, charges, scores):
            if score != optimum:
                continue
            optimum_count += 1
            assert 3*len(f) <= sum(e) <= sparse <= 8
            assigned = {j: [] for j in f}
            for u in rows:
                if e[u]:
                    assigned[next(j for j in f if d[j][u] == e[u])].append(u)
            assert sum(d[j][u] for j in f for u in assigned[j]) == sum(e)
            for row in d:
                # This bounds every restriction of the batch at once.
                assert sum(max(x-y, 0) for x, y in zip(row, e)) <= 3
        cases += 1
    print("discrepancy arrays:", cases, "maximizers checked:", optimum_count)


def lines(c, p, slopes):
    return [tuple((c, x, (a*x + b) % p) for x in range(p))
            for a in slopes for b in range(p)]


def regular(rows, slots, p):
    assert len(slots) == len(rows) == len(set(map(frozenset, slots)))
    assert all(len(set(s)) == p for s in slots)
    assert Counter(u for s in slots for u in s) == Counter({u: p for u in rows})
    pairs = Counter(tuple(sorted(pair)) for s in slots for pair in combinations(s, 2))
    assert max(pairs.values()) == 1
    return pairs


def missing(slot, colors, excluded=frozenset()):
    used = [colors[u] for u in slot if u not in excluded]
    return len(used) - max(Counter(used).values(), default=0)


def mean_loss(slots, colors):
    return F(sum(missing(s, colors) for s in slots), len(slots)*len(slots[0]))


def plane(p):
    rows = list(product([0], range(p), range(p)))
    slots = lines(0, p, range(p))
    gram = regular(rows, slots, p)
    for u, v in combinations(rows, 2):
        assert gram[u, v] == int(u[1] != v[1])
    # Check the spectral and within-layer estimates for every partition
    # of the plane of order three, via restricted growth strings.
    if p != 3:
        return

    def extensions(prefix):
        if len(prefix) == len(rows):
            yield dict(zip(rows, prefix))
        else:
            for value in range(max(prefix)+2):
                yield from extensions(prefix + (value,))

    n = 0
    for colors in extensions((0,)):
        freq = Counter(colors.values())
        sq = sum(sum(v*v for v in Counter(colors[u] for u in s).values()) for s in slots)
        same = F(sum(v*v for v in freq.values()), len(rows)**2)
        assert F(sq, p*p*len(slots)) == (
            F(1, p) + (1-F(1, p))*same
            - sum((p*sum(colors[u] == col for u in rows if u[1] == x)-v)**2
                  for col, v in freq.items() for x in range(p)) * F(1, p**6))
        assert 1-same <= 2*mean_loss(slots[p:], colors) + F(2, p)
        n += 1
    assert n == 21147
    print("plane of order three, partitions:", n)

def layer_checks(p):
    field = range(p)
    nonzero = range(1, p)
    rows = list(product(field, repeat=3))
    h = len(rows)
    z = {u for u in rows if u[0] == 0}
    layer = {u: u[0] for u in rows}
    full = [s for c in field for s in lines(c, p, field)]
    regular(rows, full, p)
    assert not any(missing(s, layer) for s in full)

    local = [s for c in field for s in lines(c, p, nonzero)]
    trans = [tuple((c,x,y) for c in field) for x,y in product(field, repeat=2)]
    regular(rows, local + trans, p)
    assert len(trans)*p == h
    assert mean_loss(local, layer) == 0 and mean_loss(trans, layer) == F(p-1, p)

    ordinary = [s for s in local if s[0][0] != 0]
    mixed = []
    half = (p-1)//2
    draw = Counter()
    for c in nonzero:
        for bottom, top in zip(lines(c, p, [0]), lines(0, p, [c])):
            for slot in (bottom[:half]+top[half:], top[:half]+bottom[half:]):
                mixed.append(slot)
                nz = len(z.intersection(slot))
                assert 3*min(nz, p-nz) >= p
                assert F(nz, p*p) <= F(2, 2*p)
                for w in slot:
                    if w not in z:
                        draw[w] += F(nz, p*p*(p-nz))
    exchanged = ordinary + lines(0, p, [0]) + mixed
    regular(rows, exchanged, p)
    assert all(draw[u] <= F(2, p*p) for u in rows)
    assert sum(draw.values()) == p-1
    assert not any(missing(s, layer, z) for s in exchanged)
    assert mean_loss(mixed, layer) == F(half, p)

    # Exact stress tests of (b) and (c) on fixed colorings.
    colorings = [layer, {u: 0 for u in rows}, {u: u for u in rows},
                 {u: u[1:] for u in rows}, {u: int(u in z) for u in rows}]
    for j in range(7):
        colorings.append({(c,x,y): (c + j*x + j*j*y) % (2+j) for c,x,y in rows})
    for colors in colorings:
        count = Counter(colors.values())
        big = max(count.values())
        different = 1-F(sum(t*t for t in count.values()), h*h)
        assert 1-F(big, h) <= different <= (
            2*mean_loss(local, colors) + F(2, p) + 2*mean_loss(trans, colors))
        zcount = Counter(colors[u] for u in z)
        match = F(sum(zcount[i]*(count[i]-zcount[i]) for i in zcount), len(z)*(h-len(z)))
        assert 1-F(big, h-len(z)) <= 1-match <= (
            6*mean_loss(mixed, colors) + 4*mean_loss(ordinary, colors) + F(4, p))
    print("layers:", p, "rows:", h, "colorings:", len(colorings),
          "transversal loss:", mean_loss(trans, layer),
          "mixed loss before exceptions:", mean_loss(mixed, layer))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    injection_counts()
    sparse_tests()
    for prime in (3, 5, 7, 11, 13):
        plane(prime)
        layer_checks(prime)
