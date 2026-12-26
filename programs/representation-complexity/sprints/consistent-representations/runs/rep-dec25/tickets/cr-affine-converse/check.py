"""Finite checks of (2)-(8) in planes.md. All comparisons use exact arithmetic."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import ceil, comb, prod
from random import Random

rng = Random(262612)
stats = Counter()


@cache
def planes(g):
    return tuple((i, j, k, i ^ j ^ k) for i, j, k in combinations(range(g), 3)
                 if i ^ j ^ k > k)


def score(g, case):
    """Return integer weights w and common denominator b, after the singleton split."""
    group = range(g)
    offset = rng.randrange(g)
    if case % 5 == 0:
        # Conditional half test in the odd half, translated.
        w = [2 if i == offset else (i ^ offset).bit_count() % 2 for i in group]
        b = 1
    elif case % 5 == 1:
        # Uniform score on a maximal plane-free support.
        used = set()
        for i in rng.sample(group, g):
            if not any(i ^ x ^ y in used for x, y in combinations(used, 2)):
                used.add(i)
        w, b = [4*int(i in used) for i in group], 3
    else:
        w = [rng.randrange(40) for _ in group]
        if case % 5 == 2:
            w[offset] += 400
        if case % 5 == 3:
            w[offset] += 40
        b = max(sum(w[i] for i in h) for h in planes(g))
        w = [4*u for u in w]
        if max(w) > 2*b:
            j = w.index(max(w))
            den = 4*b-w[j]
            assert den > 0
            w = [2*den if i == j else 2*w[i] for i in group]
            b = den
            stats["singleton_reductions"] += 1
    assert min(w) >= 0 and max(w) <= 2*b
    assert all(sum(w[i] for i in h) <= 4*b for h in planes(g))
    return w, b


def cutoff(f, k):
    # At a fixed number of exceptions ignore the largest cell totals.
    v = sorted(f, reverse=True)
    u = min(Fraction(sum(v[j:]), k-j) for j in range(k))
    assert sum(min(x, u) for x in f) == k*u
    return u


def cells(g, atoms):
    masses = [0]*g
    for i, x in atoms:
        masses[i] += x
    return masses


def cost(atoms, w, b, dyadic=False):
    """Supremum over all caps and score translations for one finite measure."""
    g = len(w)
    f = cells(g, atoms)
    total = sum(f)
    r = q = h = Fraction(0)
    if dyadic:
        u, v = cutoff(f, 4), cutoff(f, 2)
    for t in set(x for _, x in atoms if x):
        a = cells(g, ((i, min(t, x)) for i, x in atoms))
        nonzero = [(j, x) for j, x in enumerate(a) if x]
        ex = max(sum(w[i ^ j]*x for j, x in nonzero) for i in range(g)) - b*total
        r = max(r, Fraction(ex, b*t))
        stats["cap_and_shift"] += g
        if dyadic:
            q, h = max(q, (max(a)-u)/t), max(h, (max(a)-v)/t)
    return r, q, h


def products():
    for case in range(180):
        g = 1 << (3 + (case % 3))
        w, b = score(g, case)
        if case % 4 == 0:
            # Align the input labels with the tested score.
            x = w.index(max(w))
            y = rng.randrange(g)
            left = [(x ^ y, 7), (x ^ y, 6)]
            right = [(y, 6), (y, 5), (y ^ 1, 3)]
        else:
            left = [(rng.randrange(g), rng.randrange(1, 11)) for _ in range(rng.randrange(1, 13))]
            right = [(rng.randrange(g), rng.randrange(1, 11)) for _ in range(rng.randrange(1, 13))]
            if case % 4 == 2:
                right.append((rng.randrange(g), sum(x for _, x in right)+5))
        joint = [(i ^ j, x*y) for i, x in left for j, y in right]
        r1, q1, _ = cost(left, w, b, True)
        r2, q2, h2 = cost(right, w, b, True)
        r, _, _ = cost(joint, w, b)
        stats["positive_products"] += int(r > 0)
        sums = cells(g, right)
        j = sums.index(max(sums))
        excess = 2*sums[j]-sum(sums)
        if excess <= 0:
            assert r <= 3*q1*r2
            stats["balanced"] += 1
            continue
        rem = right.copy()
        for a in sorted(range(len(right)), key=lambda k: -right[k][1]):
            i, x = right[a]
            if i == j and excess > 0:
                y = min(x, excess)
                excess -= y
                rem[a] = i, x-y
                stats["partial_removals"] += int(y < x)
        assert not excess and sum(x != y for x, y in zip(right, rem)) <= ceil(h2)
        r0, _, _ = cost(rem, w, b)
        assert 3*r0 <= 16*q2
        assert r <= 16*q1*q2 + ceil(h2)*r1
        stats["dominant"] += 1


def multiplier(f, a, w, b):
    """Check (4) and (5) even for arbitrary nonquadratic weights."""
    g = len(w)
    total = sum(f)
    u = cutoff(f, 4)
    loss = max(0, max(a)-u)
    r = sum(x*y for x, y in zip(w, a))-b*total
    y0 = sum(c*x*x-b*t*t for c, x, t in zip(w, a, f))
    positive = {}
    for i in range(g):
        coef = [min(w[i], 2*b-w[j]) for j in range(g) if j != i]
        assert sum(sorted(coef)[:3]) >= w[i]
        charge = sum(min(w[i], 2*b-w[j])*f[j] for j in range(g) if j != i)
        assert w[i]*a[i] <= charge + w[i]*loss
        for j in range(i):
            if w[i]+w[j] > 2*b:
                assert (i ^ j) not in positive
                positive[i ^ j] = (i, j)
    y = y0
    parts = {}
    for d, (i, j) in positive.items():
        pairs = [(k, k ^ d) for k in range(g) if k < (k ^ d) and k != j]
        lam = w[i]+w[j]-2*b
        assert all(w[k]+w[l]-2*b <= -lam for k, l in pairs)
        parts[d] = a[i]*a[j]-sum(f[k]*f[l] for k, l in pairs)
        y += lam*parts[d]
    assert r*total-y <= loss*sum(c*(t-x) for c, t, x in zip(w, f, a))
    assert (r-2*b*loss)*total <= y
    stats["multipliers"] += 1
    stats["loss_needed"] += int(r*total > y)
    return r, y0, parts, y


def arbitrary():
    # Dropping all losses in (5) is false even on a single positive word.
    r, _, _, y = multiplier([3]+[0]*15, [2]+[0]*15, [2]+[0]*15, 1)
    assert r == 1 and y == -1
    for g in (8, 16, 32, 64):
        for case in range(80):
            w, b = score(g, case)
            f = [rng.randrange(10) for _ in range(g)]
            f[w.index(max(w))] += rng.randrange(100)
            a = [rng.randrange(x+1) for x in f]
            multiplier(f, a, w, b)


def square_scale(r):
    return prod(comb(j, j//2)**2 for j in r)*max(1, sum(r)-1)


def bounded(x, sq):
    assert x <= 0 or x*x <= sq, (x, sq)


def laws(n):
    words = range(1 << n)
    single = [1 << i for i in range(n)]
    terms = single + [i | j for i, j in combinations(single, 2)]
    a = [rng.randrange(-2, 3) for _ in terms]
    dense = [sum(u*(-1)**((x & k).bit_count()) for u, k in zip(a, terms))
             for x in words]
    p = rng.choice(words)
    count = [-((x ^ p).bit_count()-n//2)**2 for x in words]
    for q in (dense, count):
        yield [1 << (v-min(q)) for v in q]
        yield [int(v == max(q)) for v in q]


def masks(sizes, weights, tests):
    g = 1 << len(sizes)
    n = sum(sizes)
    words = range(1 << n)
    blocks = [((1 << k)-1) << sum(sizes[:i]) for i, k in enumerate(sizes)]
    label = [sum(((x & k).bit_count() % 2) << i for i, k in enumerate(blocks))
             for x in words]
    vals = sorted(set(weights)-{0})
    caps = sorted({1, vals[len(vals)//2], max(vals)})
    f = cells(g, zip(label, weights))
    raw = [[0]*g for _ in range(g)]
    clipped = {t: [[0]*g for _ in range(g)] for t in caps}
    for mask in words:
        d = label[mask]
        s = [(mask & k).bit_count() for k in blocks]
        sq = square_scale(s)*square_scale([j-k for j, k in zip(sizes, s)])
        law = [weights[x]*weights[x ^ mask] for x in words]
        # Factorization across the cut, using a nonzero pivot whenever possible.
        pivot = max(words, key=law.__getitem__)
        for x in words:
            b = (pivot ^ x) & mask
            assert law[x]*law[pivot] == law[x ^ b]*law[pivot ^ b]
        full = cells(g, zip(label, law))
        stats["masks"] += 1
        stats["zero_masks"] += int(not law[pivot])
        for i in range(g):
            assert full[i] == full[i ^ d]
            raw[d][i] += full[i]
        for t in caps:
            hits = cells(g, ((i, min(t*t, z)) for i, z in zip(label, law)))
            for i in range(g):
                clipped[t][d][i] += hits[i]
            if d:
                for i in range(g):
                    j = i ^ d
                    assert hits[i] == hits[j]
                    charge = sum(full)-full[i]-full[j]
                    assert charge % 2 == 0
                    bounded(hits[i]-charge//2, 4*t**4*sq)
                    stats["shifted_cell_tests"] += 1
            else:
                for w, b in tests:
                    cost = sum(x*y for x, y in zip(w, hits))-b*sum(full)
                    bounded(cost, ((3*g+16)*b*t*t)**2*sq)
                    stats["equal_cell_tests"] += 1
    assert all(raw[d][i] == f[i]*f[i ^ d] for d in range(g) for i in range(g))
    for t in caps:
        a = cells(g, ((i, min(x, t)) for i, x in zip(label, weights)))
        sq = square_scale(sizes)*t*t
        assert all(clipped[t][d][i] >= a[i]*a[i ^ d]
                   for d in range(g) for i in range(g))
        for w, b in tests:
            r, y0, parts, y = multiplier(f, a, w, b)
            bounded(r, (g*b)**2*sq)
            stats["quadratic_scores"] += 1
            if n >= 5:
                assert 2*y0 <= b*(3*g+16)*sq
                assert all(v <= sq for v in parts.values())
                assert 2*y <= b*(3*g+16+4*(g-1))*sq


def central():
    for n in range(301):
        for d in (0, 1):
            value = sum(comb(n, j)*comb(j, j//2)*comb(n-j, (n-j)//2)
                        for j in range(d, n+1, 2))
            assert value <= comb(n, n//2)**2
            stats["central_counts"] += 1
        if n >= 5:
            for j in range(n+1):
                assert 4*max(1, j-1)*max(1, n-j-1) <= (n-1)**2


if __name__ == "__main__":
    central()
    products()
    arbitrary()
    for r in ((0, 0, 0, 0), (0, 1, 0, 0), (1, 1, 1), (1, 1, 1, 1),
              (1, 1, 1, 2), (0, 2, 2, 2), (1, 2, 2, 2), (2, 2, 2, 2),
              (3, 2, 2, 2), (2, 2, 2, 2, 2), (1, 1, 1, 1, 1, 1)):
        tests = [score(1 << len(r), i) for i in range(10)]
        for law in laws(sum(r)):
            masks(r, law, tests)
            stats["laws"] += 1
    print(dict(sorted(stats.items())))
