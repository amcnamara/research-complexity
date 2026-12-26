"""Finite checks for cr-single-setting. No physical data or random seeds needed."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
import math

import numpy as np
from mpmath import mp

mp.dps = 75
Q = mp.mpf


def close(x, y, tol='1e-54'):
    assert mp.almosteq(x, y, rel_eps=Q(tol), abs_eps=Q(tol)), (x, y)


A = tuple(tuple(2 * ((i == j) - (i == k)) for i in range(8))
          for j, k in permutations(range(8), 2))
B = tuple(tuple(2 * (i in positives) - 1 for i in range(8))
          for positives in combinations(range(8), 4))
DOTS = (-8, -4, 0, 4, 8)


def tables():
    assert (len(set(A)), len(set(B))) == (56, 70)
    rows = []
    for left, right, counts in ((A, A, [1, 12, 30, 12, 1]),
                                (A, B, [0, 20, 30, 20, 0]),
                                (B, B, [1, 16, 36, 16, 1])):
        for x in left:
            values = Counter(sum(i*j for i, j in zip(x, y)) for y in right)
            assert values == Counter(dict(zip(DOTS, counts)))
        rows.append([Fraction(c, len(right)) for c in counts])
    signed = [a - 2*b + c for a, b, c in zip(*rows)]
    assert signed == [Fraction(9*i, 280) for i in (1, -4, 6, -4, 1)]
    for degree in range(1, 5):
        for idx in product(range(8), repeat=degree):
            def mean(law):
                return Fraction(sum(math.prod(x[i] for i in idx) for x in law),
                                len(law))
            diff = mean(A) - mean(B)
            if degree <= 3:
                assert diff == 0
            elif len(set(idx)) == 1:
                assert diff == 3
    for rho in map(Q, ('0', '1e-9', '.003', '.1', '1')):
        lhs = sum(c.numerator * mp.exp(rho*d)/c.denominator
                  for c, d in zip(signed, DOTS))
        close(lhs, Q(9)/280 * (2*mp.sinh(2*rho))**4)
    print('dot tables, signed kernel and moments through degree three pass')


def physical(n):
    b = n // 80
    vlist = range(-2, 3)

    def x(v, r):
        return Q(3)/4 + r - Q(v)/8

    def site(v, r):
        return mp.sin(mp.sqrt(r*(r+1/x(v, r)))/2)**2

    def sums(r):
        p = {v: site(v, r) for v in vlist}
        return tuple(5*b*sum(p[v] for v in law[0]) for law in (A, B))

    r0 = Q(28)/(769*b)
    lo, hi = r0/2, 2*r0
    assert sum(sums(lo)) < 1 < sum(sums(hi))
    for _ in range(210):
        mid = (lo+hi)/2
        if sum(sums(mid)) > 1:
            hi = mid
        else:
            lo = mid
    r = (lo+hi)/2
    first, second = sums(r)
    close(first+second, 1)
    assert first-second > Q(2)/4096
    assert abs(first-second-Q(1)/769) < Q(1)/n
    assert abs(r/r0-1) < Q(1)/b
    assert 8*b <= n//10
    cap = math.isqrt(n)
    for v in vlist:
        xv = x(v, r)
        fast = r + 1/xv
        gam = r + fast
        p = site(v, r)
        assert 0 < p <= 1/mp.sqrt(n) and 1 <= fast < gam <= 2
        a = 4*mp.asin(mp.sqrt(p))**2
        root = mp.sqrt(gam**2 - 4*a)
        slow = (gam-root)/2
        other = (gam+root)/2
        close(r, slow)
        close(fast, other)
        for t in (1, 2, 3, math.isqrt(cap), cap//2, cap):
            z = (other*mp.exp(-slow*t) - slow*mp.exp(-other*t))/root
            q = (1-z)/4
            u = (1-(1+r*(Q(3)/4+r))*mp.exp(-r*t))/4
            affine = u + v*r/32*mp.exp(-r*t)
            close(q, affine + r*xv/4 * mp.exp(-fast*t))
            assert Q('.01') < n*q/t < 3
            if t >= 3:
                assert Q('.01') < n*affine/t < 3
            else:
                # Erasing the fast term at short times can spoil the signal.
                assert (q-affine)*n > Q('.0001')
    print('n, gap, n*r', n, mp.nstr(first-second, 11), mp.nstr(n*r, 10))


def bit(mu, threshold):
    term = np.exp(-mu)
    cdf = term.copy()
    for j in range(1, threshold):
        term = term * mu / j
        cdf += term
    return 1-cdf


def adaptive(alpha):
    # One exchange with a nonnegative, known contribution from outside it.
    # Scaled means test both conditional paths, including saturation.
    lam = 0.5
    lower = 32*lam
    m = 3
    rho = m * alpha**2 / lam
    assert 0 < 2*alpha < lam
    order = np.asarray([a+b for a, b in product(A, B)])
    sites = np.vstack((order, np.roll(order, 8, axis=1)))
    oracle = lam + alpha*sites
    out = {}
    history_check = []

    def branches(path, w, independent):
        step = len(path)
        if step == m or (step and path[-1] == 3):
            out[path] = np.split(w, 2)[0].mean(), np.split(w, 2)[1].mean()
            history_check.append(abs(out[path][0]-independent))
            return
        state = sum((i+1)*(c+1) for i, c in enumerate(path))
        # Reuse some sites across rounds. Select duration and masks by both bits.
        retain = math.exp(-0.04*(1+state))
        mask = ((np.arange(16)*3+state) % 13 < 3+state % 8)
        probs = []
        for j, subset in enumerate((mask, ~mask)):
            if j == 1 and state == 1:
                # A weak pool in the modified experiment always gives zero.
                probs.append(np.zeros(len(sites)))
                continue
            center = lower + 1 + (state+2*j) % 3
            direct = center + alpha*retain*sites[:, subset].sum(axis=1)
            extra = center - int(subset.sum())*lam*retain
            simulated = oracle[:, subset].sum(axis=1)*retain + extra
            assert np.min(direct) >= lower and extra >= lower/2
            np.testing.assert_allclose(simulated, direct, rtol=2e-15)
            h = 17 + (state+j) % 4
            probs.append(bit(simulated, h))
        for y, z in product(range(2), repeat=2):
            q = ((probs[0] if y else 1-probs[0])
                 * (probs[1] if z else 1-probs[1]))
            branches(path+(y+2*z,), w*q, independent*q[:len(order)].mean())

    branches((), np.ones(len(sites)), 1.0)
    laws = np.asarray(list(out.values()))
    np.testing.assert_allclose(laws.sum(axis=0), 1, atol=1e-14, rtol=0)
    tv = np.abs(laws[:, 0]-laws[:, 1]).sum()/2
    assert 0 < tv <= math.sqrt(9/280) * (2*math.sinh(2*rho))**2
    assert max(history_check) > 1e-9  # Redrawing the latent sites changes the law.
    print('adaptive leaves, alpha, TV/rho^2, redraw error', len(laws),
          alpha, format(tv/rho**2, '.7g'), format(max(history_check), '.6g'))


def stopped():
    # Exact finite clipped-count KL, in both directions, at several scales.
    def clipped(x, h):
        return [mp.exp(-x)*x**j/mp.factorial(j) for j in range(h)] + [tail(x, h)]

    for x, y, h in product(map(Q, ('.12', '1.4', '12', '128')),
                           map(Q, ('.11', '1.5', '12.1', '146')), (1, 3, 16, 64)):
        a, b = clipped(x, h), clipped(y, h)
        kl = mp.fsum(p*mp.log(p/q) for p, q in zip(a, b))
        assert -Q('1e-66') <= kl <= (x-y)**2/y * min(1, h/x)
    print('64 directed clipped KL bounds pass')


def tail(x, h):
    return mp.gammainc(h, 0, x, regularized=True)


def stationary():
    # One jot of the frame experiment in stationary.md. Evaluate the exact
    # four-group statistic and the marginal TV for a fixed threshold.
    ratios, tvs, errs = [], [], []
    for base, m in product(map(Q, ('16', '40.7', '301.125', '1024')), (4, 7, 22, 128)):
        b = 1+int(base)
        p0 = tail(base, b)
        s = m//4
        j = int((s-1)*p0)+1

        def group(p):
            return mp.betainc(j, s-j+1, 0, p, regularized=True)

        center = group(p0)
        slope = (s * mp.binomial(s-1, j-1)*p0**(j-1)*(1-p0)**(s-j)
                 * mp.exp(-base)*base**(b-1)/mp.factorial(b-1))
        # Signed mass on v=-2,-1,0,1,2 for one coordinate under A minus B.
        delta = tuple(Q(i)/8 for i in (1, -4, 6, -4, 1))
        for rho in map(Q, ('.01', '1e-4', '1e-7')):
            shift = mp.sqrt(rho*base/m)
            ps = [tail(base+v*shift, b) for v in range(-2, 3)]
            gap = mp.fsum(d*(group(p)-center)**4 for p, d in zip(ps, delta))
            marginal = mp.fsum(mp.binomial(m, i) * abs(mp.fsum(
                d*p**i*(1-p)**(m-i) for p, d in zip(ps, delta)))
                for i in range(m+1))/2
            assert 0 < gap/2 <= marginal <= mp.sqrt(Q(9)/280)*(2*mp.sinh(2*rho))**2/2
            ratios.append(gap/rho**2)
            tvs.append(marginal/rho**2)
            if rho == Q('1e-7'):
                errs.append(abs(gap/(3*(slope*shift)**4)-1))
    assert max(errs) < Q('1e-6')
    for key, values in (("statistic/rho^2", ratios), ("TV/rho^2", tvs),
                        ("smallest rho relative errors", errs)):
        print(key, len(values), mp.nstr(min(values), 8), mp.nstr(max(values), 8))


if __name__ == '__main__':
    tables()
    for size in (40960, 41679, 10**7+8, 10**12+42):
        physical(size)
    for scale in (0.15, 0.075, 0.0375):
        adaptive(scale)
    stopped()
    stationary()
