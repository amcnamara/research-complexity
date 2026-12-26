"""Fixed-threshold diagnostics. Python 3 and NumPy, with assertions.

A decomposition uses only the integer pilot totals. True intensities are
supplied to the checker, never to the choice of masks. Empty positions can
be inserted at any cut without changing true or pilot sums if both vanish.
"""

from math import ceil, exp, fsum, isclose, lgamma, log, log2, sqrt
import numpy as np


def plan(cumulative, end, goal, depth):
    """Return signed masks and the exact residual, in units of 2**(-depth).

    cumulative is repeated around the circle enough times for every step.
    All cuts are half-open. The initial target is [0, end).
    """
    def cut(x, side):
        return int(np.searchsorted(cumulative, x, side=side))

    start = 0
    terms = []
    whole = 1 << depth
    while cumulative[end] - cumulative[start] >= goal:
        right = cut(cumulative[start] + goal, "left")
        terms.append((whole, ((start, right),)))
        start = right

    for level in range(1, depth + 1):
        if end == start:
            break
        part = cumulative[end] - cumulative[start]
        assert 0 <= part < goal
        c = cut(cumulative[end] + part, "right") - 1
        b = cut(cumulative[c] + goal - part, "right") - 1
        coef = whole >> level
        assert start <= end <= c <= b
        terms.extend([(coef, ((start, end), (c, b))), (-coef, ((end, b),))])
        if cumulative[c] - cumulative[start] >= goal:
            right = cut(cumulative[start] + goal, "left")
            terms.append((coef, ((start, right),)))
            start = right
        end = c
    return terms, (start, end)


def check_plan(counts, s, h, end, depth, true=None):
    size = len(counts)
    target = h*s
    assert 0 <= end <= size and counts.min() >= 0 and counts.max() <= 2*s
    total = int(counts.sum())
    assert total >= 8*target
    # Each recursive step advances by at most h in proxy mass.
    copies = 3 + depth//8
    sums = np.concatenate(([0], np.cumsum(np.tile(counts, copies))))
    terms, (lo, hi) = plan(sums, end, target, depth)
    assert sums[hi]-sums[lo] < target
    assert len(terms) <= sums[end]//target + 3*depth
    scale = 1 << depth
    coeff = sum(abs(a) for a, _ in terms)
    assert coeff <= (int(sums[end])//target + 3)*scale
    # Verify the vector identity on every label, without a floating tolerance.
    # Use Python integers for large dyadic coefficients.
    changes = {}
    def add(a, b, weight):
        changes[a] = changes.get(a, 0) + weight
        changes[b] = changes.get(b, 0) - weight

    add(0, end, -scale)
    add(lo, hi, 1)
    largest = 0.0
    wrapped = 0
    if true is not None:
        exact = np.concatenate(([0.0], np.cumsum(np.tile(true, copies))))
    for v, intervals in terms:
        assert intervals[-1][1]-intervals[0][0] <= size
        wrapped += int(intervals[-1][1] > size)
        u = sum(int(sums[b]-sums[a]) for a, b in intervals)
        assert (h-4)*s <= u <= (h+2)*s and 0 < u < total
        if true is not None:
            mu = fsum(exact[b]-exact[a] for a, b in intervals)
            largest = max(largest, abs(mu-h)/sqrt(h))
        for a, b in intervals:
            assert 0 <= a <= b < len(sums)
            add(a, b, v)
    # Fold the entire signed difference array onto the original cycle.
    # Every nonzero circular jump must cancel, as must total area.
    jumps = {}
    for i, v in changes.items():
        jumps[i % size] = jumps.get(i % size, 0)+v
    assert all(v == 0 for v in jumps.values())
    assert sum(i*v for i, v in changes.items()) == 0
    return len(terms), coeff/scale, wrapped, largest


def cuts():
    rng = np.random.default_rng(4047)
    cases = wraps = 0
    bad = 0.0
    for h in [16, 19, 31]:
        for vec in [np.full(h*8, 1), np.tile([0, 2, 2, 0], h*2),
                    np.tile([0, 0, 1, 2], h*3), rng.integers(0, 3, 12*h)]:
            fail = np.where(vec > 0, 0.001, 1.0)
            for end in range(len(vec)+1):
                _, _, nwrap, far = check_plan(vec, 1, h, end, 32, fail)
                wraps += nwrap
                bad = max(bad, far)
                cases += 1
    assert bad > 2 and wraps > 0
    print("prefixes, wrapped queries, worst error under corrupt proxy",
          cases, wraps, round(bad, 3))

def physical():
    # Use only active sites, restoring the known number of zero labels
    # in each cell implicitly. These test vectors stress the new suffix
    # for legal weights, not the accuracy of the inherited pilot inverse.
    rng = np.random.default_rng(338249)
    h = 128
    n = h**4
    T = h*h
    s = ceil(256*log(n))
    depth = ceil(2*log2(n))
    assert T >= 24*log(n)
    cases = count = 0
    peak = ratio = 0.0
    for mode in range(3):
        if mode == 0:
            mass = np.full(T, 1/T)
            cell = np.zeros(T, dtype=int)  # all mass in one cell
        else:
            raw = rng.uniform(.01, 1, size=3*T)
            mass = raw/sum(raw)
            cell = np.arange(len(mass)) % 10
        assert isclose(sum(mass), 1) and mass.max() <= 1/T
        assert max(np.bincount(cell)) <= n//10
        damping = rng.uniform(1, 2, size=len(mass))
        efficiency = rng.uniform(.50, .75, size=len(mass))
        if mode == 2:
            damping[:] = 2
            efficiency[:] = .50
        rate_product = 4*np.arcsin(np.sqrt(mass))**2
        fast = (damping + np.sqrt(damping**2-4*rate_product))/2
        slow = rate_product/fast
        # Binary layers include some order-h coefficients.
        denominator = 1024
        digits = rng.integers(1, 15, size=len(mass))
        digits[::h] = denominator - 1
        w = h * digits/denominator
        for multiplier, factor in [(1, -1), (2, 2), (3, -1)]:
            t = (T//3)*multiplier
            Z = (fast*np.exp(-slow*t)-slow*np.exp(-fast*t))/(fast-slow)
            q = efficiency*(1-Z)/2
            assert np.all((q > .02*t*mass) & (q <= 1))
            counts = rng.poisson(s*q)
            assert 8*h <= counts.sum()/s <= h*h
            norm = 0.0
            terms = 0
            for c in range(10):
                for j in range(1, 11):
                    selected = (cell == c) & ((digits & (denominator >> j)) != 0)
                    end = int(selected.sum())
                    if not end:
                        continue
                    order = np.concatenate((np.flatnonzero(selected),
                                            np.flatnonzero(~selected)))
                    m, cs, _, distance = check_plan(
                        counts[order], s, h, end, depth, q[order])
                    terms += m
                    norm += h * cs/(1 << j)
                    peak = max(peak, distance)
                    cases += 1
            assert norm <= np.sum(w*counts)/(s*h) + 30*h
            count += terms
            # Upper bound on rounded suffix exposures in units h^3, K=1.
            ratio = max(ratio, (terms+h*h*abs(factor)*norm)/h**3)
    assert peak < 2
    print("physical digit prefixes, terms, max standardized deviation,",
          "max per-time normalized bill", cases, count,
          round(float(peak), 5), round(float(ratio), 3))


def tail(h, u):
    """Poisson upper tail at positive integer h for the tested central grid."""
    term = np.exp(-u)
    below = term
    for j in range(1, h):
        term = term * u/j
        below = below + term
    return 1-below


def projected(h, b):
    levels = np.arange(b+1)/b
    lo = np.full(b+1, h-3*sqrt(h))
    hi = np.full(b+1, h+3*sqrt(h))
    for _ in range(50):
        mid = (lo+hi)/2
        small = tail(h, mid) < levels
        lo = np.where(small, mid, lo)
        hi = np.where(small, hi, mid)
    return (lo+hi)/2


def inverse():
    top_bias = top_risk = 0.0
    cases = 0
    for h in [16, 25, 64, 128]:
        for b in [1, 3, 31, 256, 1024]:
            estimates = projected(h, b)
            for i in range(-8, 9):
                u = h+i*sqrt(h)/4
                p = float(tail(h, u))
                weights = [exp(lgamma(b+1)-lgamma(j+1)-lgamma(b-j+1) +
                               j*log(p)+(b-j)*log(1-p)) for j in range(b+1)]
                assert isclose(fsum(weights), 1, rel_tol=1e-11)
                error = estimates-u
                top_bias = max(top_bias, abs(fsum(weights*error))*b/sqrt(h))
                top_risk = max(top_risk, fsum(weights*error**2)*b/h)
                cases += 1
    assert top_bias < 100 and top_risk < 100
    print("inverse cases, largest scaled bias and risk", cases,
          round(top_bias, 3), round(top_risk, 3))

def scalar():
    # Multiprecision separation on the two pairs in (10). Past the
    # last tested threshold the dim-pair separation only decreases.
    import mpmath as mp
    mp.mp.dps = 50
    records = []
    for A in [16, 64, 256, 1024]:
        high1, high2 = mp.mpf(0), mp.mpf(0)
        mass1, mass2 = (mp.exp(-a) for a in (A-1, A))
        best = 0
        where = 0
        for h in range(1, A+1):
            low = mp.gammainc(h, 0, 1, regularized=True)
            high1 += mass1
            high2 += mass2
            gap = min(low, high1-high2)
            if gap > best:
                best = gap
                where = h
            mass1 *= mp.mpf(A-1)/h
            mass2 *= mp.mpf(A)/h
        assert 0 < low < best and where < A
        records.append((A, where, round(float(-mp.log(best)/A), 4)))
    print("range, threshold maximizing weaker gap, scaled -log gap", records)


def schedules():
    # Price ratios exclude tolerance-dependent constants. The displayed
    # finite examples do not assert that asymptotic fallback probabilities
    # are already small there.
    ratios = []
    for j in [8, 12, 16, 20, 24]:
        h = 2**j
        n, T = h**4, h*h
        s = ceil(256*log(n))
        ratio = 6*exp(1)*s*n*(T//3) / h**7
        J = ceil(2*log2(n))
        ratios.append((ratio, J*(h+J)/h**1.5))
        assert T*h**3 == h**5 and n**1.75 == h**7
    assert all(u > v and a > b
               for (u, a), (v, b) in zip(ratios, ratios[1:]))
    print("last table/prefix and bias scales", ratios[-1])

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    cuts()
    inverse()
    physical()
    scalar()
    schedules()
