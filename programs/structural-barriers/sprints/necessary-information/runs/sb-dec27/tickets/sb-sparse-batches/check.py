"""Exact finite tests for the sampling and trimming steps. Run with python3 -B."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import ceil, factorial, prod


def requests(h):
    """All uniform choices of center and full transversal, d=2 and radius 1."""
    groups = [range(v, h, 4) for v in range(4)]
    return Counter(
        sum(1 << u for v, u in enumerate(t) if (c ^ v).bit_count() <= 1)
        for c in range(4) for t in product(*groups)
    )


def multiplicity(slots, counts):
    """Number of ordered, labelled outcome tuples inducing this multiset."""
    hist = Counter(slots)
    orders = factorial(len(slots)) // prod(factorial(m) for m in hist.values())
    return orders * prod(counts[t]**m for t, m in hist.items())


def shadow(slots, rows):
    return {(u, v) for u, v in combinations(rows, 2) if any(t & u and t & v for t in slots)}


def cells(slots, gamma):
    """For h=4 check every smallest possible cell meeting the permutation threshold."""
    h = len(slots)
    minimum = ceil(F(factorial(h), 2**h))
    assert h == 4 and minimum == 2
    checked = 0
    for cell in combinations(permutations(range(h)), minimum):
        supports = [{x.index(i) for x in cell} for i in range(h)]
        volume = prod(map(len, supports))
        assert minimum <= volume
        sets = [{u for u in range(h) if s >> u & 1} for s in slots]
        hits = [{x[u] for x in cell for u in r} for r in sets]
        assert all(hit == {i for i, a in enumerate(supports) if a & r}
                   for hit, r in zip(hits, sets))
        lost = sum(a.isdisjoint(r) for a in supports for r in sets)
        assert lost == h*h - sum(map(len, hits))
        # Multiply the pre-log inequalities (4) and use the cell volume.
        assert gamma**lost * volume**h <= 4**(h*h) * h**(h*h)
        checked += 1
    return checked

def test(h, tight):
    counts = requests(h)
    total = counts.total()
    rows = [1 << u for u in range(h)]
    parent_pairs = shadow(counts, rows)
    subsets = range(1 << h)
    avoided = [sum(m for t, m in counts.items() if not a & t) for a in subsets]
    # Use the strongest possible rate in (2) to stress the simultaneous bound.
    # A separate lower rate makes the cap bind even on the smallest cubes.
    best = 1 / max(F(a.bit_count() * avoided[a], h * total) for a in subsets)
    gamma = best if tight else F(4, 3)
    n = max(t.bit_count() for t in counts)
    cap = ceil(n * gamma)
    num, unit = gamma.numerator, h * gamma.denominator
    # num*|A|/unit = gamma*f(A). Clear unit**h throughout (3) and (4).
    factors = [num * a.bit_count() for a in subsets]
    expected = [(unit*total + factors[a]*avoided[a])**h for a in subsets]
    assert max(expected) <= (2*unit*total)**h
    bounds = (4*unit)**h
    observed = [0] * len(subsets)
    stats = Counter()
    for slots in combinations_with_replacement(counts, h):
        weight = multiplicity(slots, counts)
        stats["multisets"] += 1
        stats["labelled"] += weight
        missed = [sum(not a & t for t in slots) for a in subsets]
        potential = 0
        for a, k in enumerate(missed):
            term = (unit + factors[a])**k * unit**(h-k)
            observed[a] += weight * term
            potential += term
        if potential > bounds:
            stats["rejected"] += 1
            continue
        stats["admitted"] += 1
        if any(factors[a] * missed[a] > h * unit for a in subsets):
            stats["empirical_rate_fails"] += 1
        z = sum(u for u in rows if sum(bool(t & u) for t in slots) > cap)
        assert (cap+1)*z.bit_count() <= sum(t.bit_count() for t in slots) <= h*n
        assert factors[z] <= unit
        after = tuple(t & ~z for t in slots)
        batches = {t for t in after if t.bit_count() >= 2}
        legal = batches.union(rows)
        assert set(after).issubset(legal | {0}) and len(batches) <= h
        assert all(sum(bool(t & u) for t in after) <= cap for u in rows)
        assert max(map(int.bit_count, legal)) <= n <= cap
        assert shadow(legal, rows) <= parent_pairs
        stats["trimmed"] += bool(z)
        stats["empty"] += 0 in after
        stats["singleton"] += any(t in rows for t in after)
        stats["duplicates"] += len(set(after)) < h
        for a in subsets:
            k = sum(not a & t for t in after)
            assert k == missed[a & ~z] and k >= missed[a]
            assert factors[a] <= unit + factors[a & ~z]
            assert factors[a]**k * unit**(h-k) <= bounds
            stats["supports"] += 1
            stats["new_misses"] += k > missed[a]
        if h == 4 and tight:
            stats["cells"] += cells(after, gamma)
    assert stats["labelled"] == total**h and stats["admitted"] > 0
    assert observed == expected and sum(observed) <= bounds * total**h
    if tight:
        assert stats["rejected"] and stats["empirical_rate_fails"]
    elif h >= 5:
        assert all(stats[k] for k in ("trimmed", "empty", "singleton", "duplicates", "new_misses"))
    print(f"h={h}, gamma={gamma}, cap={cap}", dict(stats))


def star():
    """A binding repair with gamma > 4, separate from the cube construction."""
    h, gamma, cap = 14, 6, 12
    rows = [1 << i for i in range(h)]
    pairs = [u | v for u, v in combinations(rows, 2)]
    # Uniform pairs meet (2). A star plus one leaf pair has a heavy center.
    slots = [rows[0] | v for v in rows[1:]] + [rows[1] | rows[2]]
    z = sum(u for u in rows if sum(bool(t & u) for t in slots) > cap)
    assert z == rows[0] and len(slots) == h and set(slots) <= set(pairs)
    after = [t & ~z for t in slots]
    assert max(sum(bool(t & u) for t in after) for u in rows) <= cap
    potential = more = 0
    for a in range(1 << h):
        factor = gamma * a.bit_count()
        assert factor * sum(not a & t for t in pairs) <= h * len(pairs)
        k = sum(not a & t for t in slots)
        new = sum(not a & t for t in after)
        assert new == sum(not (a & ~z) & t for t in slots)
        potential += (h + factor)**k * h**(h-k)
        assert factor**new * h**(h-new) <= (4*h)**h
        more += new > k
    assert potential <= (4*h)**h and more > 0
    print(f"Star: h={h}, gamma={gamma}, cap={cap}, {more} supports gain misses")


def scale():
    """Bounds in (7) and (8) at m=128, s=n², any h≥n. No cube enumeration."""
    m, k = 128, 7
    d = m**3
    assert 2**k == m and d >= 64 and d >= 2*m+2
    # e < 4 gives log 2 > 1/2. Truncate exp(0.7) to show log 2 < 0.7.
    assert sum(F(7, 10)**i/factorial(i) for i in range(5)) > 2
    lower = 1 - (1+3*F(7, 10))/(m-1)
    # log h <= sqrt(h), z bounds 1/sqrt(h). The two ceilings and the
    # common table list cost at most 2 sqrt(h) + 4 bits in total.
    z = F(1, 2**32)
    assert 8*z < 1 and 2*z <= F(1, 2**15)**2
    upper = F(1, 2) + 4*z + F(2*k+2, m) + F(1, 2**15) + 2*z + 4*z*z
    assert lower > F(9755, 10000) and upper < F(6251, 10000)
    assert lower - upper > F(3504, 10000)
    print("m=128: Q_B/h > 0.9755, Q_P/h < 0.6251, gap/h > 0.3504")


if __name__ == "__main__":
    for h in (4, 5, 6):
        test(h, True)
        if h > 4:
            test(h, False)
    star()
    scale()
