"""Exact finite controls for the shared-prefix argument. Standard library only."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def subsets(items):
    items = tuple(items)
    return (frozenset(j) for d in range(len(items) + 1) for j in combinations(items, d))


def sign_table(address, data):
    """Evaluate both indicators of every disjoint child split, even zero terms."""
    @cache
    def pair(lo, hi, roles):
        if hi == lo + 1:
            inside = all(address[e] == lo for e in roles)
            plus = data[lo] ** len(roles) == 1
            return (int(inside and plus), int(inside and not plus))
        mid = (lo + hi) // 2
        pos = neg = 0
        for left in subsets(roles):
            a, b = pair(lo, mid, left)
            c, d = pair(mid, hi, roles - left)
            pos += a * c + b * d
            neg += a * d + b * c
        return pos, neg

    return lambda roles: pair(0, len(data), roles)


def count_checks():
    vertices = range(4)
    edges = tuple(combinations(vertices, 2))
    m = len(edges)
    incident = [tuple(e for e, edge in enumerate(edges) if v in edge) for v in vertices]
    pairs = tuple(combinations(range(m), 2))
    remote = tuple((e, f) for e, f in pairs if set(edges[e]).isdisjoint(edges[f]))
    charge = (1, 1, 1, -1)
    cuts = [frozenset(e for e, (u, v) in enumerate(edges) if u < i <= v)
            for i in range(5)]
    eps = Q(1, 2 ** (2 * m))
    cases = zero = 0
    for q in (2, 3, 6):
        # Direct list of the original local cylinders on decoded addresses.
        bad = [set() for _ in vertices]
        for v in vertices:
            for locs in permutations(range(q), len(incident[v])):
                for bits in product((0, 1), repeat=len(locs)):
                    if sum(bits) % 2 != int(charge[v] < 0):
                        bad[v].add((locs, bits))
        words = product(range(q), repeat=m) if q < m else (
            tuple(range(m)), (0, 1, 2, 3, 2, 5), (2, 1, 2, 3, 4, 5))
        for a in words:
            loc = [tuple(a[e] for e in inc) for inc in incident]
            collisions = sum(a[e] == a[f] for e, f in pairs)
            repeat = [sum(x == y for x, y in combinations(ll, 2)) for ll in loc]
            for z in product((1, -1), repeat=q):
                b = [int(prod(z[j] for j in loc[v]) != charge[v]) for v in vertices]
                count = collisions + sum(
                    (loc[v], tuple(int(z[j] < 0) for j in loc[v])) in bad[v]
                    for v in vertices)
                residual = sum(a[e] == a[f] for e, f in remote)
                residual += sum(l - int(l > 0) * x for l, x in zip(repeat, b))
                assert count == residual + sum(b) and residual >= 0 and count >= 1
                assert sum(b) % 2 == 1
                pair = sign_table(a, z)
                biases = []
                for i, roles in enumerate(cuts):
                    pos, neg = pair(roles)
                    if prod(charge[:i]) == -1:
                        pos, neg = neg, pos
                    assert pos + neg == 1 and pos - neg == (
                        prod(charge[:i]) * prod(z[a[e]] for e in roles))
                    biases.append((1 - eps) * pos + (1 + eps) * neg)
                assert count - eps == residual + sum(x * y for x, y in zip(b, biases))
                assert biases[0] == 1 - eps and biases[-1] == 1 + eps
                if collisions and not residual and b == [0, 0, 0, 1]:
                    # Replacing the last prefix by -1 here is wrong yet respects
                    # the injection promise. No positive local slack is left.
                    assert len(set(loc[-1])) < len(loc[-1])
                    assert count - eps != residual + 1 + eps
                    zero += 1
                cases += 1
    assert zero
    print("K4 count, prefix and disjoint split checks", cases, "zero-slack cases", zero)


def flag_checks():
    # Eight roles on an array with two rows. The raw flag, row and column
    # bits are independent. Test a nonidentity invertible address relabeling.
    relabel = tuple(x ^ (x >> 1) for x in range(8))
    assert sorted(relabel) == list(range(8))
    labels = tuple((f, i, j) for f in range(2) for i in range(2) for j in range(2))
    spectrum = Counter()
    unrestricted = Counter()
    valid = []
    # Sum over the 256 weighted raw tuples, checking the data contraction
    # by all 256 assignments, without presupposing the bijection predicate.
    for x in product(range(2), repeat=8):
        rows = [(0, i, x[i]) for i in range(2)]
        cells = [(x[2 + 2*i + j], i, j) for i, j in product(range(2), repeat=2)]
        fillers = [(1, x[6+j], j) for j in range(2)]
        word = [relabel[labels.index(q)] for q in rows + cells + fillers]
        mon = tuple((i, j) for f, i, j in cells if f)
        coefficient = sum(prod(z) * prod(z[j] for j in word)
                          for z in product((1, -1), repeat=8))
        assert coefficient == 256 * int(len(set(word)) == 8)
        unrestricted[mon] += 1
        if coefficient:
            spectrum[mon] += 1
            valid.append(word)
    assert spectrum == {((0, 0), (1, 1)): 1, ((0, 1), (1, 0)): 1}
    assert len(unrestricted) == 16 and set(unrestricted.values()) == {16}
    assert all(len(set(x[:2] + y[2:])) < 8 for x, y in permutations(valid, 2))
    # Larger array, count the filler choices after left occupancy forces
    # every flag. No arithmetic entries are given as input to this check.
    k = 4
    nonzero = []
    for rows in product(range(k), repeat=k):
        slots = [[i for i, j in enumerate(rows) if j != col] for col in range(k)]
        ways = prod(len(list(permutations(s, k-1))) if len(s) == k-1 else 0
                    for s in slots)
        if ways:
            nonzero.append((rows, ways))
    assert nonzero == [(r, factorial(k-1)**k) for r in permutations(range(k))]
    print("two-copy flag checks", sum(spectrum.values()), len(nonzero))


def lagrange(d, node):
    """Coefficient vector of one basis polynomial for the integer grid."""
    p = [Q(1)]
    for j in range(d + 1):
        if j != node:
            q = [Q(0)] * (len(p) + 1)
            for l, value in enumerate(p):
                q[l] -= value * j / (node - j)
                q[l+1] += value / (node - j)
            p = q
    return p


def filter_checks():
    cases = 0
    for t in range(1, 5):
        n = 2 * t + 1
        s = frozenset(range(t))
        weights = {a: Q((-1) ** len(a-s), comb(n-t, len(a-s)))
                   for a in subsets(range(n)) if len(a) == t}
        assert weights[s] == 1
        for u in subsets(range(n)):
            if len(u) < t:
                totals = defaultdict(int)
                for a, w in weights.items():
                    totals[a & u] += w
                assert not any(totals.values())
                cases += 1

    n, t = 6, 3
    grid = [lagrange(t, j) for j in range(t+1)]
    s = frozenset(range(t))
    triples = [a for a in subsets(range(n)) if len(a) == t]

    def evaluate(table):
        ans = Q(0)
        for i, j in product(range(t+1), repeat=2):
            value = sum(table(z) * prod(1 + (i if p < t else j) * z[p]
                                        for p in range(n))
                        for z in product((-1, 1), repeat=n))
            ans += Q(value, 2**n) * sum(
                Q((-1)**l, comb(t, l)) * grid[i][t-l] * grid[j][l]
                for l in range(t+1))
        return ans

    assert evaluate(lambda z: 1 - 5 * prod(z[:3])) == -5
    assert evaluate(lambda z: (z[0] - 2*z[4]) * (sum(z) + 2)**3) == 0
    assert evaluate(lambda z: sum(prod(z[p] for p in u) for u in triples
                                  if {0, 2} <= u)) == 0
    # Arbitrarily replacing a collision by the target character survives.
    assert evaluate(lambda z: prod(z[:3])) == 1
    print("intersection cancellations", cases, "interpolation checks", 4)


if __name__ == "__main__":
    count_checks()
    flag_checks()
    filter_checks()
