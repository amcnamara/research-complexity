"""Small exact projection with seven shared maxima. No general lift is assumed."""
from fractions import Fraction as F
from itertools import product


def flow(b):
    # Positive and negative parts of v, their two endpoint comparisons,
    # a guard on -u, a comparison of u with v, and a shared final max.
    mass = [1] * 7
    mass[5] += 1 - b[6]
    mass[0] += b[6] + b[2]
    mass[1] += b[3]
    q = (-b[4] + mass[5]*(1-b[5]),
         mass[0]*b[0] - mass[1]*b[1] + mass[5]*b[5])
    return q, mass


def dot(w, q):
    return sum(x*y for x, y in zip(w, q))


def signs(w):
    u, v = w
    t, a = max(v, 0), max(-v, 0)
    return [(0, v), (0, -v), (0, t), (0, a), (0, -u),
            (u, v), (max(u, v), t)]


def check():
    # The endpoint one and the nonpositive -u guard force zero branches
    # at gates 3 and 4. Both gates have unit mass.
    all_flows = {b: flow(b) for b in product(range(2), repeat=7)}
    outer = {q for q, _ in all_flows.values()}
    inner = {q for b, (q, _) in all_flows.items() if b[3] == b[4] == 0}
    assert inner < outer
    # All nonempty branch patterns, all ties and uncovered illegal contacts.
    gaps = ties = bad = payments = losses = zeros = 0
    for w in product(range(-4, 5), repeat=2):
        u, v = w
        pairs = signs(w)
        h = sum(max(pair) for pair in pairs)
        assert h == max(dot(w, z) for z in outer)
        assert (h == max(dot(w, z) for z in inner)) == (min(w) >= 0)
        for b, (q, mass) in all_flows.items():
            gap = sum(m*(max(pair)-pair[i]) for m, pair, i in zip(mass, pairs, b))
            assert h - dot(w, q) == gap >= 0
            gaps += 1
            if gap == 0 and not b[3] and not b[4]:
                assert min(w) >= 0
                ties += v == 0
            if gap == 0 and not b[4] and v < 0:
                bad += 1  # Requiring only the guard would not suffice.
        if min(w) >= 0:
            for q in inner:
                for word in product(range(2), repeat=2):
                    z = tuple(x-y for x, y in zip(q, word))
                    # Integral generators alone suffice in this example.
                    assert z in outer
                    t = h-dot(w, q)
                    assert h-dot(w, z) == dot(w, word)+t
                    payments += 1
                    losses += t > 0
                    zeros += t == dot(w, word) == 0
    assert ties and bad and zeros and losses
    print("outer, inner, flow gaps, inactive, exposed without bit guard",
          len(outer), len(inner), gaps, ties, bad)
    print("payments, strict losers, zeros", payments, losses, zeros)


def relaxed():
    seen = inactive = interior = 0
    for a, t, p in product(range(5), range(5), (F(i, 6) for i in range(7))):
        if t > a:
            continue
        # Lower bound on the sum of the two zero-branch gap payments.
        debt = (1-p)*t + p*(a-t)
        assert debt >= 0
        if debt == 0:
            assert t == a*p and (not a or p in (0, 1))
            seen += 1
            inactive += not a and 0 < p < 1
        if 0 < t < a:
            assert debt > 0
            interior += 1
    assert inactive and interior
    print("allowed, inactive fractional, excluded intermediate", seen, inactive, interior)


if __name__ == "__main__":
    check()
    relaxed()
