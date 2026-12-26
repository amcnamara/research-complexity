"""Exact hidden-order and overlap identities for the same exposed slot list."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb

V = 6
E = list(combinations(range(V), 2))
Q = len(E)
maps = [[1 << E.index(tuple(sorted((p[i], p[j])))) for i, j in E]
        for p in permutations(range(V))]


def mask(edges):
    return sum(1 << E.index(e) for e in edges)


def small(source, r):
    # Joined vertex 0, data 1..3. Couple top count 6 to either tested count.
    fixed = [(0, i) for i in range(1, 4)] + source
    core = mask(combinations(range(4), 2))
    outside = [mask(combinations(T, 2)) for T in combinations(range(V), 3) if T[2] >= 4]
    free = [e for e in E if e[1] >= 4]
    graphs = Counter()
    for top in combinations(free, 6-len(fixed)):
        completed = core | mask(top)
        if any(completed & t == t for t in outside):
            continue
        for subset in combinations(top, r-len(fixed)):
            graphs[mask(fixed+list(subset))] += 1
    assert graphs and all(x.bit_count() == r for x in graphs)
    return graphs


def images(graphs):
    out = Counter()
    for x, w in graphs.items():
        idx = [i for i in range(Q) if (x >> i) & 1]
        for perm in maps:
            out[sum(perm[i] for i in idx)] += w
    return out


def moment_counts(graphs, relabelled, r):
    counts = Counter()
    for x, a in graphs.items():
        for y, b in relabelled.items():
            counts[Q*(x & y).bit_count()-r*r] += a*b
    return [F(sum(n*z**j for z, n in counts.items()), sum(counts.values())*(r*(Q-r))**j)
            for j in range(13)]


def check(r):
    A, B = small([(1, 2)], r), small([], r)
    a, b = images(A), images(B)
    aa = moment_counts(A, a, r)
    ab = moment_counts(A, b, r)
    ba = moment_counts(B, a, r)
    bb = moment_counts(B, b, r)
    assert ab == ba
    diff = [x-2*y+z for x, y, z in zip(aa, ab, bb)]
    assert diff[:2] == [0, 0] and min(diff) >= 0
    denom = sum(a.values()) * sum(b.values())
    signed = {x: a[x]*sum(b.values())-b[x]*sum(a.values()) for x in a.keys() | b.keys()}
    # A slot tuple's bit-pattern histogram is computed before choosing the response.
    gram = [[0]*8 for _ in range(8)]
    terms = [(x, n) for x, n in signed.items() if n]
    for i, j, k in product(range(Q), repeat=3):
        row = [0]*8
        for x, n in terms:
            row[(x >> i & 1) + 2*(x >> j & 1) + 4*(x >> k & 1)] += n
        for u, v in product(range(8), repeat=2):
            gram[u][v] += row[u]*row[v]
    nonzero = 0
    for table in range(256):
        on = [u for u in range(8) if table >> u & 1]
        direct = F(sum(gram[u][v] for u in on for v in on), denom**2 * Q**3)
        predicted = 0
        for S in range(8):
            d = S.bit_count()
            # Biased orthogonal coefficient with the square roots deferred.
            c = sum(r**u.bit_count()*(Q-r)**(3-u.bit_count())
                    * (Q-r)**(u & S).bit_count()*(-r)**(d-(u & S).bit_count())
                    for u in on)
            predicted += F(c*c, Q**6 * (r*(Q-r))**d) * diff[d]
        assert predicted == direct
        nonzero += bool(direct)
    print("weight, images, response checks, nonzero, second moment", r, len(a), len(b),
          256, nonzero, diff[2])


if __name__ == "__main__":
    check(5)
    check(6)
