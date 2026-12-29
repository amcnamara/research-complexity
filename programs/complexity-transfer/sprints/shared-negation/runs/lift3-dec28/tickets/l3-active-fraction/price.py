"""Exact checks of the adversary, suffix receiver, and variable-width tiling."""

from bisect import bisect_right
from fractions import Fraction as F
from itertools import accumulate, product
from math import prod


def dual(P, G, power):
    z, slope, beta = [F(0)], [], []
    while z[-1] <= 1:
        t = G*z[-1]
        gap = 1 + t**power
        slope.append(power*t**(power-1))
        beta.append(gap - slope[-1]*t)
        z.append(z[-1] + gap/P)
    n = len(beta)
    assert n <= 4
    w = [prod(1+G*s/P for s in slope[i+1:]) for i in range(n)]
    target = sum(a*b for a, b in zip(w, beta))
    assert target == P*z[-1] > P
    # Unit-priced ordered cuts on the preceding prefix.
    mass = [z[i+1]-z[i] for i in range(n-1)]
    assert sum(mass) <= 1
    for i, p in enumerate(mass):
        veto = sum(mass[:i])
        assert P*p == 1 + (G*veto)**power
    checked = admissible = 0
    for rows in product(((0, 0), (1, 0), (1, 1)), repeat=2*n):
        score = slack = 0
        links = True
        for i in range(n):
            (a, b), (u, v) = rows[2*i:2*i+2]
            t = rows[2*i+2][1] if i+1 < n else 1
            score += w[i]*(P*(a-b-2*(u-v))-G*slope[i]*b)
            slack += w[i]*(a-u+v-t-(u-v))
            links &= a <= u and v <= t
        assert score <= P*(1+slack)
        for price in (1, 2, 3):
            if score >= price*target:
                assert slack >= price*z[-1]-1
        if links:
            assert score <= P
            admissible += 1
        checked += 1
    return checked, admissible


def suffix(H, Q):
    values = []
    for s in range(H):
        vals = set()
        for flags in product((0, 1), repeat=Q):
            d = max((t+1 for t, bit in enumerate(flags) if bit), default=0)
            a = b = 0
            for j in range(H):
                for l in range(Q):
                    a += s > j or (s >= j and any(flags[l:]))
                    b += s > j or (s >= j and any(flags[l+1:]))
            assert (a, b) == (s*Q+d, s*Q+max(0, d-1))
            vals.add((s, d, a, b))
        values.extend(sorted(vals))
    # Zero means absent, minus negative, plus positive.
    good = checks = 0
    for labels in product((-1, 0, 1), repeat=len(values)):
        req = [(v, sign) for v, sign in zip(values, labels) if sign]
        if any(sign == 1 and d == 0 for (_, d, _, _), sign in req):
            continue
        good += 1
        cuts = set(range(Q, H*Q, Q))
        for ((s, d, _, _), sign), ((t, _, _, _), other) in zip(req, req[1:]):
            if s == t and sign == 1 and other == -1:
                cuts.add(s*Q+d)
        for ((_, _, a, b), sign), ((_, _, u, v), other) in product(req, repeat=2):
            if sign == 1 and other == -1 and a <= u:
                assert b < v and any(b < c <= v for c in cuts)
                checks += 1
    return good, checks


def profile(k, power, s, q, H):
    """Log exponent k*power, so all interval lengths are rational."""
    sides = (q,)*(k-1) + (H,)
    W = sum(F(1, i**power) for i in range(1, s+1))
    lengths = [F(1, i**power)/W for i in range(1, s+1)]
    assert min(sides)*min(lengths) >= 1
    ends = list(accumulate(lengths))

    def stage(u):
        tau = (F(sum(u[:-1]), q)+F(u[-1], H))/k
        return bisect_right(ends, tau)+1

    alpha = k*power
    # Use a finite sum through s rather than the infinite upper bound.
    C = 2*(k+1)**k * sum(F((i+1)**k, 2**i) for i in range(s))
    M = int(C*2**(alpha+1)*prod(sides)/W**k)+1
    cells = {u: stage(u) for u in product(*(range(n) for n in sides))}
    mult = {u: (1 << i)*i**alpha for u, i in cells.items()}
    prefix = mult.copy()
    for j in range(k):
        for u in cells:
            if u[j]:
                prefix[u] += prefix[u[:j]+(u[j]-1,)+u[j+1:]]
    for u, i in cells.items():
        assert prefix[u]*W**k <= C*prod(sides)*2**i
        b = prefix[u]-mult[u]
        assert 1 + F(b, M) <= 2**i
        assert F(b, M)*(1+i)**alpha + 1 <= mult[u]
    return len(cells)


if __name__ == "__main__":
    print("dual raw trials and linked trials",
          [dual(*test) for test in ((4, 1, 1), (5, 2, 1), (4, 1, 2), (5, 2, 2))])
    print("labelled suffix profiles and conflict checks", suffix(2, 4), suffix(3, 2))
    print("profile cells", sum(profile(*test) for test in (
        (2, 0, 5, 7, 16), (2, 1, 7, 19, 35), (2, 2, 5, 37, 48),
        (3, 1, 5, 12, 13), (4, 1, 4, 9, 11))))
