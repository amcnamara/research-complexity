"""Independent finite checks for the exact-error construction. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, isqrt, lcm, prod

stats = Counter()


def tv(p, q):
    assert min(p) >= 0 and min(q) >= 0 and sum(p) == sum(q) == 1
    return sum(abs(x - y) for x, y in zip(p, q, strict=True)) / 2


def bits(x):
    """Least integer k >= 0 with 2**k >= x for x > 0 rational."""
    k = ((x.numerator - 1) // x.denominator).bit_length()
    assert x <= 1 << k and (k == 0 or 1 << (k - 1) < x)
    return k


def parameters(m, n, r, eps):
    a = eps / (2 * (n + 1)**m)
    budget = a * eps
    radius_squared_times_four = 2 * m * n * bits(8 * r * (1 << r) / budget)
    strength_bits = m * n + bits(4 / budget)
    return a, budget, radius_squared_times_four, strength_bits


def cells(m, rows, rhs):
    return tuple(c for c in range(1 << m)
                 if tuple((b & c).bit_count() % 2 for b in rows) == rhs)


def planes(m, r):
    """All distinct consistent full-rank systems, once per affine set."""
    seen = {}
    for rows in combinations(range(1, 1 << m), r):
        for rhs in product(range(2), repeat=r):
            support = cells(m, rows, rhs)
            if len(support) == 1 << (m - r):
                seen[support] = (rows, rhs)
    return seen


def profile(m, witness):
    q = [F(0)] * (1 << m)
    for weight, rows, rhs in witness:
        support = cells(m, rows, rhs)
        for c in support:
            q[c] += weight / len(support)
    assert sum(q) == 1
    return q


@cache
def table(m, n):
    """Enumerate actual words and check the grouping by full count vector."""
    hist = Counter(tuple((x >> (j * n) & ((1 << n) - 1)).bit_count()
                         for j in range(m)) for x in range(1 << (n * m)))
    assert len(hist) == (n + 1)**m
    assert all(v == prod(comb(n, k) for k in t) for t, v in hist.items())
    parity = [sum((x % 2) << j for j, x in enumerate(t)) for t in hist]
    return tuple(hist), tuple(hist.values()), parity


def normalized_scores(mult, counts, center, strength, budget):
    """Integer weights after multiplying the whole label by one common power of two."""
    deviations = [sum((x - y)**2 for x, y in zip(t, center, strict=True)) for t in counts]
    top = max(deviations)
    weights = [v << (strength * (top - d)) for v, d in zip(mult, deviations, strict=True)]
    z = sum(weights)
    leak = sum(w for w, d in zip(weights, deviations, strict=True) if d)
    assert 0 < 4 * leak <= z * budget
    return weights, z


def exact_mixture(labels, mult, strength, budget):
    """Use a common denominator across normalized labels. No floating point or sampling."""
    assert sum(w for w, _, _ in labels) == 1
    terms = []
    for weight, values, center in labels:
        assert weight > 0
        v, z = normalized_scores(mult, values, center, strength, budget)
        terms.append((weight / z, v))
    den = lcm(*(scale.denominator for scale, _ in terms))
    masses = [0] * len(mult)
    for scale, v in terms:
        factor = (den // scale.denominator) * scale.numerator
        for i, x in enumerate(v):
            masses[i] += factor * x
    assert min(masses) > 0 and sum(masses) == den
    stats["finite labels"] += len(labels)
    return [F(x, den) for x in masses]


def verify(m, n, eps, p, witness, *, control=False):
    r = len(witness[0][1])
    a, budget, radius, strength = parameters(m, n, r, eps)
    joint, mult, parity = table(m, n)
    q = profile(m, witness)
    d = tv(p, q)
    assert d <= eps

    def lift(profile):
        return [profile[c] * v / (1 << (m * (n - 1)))
                for c, v in zip(parity, mult, strict=True)]

    target, base = lift(p), lift(q)
    assert tv(target, base) == d
    repair = a if 2*d > eps else F(0)
    ideal = [(1 - repair) * x for x in base]
    labels = []
    if repair:
        i = max(range(len(joint)), key=lambda j: target[j] - base[j])
        assert target[i] - base[i] >= repair
        ideal[i] += repair
        labels.append((repair, joint, joint[i]))
        assert tv(target, ideal) <= (1 - repair) * d
        stats["repaired lists"] += 1
    assert tv(target, ideal) <= eps - budget

    for weight, rows, rhs in witness:
        assert len(rows) == r
        values = [tuple(sum(x for j, x in enumerate(t) if row >> j & 1)
                        for row in rows) for t in joint]
        totals = tuple(row.bit_count() * n for row in rows)
        keep = Counter()
        for t, v in zip(values, mult, strict=True):
            if (tuple(x % 2 for x in t) == rhs and
                    all((2*x - h)**2 <= radius for x, h in zip(t, totals, strict=True))):
                keep[t] += v
        retained = sum(keep.values())
        assert 0 <= 1 - F(retained, 1 << (m*n - r)) <= budget/4
        assert 0 < len(keep) <= (isqrt(radius) + 1)**r
        for center, v in keep.items():
            labels.append(((1 - repair) * weight * v / retained, values, center))

    finite = exact_mixture(labels, mult, strength, budget)
    assert tv(finite, ideal) <= budget/2
    assert tv(finite, target) <= eps - budget/2
    stats["lists"] += 1
    if d == eps:
        stats["witness TV = epsilon"] += 1
    if control:
        assert len(labels) == 2 and repair > 0
        vanilla = exact_mixture([(F(1), *labels[1][1:])], mult, strength, budget)
        assert tv(vanilla, target) > eps
        stats["unrepaired failures"] += 1


def small_lists():
    for m, s, expected in ((2, 1, 6), (3, 1, 28), (3, 2, 14)):
        systems = planes(m, m - s)
        assert len(systems) == expected
        for support, (rows, rhs) in systems.items():
            witness = [(F(1), rows, rhs)]
            q = profile(m, witness)
            # One donor, one recipient and exact ties everywhere else.
            p = q.copy()
            p[support[0]] += F(1, 8)
            p[support[1]] -= F(1, 8)
            endpoint = [F(i == support[0]) for i in range(1 << m)]
            for n in (1, 2, 3):
                for eps, target in ((F(1, 8), p), (1 - F(1, 1 << s), endpoint)):
                    assert max(target) == F(1, 1 << s) + eps == max(q) + tv(target, q)
                    verify(m, n, eps, target, witness,
                           control=(m == 2 and n == 1 and rows == (1,) and rhs == (0,)))
                    stats["sharp profiles"] += 1

    # n-dependent witness. The first two parity equations share the middle block.
    for n in (1, 2, 3, 4):
        w = F(2*n + 1, 2*n + 3)
        witness = [(w, (3, 6), (0, 0)), (1 - w, (1, 2), (1, 0))]
        q = profile(3, witness)
        assert q.count(0) == 4
        for eps in (F(1, 8), F(7, 8)):
            for d in (F(0), eps/2, eps - eps/(n + 2), eps):
                p = [(1 - d) * x if x else d / 4 for x in q]
                assert tv(p, q) == d
                verify(3, n, eps, p, witness)


def nonempty_tails():
    """Real clipping on two overlapping rows. Sum over the shared count first."""
    for n in (96, 127, 256):
        for eps in (F(1, 8), F(1, 100)):
            _, budget, radius, _ = parameters(3, n, 2, eps)
            binom = [comb(n, k) for k in range(n + 1)]
            counts = []
            for j in range(n + 1):
                counts.append([sum(v for i, v in enumerate(binom)
                                   if (i+j) % 2 == b and (2*(i+j-n))**2 <= radius)
                               for b in (0, 1)])
            for left, right in product(range(2), repeat=2):
                kept = sum(v * row[left] * row[right]
                           for v, row in zip(binom, counts, strict=True))
                lost = 1 - F(kept, 1 << (3*n - 2))
                assert 0 < lost <= budget/4
                stats["positive clipped tails"] += 1


if __name__ == "__main__":
    small_lists()
    nonempty_tails()
    print(dict(stats))
