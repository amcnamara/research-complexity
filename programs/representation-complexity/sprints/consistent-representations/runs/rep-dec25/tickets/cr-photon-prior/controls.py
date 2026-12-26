"""Finite checks for thresholds.md and clicks.md. Run without -O."""
from collections import Counter
from decimal import Decimal as R, localcontext
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial


def cycles(perm):
    seen = set()
    count = 0
    for i in range(len(perm)):
        if i not in seen:
            count += 1
            while i not in seen:
                seen.add(i)
                i = perm[i]
    return count


def exact_controls():
    # Conditional distribution, coefficient by coefficient, including no clicks.
    law = {0: Q(1)}
    for size in range(9):
        hist = Counter(map(cycles, permutations(range(size))))
        assert law == {i: Q(n, factorial(size)) for i, n in hist.items()}
        if size:
            assert sum(i * p for i, p in law.items()) == sum(Q(1, j) for j in range(1, size+1))
        coin = Q(1, size+1)
        new = Counter()
        for i, p in law.items():
            if coin < 1:
                new[i] += (1-coin)*p
            new[i+1] += coin*p
        law = dict(new)

    # Set exp(q_i) = 2. In the independent case each inclusion has probability 1/m.
    # Keep exactly one shared coin as a control with the same marginals.
    for m in range(1, 12):
        ind = sum(Q(m-1, m)**(m-sum(b)) * Q(2, m)**sum(b)
                  for b in product(range(2), repeat=m))
        same = Q(2**m + m - 1, m)
        assert ind == (1+Q(1, m))**m < 3
        if m > 1:
            assert same > ind
    print("All permutations for 0..8 clicks and inclusion vectors for 1..11 labels passed.")

    def prob(n, i, a):
        return comb(n, i)*a**i*(1-a)**(n-i)

    checks = 0
    for k, alpha, decay in product([1, 2, 7, 29, 61], [Q(1, 8), Q(1, 2), Q(6, 7)],
                                    [Q(1, 2), Q(9, 10), Q(999, 1000)]):
        r = 1-alpha+alpha*decay
        beta = alpha*decay/r
        for s in range(k):
            val = prob(k-1, s, alpha)*decay**s
            assert val == r**(k-1)*prob(k-1, s, beta)
            assert val*k*beta == (s+1)*r**(k-1)*prob(k, s+1, beta)
            checks += 1
    print(checks, "exact tilt and reciprocal coefficients passed.")


def bit_law(x, h):
    """Lower and upper probabilities. Directly sum the small upper tail."""
    if not x:
        return R(1), R(0)
    term = (-x).exp()
    below = term
    for j in range(1, h):
        term *= x/j
        below += term
    if h <= x:
        return below, 1-below
    term *= x/h
    above = term
    j = h
    while True:
        j += 1
        term *= x/j
        updated = above + term
        if updated == above:
            return below, above
        above = updated


def probe(k, t, alpha, a):
    """Evaluate the binomial averages by finite sums at fixed decimal precision."""
    lam = alpha*k*t
    probs = [bit_law(t*j, a+1) for j in range(k+1)]
    alt, null, dist = R(0), R(0), R(0)
    eps = R("1e-48")
    for s in range(k):
        w = comb(k-1, s)*alpha**s*(1-alpha)**(k-1-s)
        p, q = probs[s], probs[s+1]
        assert abs(sum(p)-1) < eps and abs(sum(q)-1) < eps
        alt += w*q[1]
        null += w*p[1]
        diff = sum((x.sqrt()-y.sqrt())**2 for x, y in zip(p, q))
        assert diff <= t/(s+1) + eps
        dist += w*diff
    if not a:
        r = 1-alpha*(1-(-t).exp())
        z = r**k
        assert abs((1-alpha)*null + alpha*alt - (1-z)) < eps
        assert abs(alt-null - (1-(-t).exp())*r**(k-1)) < eps
        # Conservative version of the threshold-one estimate in the proof.
        assert dist*(1-z) <= 64*t*t*z/alpha
    if a == int(lam):
        # Empirical rate diagnostic at the rounded cutoff.
        gap = (1-alpha)*(alt-null)
        assert gap > 0
        ratio = min(alt, 1-null)*t/(gap*gap*k)
    else:
        ratio = R(0)
    normalized = dist*(1+(a-lam)**2/lam)*k/t
    assert normalized <= (1+16/alpha)/alpha + 128*alpha
    return normalized, ratio


def grid():
    with localcontext() as ctx:
        ctx.prec = 75
        rows = []
        for k, t, alpha in product([1, 2, 11, 64, 112],
                                    [R(1)/65536, R(1)/64, R(1)/2, R(1)],
                                    [R(1)/8, R(1)/2, R(7)/8]):
            lam = alpha*k*t
            for a in sorted({0, 1, int(lam), int(lam+lam.sqrt()), int(2*lam+8),
                             int(max(0, lam-3*lam.sqrt()))}):
                rows.append(probe(k, t, alpha, a))
        print(len(rows), "mask and threshold tuples passed at", ctx.prec, "decimal digits.")
        print("Maximum normalized squared Hellinger distance", f"{max(x for x, _ in rows):.6f}")
        print("Maximum calibrated sensitivity cost relative to k/theta", f"{max(y for _, y in rows):.6f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    exact_controls()
    grid()
