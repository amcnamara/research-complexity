"""Finite checks of the two-batch construction. No asymptotic inference from samples."""

from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, factorial, isqrt

import mpmath as mp


def rates(g, p):
    z = 4*mp.asin(mp.sqrt(p))**2
    slow = 2*z/(g+mp.sqrt(g*g-4*z))
    return slow, g-slow


def Q(g, p, t):
    slow, fast = rates(g, p)
    return (-mp.expm1(-t*slow) - slow/(fast-slow) *
            (mp.exp(-t*slow)-mp.exp(-t*fast)))/2


def c(g, t):
    return 2*(t/g+mp.expm1(-g*t)/g**2)


def smooth(x):
    # C^2 cutoff from zero to one on [0,1].
    x = max(0, min(1, x))
    return x**3 * (10+x*(-15+6*x))


def phi(x):
    return smooth(2*x-1)


def damped_test():
    mp.mp.dps = 100
    small = large = mixed = windows = count = 0
    for power, gamma, eta in product((48, 64), map(mp.mpf, ('1', '1.5', '2')),
                                      map(mp.mpf, ('0.5', '0.75'))):
        n = 2**power
        eps = mp.mpf(2)**(-power//4)
        for t in (24*power, isqrt(n), n):
            L = t//3
            A = 1
            while A*t*eps < 32*n:
                A *= 2
            trial = [eps/(1024*n), eps/n, mp.mpf(1)/n, 1/mp.sqrt(n)]
            trial += [mp.mpf(v)/t for v in ('.51', '1', '1.48', '1.65', '2', '7', '83')]
            for p in trial:
                if p > 1/mp.sqrt(n):
                    continue
                count += 1
                q = eta*Q(gamma, p, 1)
                q2 = eta*Q(gamma, p, 2)
                qt = eta*Q(gamma, p, t)
                assert p/5 < q < p
                # Recover the two ratios from expectations of the full streams.
                rho = -mp.expm1(t*mp.log1p(-q))
                kmean = rho/q
                a, b = kmean*q2/rho, kmean*qt/(t*rho)
                g0 = mp.findroot(lambda v: c(v, 2)/c(v, 1)-a, mp.mpf('1.5'))

                def limit(s):
                    return -mp.expm1(-4*s/g0)/(2*s*c(g0, 1))
                cutoff = smooth((b-limit(mp.mpf(5)/3)) /
                                (limit(mp.mpf(4)/3)-limit(mp.mpf(5)/3)))
                assert t*p > 1 or cutoff == 1
                assert t*p < 2 or cutoff == 0
                if 0 < cutoff < 1:
                    mixed += 1
                contrib = 0
                if cutoff > 0:
                    small += 1

                    def residual(v, s):
                        one = Q(v, s/t, 1)
                        return Q(v, s/t, 2)/one-a, Q(v, s/t, t)/(t*one)-b
                    # Initial estimates use only observable ratios and the cap.
                    s0 = mp.findroot(lambda s: limit(s)-b, (mp.mpf('0.0001'), 1))
                    v, s = mp.findroot(residual, (g0, s0), tol=mp.mpf('1e-80'))
                    assert abs(s/(t*p)-1) < mp.mpf('1e-40')
                    slow, fast = rates(v, s/t)
                    J = fast/(2*(fast-slow))*mp.exp(-L*slow)*mp.expm1(-L*slow)**2
                    coeff = cutoff*s**2*(Q(v, s/t, 1)/(s/t))/J
                    D = eta*(2*Q(gamma, p, 2*L)-Q(gamma, p, L)-Q(gamma, p, 3*L))
                    z = 0
                    w = 1
                    while w <= A:
                        x = w*t*q
                        psi = phi(x) if w == 1 else phi(x)-phi(x/2)
                        z += (mp.mpf(w)/t)*coeff*psi/x
                        if psi:
                            windows += 1
                        w *= 2
                    contrib += D*z
                    assert abs(D*z-cutoff*p*phi(A*t*q)) <= 10*mp.mpf(n)**(-6)/t**2 + p*mp.mpf('1e-55')
                if cutoff < 1:
                    large += 1
                    assert rho >= 1-mp.exp(-mp.mpf(1)/5)

                    def saturated(v, w, r):
                        first = Q(v, r, 1)
                        R = Q(v, r, 1/(r*w))
                        return Q(v, r, 2)/first-a, w*R*r/first-b, first/R-q/qt
                    initial = (g0, 2*c(g0, 1)*b, (q/qt)/(2*c(g0, 1)))
                    v, w, r = mp.findroot(saturated, initial, tol=mp.mpf('1e-76'))
                    assert abs(r/p-1) < mp.mpf('1e-45')
                    G = (1-cutoff)*Q(v, r, 1/(r*w))/(qt*(Q(v, r, 1)/r))
                    contrib += q*G
                assert abs(contrib-p) < eps/(5*n)
    assert mixed > 0
    print(count, "response settings,", small, "small and", large, "saturated inversions,",
          mixed, "in both charts,", windows, "active windows")


def outcome_law(t, prob):
    for bits in product((0, 1), repeat=t):
        ones = sum(bits)
        yield bits, prob**ones*(1-prob)**(t-ones)


def fixed_streams():
    # Enumerate both complete records, including unneeded trailing outcomes.
    cases = outcomes = 0
    for t, q in product((1, 2, 4, 6), (F(1, 300), F(2, 19), F(1, 4))):
        q2, qt = 2*q, F(3, 8)
        means = [F(0)]*4
        fourth = F(0)
        for (first, p1), (second, p2) in product(outcome_law(t, q), outcome_law(t, q2)):
            k = first.index(1)+1 if 1 in first else t
            hits = sum(second[:k])
            # The independent fresh time-one bit trivially has mean q.
            for long, pl in ((0, 1-qt), (1, qt)):
                values = (int(1 in first), hits, F(k*long, t), long)
                for j, v in enumerate(values):
                    means[j] += p1*p2*pl*v
                outcomes += 1
            fourth += p1*p2*hits**4
        rho = 1-(1-q)**t
        assert means == [rho, rho*q2/q, rho*qt/(t*q), qt]
        assert fourth <= sum(coeff*factorial(k)*2**k for k, coeff in
                             enumerate((0, 1, 7, 6, 1)))
        cases += 1
    print(cases, "full-stream laws,", outcomes, "outcomes")


def window_test():
    # Exact scalar analogue of (2). The base count is Bin(m, q).
    def fun(z):
        return max(0, z-1)**3 * max(0, 3-z)**3

    def law(m, n, q):
        return {F(k, n): comb(m*n, k)*q**k*(1-q)**(m*n-k) for k in range(m*n+1)}

    cases = 0
    for m, q in product((2, 6, 16), (F(1, 29), F(1, 4), F(2, 3))):
        approx = sum(p*fun(x) for x, p in law(m, 1, q).items())
        for j in range(1, 5):
            n = 2**(j-1)
            half = law(m, n, q)
            moment = F(0)
            for (a, pa), (b, pb) in product(half.items(), repeat=2):
                delta = fun((a+b)/2)-(fun(a)+fun(b))/2
                approx += pa*pb*delta
                moment += pa*pb*delta**2
            assert approx == sum(p*fun(z) for z, p in law(m, 2*n, q).items())
            # Taylor control by fourth moments of two half-count means.
            variance = m*q*(1-q)
            fourth = 12*variance**2/n**2 + 2*variance*(1-6*q*(1-q))/n**3
            assert moment <= F(9, 16)*fourth
            if m*q >= 6:
                assert moment <= sum(2*p for x, p in half.items() if x <= 3)
            cases += 1
    print(cases, "exact localized difference levels")


def block_test():
    # Test the centered fixed-list argument on every subset, against using
    # the five hidden positions themselves as a mask.
    assignments = list(combinations(range(9), 5))
    for bits in product((0, 1), repeat=9):
        k = sum(bits)
        scores = [9*sum(bits[i] for i in s)-5*k for s in assignments]
        assert sum(scores) == 0
        # Population variance 20, correction for sampling without replacement.
        assert 8*sum(x*x for x in scores) == len(scores)*20*k*(9-k)
    selected = 5*4
    assert selected**2 > 20*5
    print(2**9 * len(assignments), "fixed-mask scores and an informed-mask control")


def ceil_root(x):
    k = isqrt(x.numerator // x.denominator)
    return k if k*k == x else k+1


def ceil_sum_roots(a, b):
    k = ceil_root(a)+ceil_root(b)-1
    gap = k*k-a-b
    return k if gap >= 0 and gap*gap >= 4*a*b else k+1


def powers(stop):
    w = 1
    while w <= stop:
        yield w
        w *= 2


def upper_scaled(v, bound):
    # Round the dimensionless ratio up on a dyadic grid to avoid
    # accumulating a large common denominator over hundreds of levels.
    return F(ceil((v / bound)*2**32), 2**32)


def budgets():
    main = tiny = one = dyadic = assigned = 0
    for power in (24, 48, 64, 104, 160):
        n = 2**power
        for t, d, e in product((24*power, isqrt(n), n),
                               (10, 10*(isqrt(n)//256), 10*(n//40960)),
                               sorted({12, max(12, power//4), power, 3*power, 3*power+10})):
            assert 10 <= d <= n//4096
            eps, h = F(1, 2**e), F(n, t)
            H = d*n*n/(t*eps**2)
            B = d*n**3/(t**2*eps**3)
            L = B*d/n
            assert H**2 == B*d*n/eps
            # Count costs with absolute multipliers set to one. Lists for
            # the random level have a constant expected number of copies.
            if eps < F(1, n**3):
                u = eps/n
                assert n*ceil(1/(t*u*u)) <= 2*L
                tiny += 1
            else:
                A = 1
                while A < h/eps:
                    A *= 2
                fluctuation = clipping = F(0)
                first = 0
                for w in powers(A):
                    N = ceil_sum_roots(d**2*(h/w)**3/eps**4, F(d**2*A**3, w))
                    first += N*t*w
                    fraction = min(1, w/h)
                    fluctuation += upper_scaled((h/w)**2*fraction/N, eps**2/d)
                    clipping += upper_scaled(h**2*fraction/N, eps*h/d)
                    dyadic += 1
                assert first <= 24*H
                assert fluctuation <= 8
                assert clipping <= 4
                W = h/d + F(A, t)
                masks = d*t*ceil(d*W*n/(t*eps**2))
                assert masks <= 4*(H+L)
                assert n*ceil(d/eps**2) <= H
                main += 1
            # One-batch control. At dyadic n, m0 = sqrt(n)/128.
            last = n//eps
            sizes = [m for m in powers(last) if m > isqrt(n)//128]
            J = 1+sum(m < t for m in sizes)
            total, var = 0, F(0)
            for m in sizes:
                if m < t:
                    N = ceil(d*J*n/(m*eps**2))
                    var += upper_scaled(F(n, m*N), eps**2/d)
                else:
                    N = ceil_root((d*h**2/eps**2)**2*F(last, m))
                    var += upper_scaled(h**2/N, eps**2/d)
                total += m*N
            assert total <= 6*(B+d*n*J**2/eps**2)
            assert var <= 5
            one += 1
            if d == 10 and t == n and 4*e == power:
                assert B == d*2**(7*power//4) and H == d*2**(3*power//2)
                assert total <= 5*B
                assigned += 1
    print(main, "rounded two-batch schedules,", dyadic, "weight scales,",
          tiny, "tiny-error schedules,", one, "one-batch controls,", assigned, "target sizes")


if __name__ == "__main__":
    damped_test()
    fixed_streams()
    window_test()
    block_test()
    budgets()
