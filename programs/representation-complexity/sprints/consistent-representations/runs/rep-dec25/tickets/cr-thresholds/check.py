"""Adversarial exact checks of one cutoff across targets and cuts."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod
from random import Random

stats = Counter()


def minimum(mass, p):
    # Choose the best deletion cardinality globally, including zero.
    ranked = sorted(mass, reverse=True)
    cutoff, k = min((F(sum(ranked[j:]), p-j), j) for j in range(p))
    assert sum(min(u, cutoff) for u in mass) == p*cutoff
    assert all(u > cutoff for u in ranked[:k])
    assert all(u <= cutoff for u in ranked[k:])
    return cutoff


def analyze(labels, weights, m, p, exhaustive=False):
    cells = range(1 << m)
    rows = [[] for _ in cells]
    for c, w in zip(labels, weights, strict=True):
        if w:
            rows[c].append(w)
    mass = list(map(sum, rows))
    u = minimum(mass, p)
    d, z = u.denominator, u.numerator
    active = {i for i in cells if mass[i]*d > z}
    assert len(active) < p
    # For original laws, explicitly minimize the comparison mass for every
    # target over ALL deletion sets containing that target. The direct test
    # uses S = T union {target}. No greedy removal is assumed.
    if exhaustive:
        best = [None for _ in cells]
        total = sum(mass)
        for j in range(1, p):
            for subset in combinations(cells, j):
                r = total - sum(mass[i] for i in subset)
                assert d*r >= (p-j)*z
                for i in subset:
                    if best[i] is None or best[i][0]*(p-j) > r*best[i][1]:
                        best[i] = (r, p-j)
                stats["signed tests"] += j
        for i in cells:
            num, den = best[i]
            if i in active:
                assert num*d == den*z
            else:
                assert num >= den*mass[i]
        stats["unattained or zero cells"] += mass.count(0)
    cost = F(0)
    for i in active:
        left, used = d*mass[i]-z, 0
        for value in sorted(rows[i], reverse=True):
            if left <= d*value:
                need = used + F(left, d*value)
                stats["fractional"] += int(need.denominator > 1)
                break
            left -= d*value
            used += 1
        else:
            raise AssertionError("missing threshold")
        # Compare all clipping breakpoints, including values tied at the cutoff.
        for t in set(rows[i]):
            clipped = sum(min(t, x) for x in rows[i])
            assert (d*clipped-z)*need.denominator <= t*d*need.numerator
            stats["cap vertices"] += 1
        assert (sum(min(value, x) for x in rows[i])-u)/value == need
        cost = max(cost, need)
    return u, cost, mass, active


def central(rs):
    return prod(comb(i, i//2) for i in rs)


def evaluate(rs, labels, masks, weights):
    m, n = len(rs), sum(rs)
    words = range(1 << n)
    for s in range(1, m):
        p = 1 << s
        u, cost, mass, active = analyze(labels, weights, m, p, True)
        assert cost**2 <= central(rs)**2 * max(1, n-1)**(s-1)
        if cost == central(rs) and s == 1:
            stats["sharp majority"] += 1
        if active and any(x for x in mass if 0 < x <= u):
            stats["positive cutoff with trimming"] += 1
        cut_sum = cut_cost = F(0)
        even_sum = 0
        for e in words:
            if labels[e]:
                continue
            ds = tuple((mask & e).bit_count() for mask in masks)
            other = tuple(a-b for a, b in zip(rs, ds, strict=True))
            even_sum += central(ds) * central(other)
            a = [w * weights[x ^ e] for x, w in enumerate(weights)]
            v, r, masses, _ = analyze(labels, a, m, p)
            cut_sum += v
            cut_cost += r
            assert (p-len(active))*v <= sum(x for i, x in enumerate(masses)
                                             if i not in active)
            stats["even cuts"] += 1
            if not any(a):
                assert r == v == 0
                stats["zero cuts"] += 1
                continue
            # Anchor at a positive word, which need not be the all-zero word.
            base = next(x for x in words if a[x])
            assert all(a[x]*a[base] == a[base ^ ((base ^ x) & e)] *
                       a[x ^ ((base ^ x) & e)] for x in words)
            factor = F(p//2)
            for side in (e, (1 << n)-1-e):
                sub = [x for x in words if (x & ~side) == 0]
                vector = [a[(base & ~side) | x] for x in sub]
                idx = [labels[x] for x in sub]
                factor *= analyze(idx, vector, m, p)[1]
            assert r <= factor
        assert even_sum == central(rs)**2
        assert cut_sum <= u**2 and cost**2 <= cut_cost
        stats["laws times thresholds"] += 1


def stress(rs):
    n = sum(rs)
    masks = [((1 << r)-1) << sum(rs[:i]) for i, r in enumerate(rs)]
    labels = [sum(((x & mask).bit_count() % 2) << j
                  for j, mask in enumerate(masks)) for x in range(1 << n)]
    central_score, shared, lock, dense = [], [], [], []
    for x in range(1 << n):
        b = [(x >> i) & 1 for i in range(n)]
        central_score.append(-sum(((x & t).bit_count()-r//2)**2
                                  for t, r in zip(masks, rs, strict=True)))
        shared.append(-(sum((-1)**j * (x & mask).bit_count()
                            for j, mask in enumerate(masks)) - n%2)**2)
        lock.append(-sum((b[i]-b[-i-1])**2 for i in range(n//2)))
        dense.append(sum((1-2*b[i])*(1-2*b[j])*((3*i+7*j)%5-2)
                         for i, j in combinations(range(n), 2)) + sum(b))
    for seq in (central_score, shared, lock, dense):
        lo, hi = min(seq), max(seq)
        evaluate(rs, labels, masks, [1 << (3*(v-lo)) for v in seq])
        # Exact zero-temperature test. The arbitrary normalization of each
        # factor is harmless, as the sup ratio is scale invariant.
        evaluate(rs, labels, masks, [int(v == hi) for v in seq])


def rounded(matches, excluded, levels, cap, h, ell):
    # The multiaffine version of the weighted count. Minimize one coordinate
    # at a time to move every fractional level to zero or cap.
    n = len(matches)
    edges = [(i, j) for i, j in combinations(range(n), 2)
             if (matches[i] ^ matches[j]) not in excluded]
    nb = [[] for _ in matches]
    for i, j in edges:
        nb[i].append(j)
        nb[j].append(i)

    def gap(x):
        return sum(x[i]*x[j] for i, j in edges) - ell*cap*(sum(x)-h*cap)

    x = list(levels)
    initial = gap(x)
    for i in range(n):
        x[i] = cap if sum(x[j] for j in nb[i]) < ell*cap else 0
    assert 0 <= gap(x) <= initial
    stats["cube moves"] += n


def weights():
    rng = Random(611)
    for s in range(1, 7):
        p, h = 1 << s, 1 << (s-1)
        for _ in range(9):
            group = range(4*p)
            # Force repeated differences even in large ambient spaces.
            points = list(range(p-1)) if _ < 4 else rng.sample(group, p-1)
            a = [rng.randint(1, 8) for i in points]
            b = [rng.randint(1, 8) for i in points]
            cap = 19
            w = [min(x*y, cap) for x, y in zip(a, b, strict=True)]
            charge = Counter()
            for i, j in combinations(range(p-1), 2):
                charge[points[i]^points[j]] += a[i]*b[j]+a[j]*b[i]
            order = sorted(group[1:], key=lambda d: -charge[d])
            for k in range(p-1):
                excluded = set(order[:k]) | {0}
                ell = p-1-k
                rounded(points, excluded, w, cap, h, ell)
                assert sum(charge[z] for z in order[k:]) >= 2*ell*(sum(w)-h*cap)
                stats["weights"] += 1
    # Seven matches and six ignored nonzero differences. Counting merely
    # distinct surviving values would give 1 in place of 6.
    survivors = [(x, y) for x in range(7) for y in range(7) if x ^ y == 7]
    assert len(survivors) == 6 and len({x ^ y for x, y in survivors}) == 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    for sizes in ((0, 0, 0, 0), (1, 0, 0, 0), (1, 0, 1, 0), (0, 3, 0, 0),
                  (0, 4, 0, 0), (3, 2, 0, 0), (2, 0, 2, 2), (3, 2, 1, 1),
                  (2, 2, 2, 2), (3, 1, 4, 0)):
        stress(sizes)
    weights()
    print(dict(stats))
