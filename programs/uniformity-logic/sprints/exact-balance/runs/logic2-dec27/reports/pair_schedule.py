"""Exact checks of a fixed sequence of Boolean pair tests. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations


def fix_maps(h, rows):
    # A row is the sequence of bit masks of favourable maps in its trials.
    # Repeated rows carry their multiplicity in the potential.
    mult = Counter(rows)
    w = len(next(iter(mult)))
    assert all(len(row) == w for row in mult)
    mass = {}
    for row, multiplicity in mult.items():
        mass[row] = multiplicity
        for mask in row:
            assert 0 <= mask < 1 << h
            mass[row] *= h + mask.bit_count()
    assert sum(mass.values())**4 < (1 << w) * h**(4*w)
    order = []
    for t in range(w):
        rest = {}
        for row in mass:
            rest[row], rem = divmod(mass[row], h + row[t].bit_count())
            assert rem == 0
        def cost(g):
            return sum(v << (row[t] >> g & 1) for row, v in rest.items())
        g = min(range(h), key=cost)
        assert h * cost(g) <= sum(mass.values())
        order.append(g)
        mass = {row: v << (row[t] >> g & 1) for row, v in rest.items()}
    assert sum(mass.values())**4 < 1 << w
    for row, n in mult.items():
        count = sum(row[t] >> g & 1 for t, g in enumerate(order))
        assert 4*count < w and mass[row] == n << count
    return order


def pair_test():
    # All maps join 0 and 1. Each joins one additional pair.
    h, w = 8, 192
    labels = range(2*h + 2)
    supports = [set(s) for k in range(4) for s in combinations(labels, k)]
    def partners(g, s):
        return {x for x in s if (x ^ 1) in s and x//2 in (0, g+1)}
    def pool(i):
        return {i} if i < 2 else set(labels) - {0, 1}
    def vote(g, s, i):
        return bool(partners(g, s) & pool(i))
    def constraints():
        for s in supports:
            for i in labels:
                if i not in s:
                    mask = sum(1 << g for g in range(h) if vote(g, s, i))
                    yield (mask,) * w
    order = fix_maps(h, constraints())
    # For each fixed map an outsider gets all positive votes on a legal support.
    for g in range(h):
        s = {2*g+2, 2*g+3}
        i = 2*((g+1) % h) + 2
        assert i not in s and vote(g, s, i)
    hidden = comparisons = 0
    for s in supports:
        known = set().union(*(s - partners(g, s) for g in range(h)))
        hidden += bool(s - known)
        decoded = set(known)
        for i in labels:
            if i in known:
                continue
            yes = sum(vote(g, s, i) for g in order)
            # Worst sign of all errors, even allowing a different set for each label.
            if i in s:
                assert yes == w and 2*(yes-w//8) > w
            else:
                assert 2*(yes+w//8) < w
            if 2*yes > w:
                decoded.add(i)
            comparisons += 1
        assert decoded == s
    assert hidden and len(set(order)) == h
    return len(supports), hidden, comparisons, tuple(Counter(order)[i] for i in range(h))


def varying():
    h, w, b = 16, 128, 65
    rows = [tuple((1 << ((t*t+j*t+j*j) % h)) if (t+j) % 2 else 0
                  for t in range(w)) for j in range(b)]
    assert all(32*sum(mask.bit_count() for mask in r) <= h*w for r in rows)
    schedule = fix_maps(h, rows)
    return len(rows), max(sum(mask >> g & 1 for mask, g in zip(row, schedule))
                          for row in rows)


def exponents():
    a, L, sigma, u = F(3,125), 24, F(1,8), F(13,25)
    kappa, v = F(2813,5000), F(2811,5000)
    chi = (1+sigma)/2
    assert chi/L < a < sigma and (L+1)*a < sigma+F(12,25)
    assert chi < kappa < L*(chi+a)/(L+1)
    assert u == 1-F(12,25) and u < 1+sigma-(L+1)*a
    assert sigma < v < chi and kappa + kappa/L - a < v
    assert sigma+a+F(1,32) < F(1,5)
    assert 1+sigma-v > kappa
    return kappa-chi, 1+sigma-v-kappa


if __name__ == "__main__":
    print("support tests, hidden cases, residual comparisons, map use", pair_test())
    print("varying constraints and maximum clean outsider votes", varying())
    print("gain and trial slack", *exponents())
