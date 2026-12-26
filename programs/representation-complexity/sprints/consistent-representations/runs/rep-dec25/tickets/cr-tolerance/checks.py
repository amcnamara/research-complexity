"""Finite checks for cr-tolerance. No random seeds or simulated asymptotic claims."""

from fractions import Fraction as F
from itertools import product
from math import ceil, isqrt

import mpmath as mp


def roots(p, gamma):
    z = 4 * mp.asin(mp.sqrt(p))**2
    r = 2*z/(gamma + mp.sqrt(gamma**2 - 4*z))
    return r, gamma - r


def response(p, gamma, eta, t):
    r, h = roots(p, gamma)
    return (eta/2) * (-mp.expm1(-r*t) - r/(h-r)*(mp.exp(-r*t)-mp.exp(-h*t)))


def c(t, v):
    return 2*(t/v + mp.expm1(-v*t)/v**2)


def second(t, v):
    # As in cr-early/checks.py, the p^2 coefficient of q_t / eta.
    convolution = (t*t/(2*v**2) - 2*t/v**3 + 3/v**4
                   - (t/v**3+3/v**4)*mp.exp(-v*t))
    return c(t, v)/3 - 8*convolution


def boundary(t, v):
    # Columns of the finite-cap boundary Jacobian, with both divisions by T.
    def base(h, a):
        return c(h, a)/c(1, a)

    def dx(h):
        return (second(h, v) - base(h, v)*second(1, v))/(t*c(1, v))

    a = mp.diff(lambda z: base(2, z), v)
    b = mp.diff(lambda z: base(t, z), v)/t
    det = a*dx(t)/t - b*dx(2)
    assert abs(det) > mp.mpf('0.001')
    return base(2, v), base(t, v)/t, -b/det, a/det


def physical():
    mp.mp.dps = 220
    extreme = mp.mpf('1e-60')
    cases = 0
    worst = mp.mpf(0)
    for n in (2**16, 2**26, 2**40):
        tmin = int(mp.ceil(24*mp.log(n)))
        for t, gamma, eta, eps in product(
                (tmin, isqrt(n), n), map(mp.mpf, ('1', '1.25', '1.5', '2')),
                map(mp.mpf, ('0.5', '0.75')), (mp.mpf(1)/4096, mp.mpf('1e-18'), extreme)):
            if t < tmin:
                continue
            u = eps/n
            for p in (u/16, u, 13*u, mp.mpf(1)/n, 1/mp.sqrt(n)):
                x = t*p
                q, q2, qt = [response(p, gamma, eta, h) for h in (1, 2, t)]
                assert 0 < q < q2 < qt < 1
                shift = min(mp.mpf('0.125'), mp.sqrt(x))
                for v in (gamma, gamma + (shift if gamma < 2 else -shift)):
                    b1, b2, l1, l2 = boundary(t, v)
                    value = l1*(q2/q - b1) + l2*(qt/(t*q) - b2)
                    err = abs(value-x)/(x**2+(gamma-v)**2)
                    assert err < 50, (n, t, p, gamma, v, err)
                    worst = max(worst, err)
                    cases += 1
        # Compare the two terms in the exact long second difference of cr-early.
        # On this example the difference is negative, even with known nuisance.
        if n == 2**16:
            p, L = extreme/n, tmin//3
            r, h = roots(p, mp.mpf(1))
            slow = h*mp.exp(-r*L)*mp.expm1(-r*L)**2
            fast = r*mp.exp(-h*L)*mp.expm1(-h*L)**2
            ratio = fast/slow
            assert ratio > 10**10
            q1, q2, q3 = (response(p, mp.mpf(1), mp.mpf('.5'), j*L)
                          for j in (1, 2, 3))
            assert mp.almosteq(2*q2-q1-q3, (slow-fast)/(4*(h-r)), rel_eps=mp.mpf('1e-95'))
            assert 2*q2 < q1+q3
    print(cases, "tangent tests, largest scaled residual", mp.nstr(worst, 7))
    print("small-mass fast/slow ratio", mp.nstr(ratio, 7))


def assignments():
    # Independent, arbitrary pass probabilities, including boundary probabilities.
    runs = 0
    for n in (3, 7, 19):
        q = [F(i+1, n*n) for i in range(n)]
        p = [F(i+1, n*(n+1)//2) for i in range(n)]
        dummy = F(1, 2*n)
        keep = [(F(1, n)+qi)/(2*n) for qi in q]
        miss = 1-sum(keep)
        lam = (1-miss**n)/(1+sum(q))
        first = [sum(miss**j * v for j in range(n)) for v in keep]
        assert sum(miss**j * dummy for j in range(n)) == lam
        assert sum(first) == 1-miss**n
        for passing in product((F(0), F(2, 7), F(1)), repeat=4):
            gates = [F(0)] * len(passing)
            low = F(1)
            for j in reversed(range(len(passing))):
                gates[j] = low*passing[j]
                low *= 1-passing[j]
            for i in range(n):
                w = p[i]/(F(1, n)+q[i])
                assert lam*low*p[i] + first[i]*sum(gates)*w == lam*p[i]
                runs += 1
    print(runs, "exact matched-normalization tests")


def sign_products():
    # Enumerate the shared signs. Each mask uses independent thinning, conditional
    # on the signs and weights, so its first moment is the weighted inner product.
    count = 0
    for size in range(1, 7):
        for a in product((F(-2), F(0), F(1, 3)), repeat=size):
            q = [F(j+1, size*(size+1)) for j in range(size)]
            rhs = sum(ai*qi**2 for ai, qi in zip(a, q))
            left = F(0)
            for signs in product((-1, 1), repeat=size):
                u = sum(s*ai*qi for s, ai, qi in zip(signs, a, q))
                v = sum(s*qi for s, qi in zip(signs, q))
                left += u*v
            assert left == 2**size * rhs
            count += 1
    print(count, "exact shared-sign averages")


def schedules():
    # Unit absolute constants. Count rounded shots and every repeat without
    # instantiating a transcript. The top may pass unit mass when K is large.
    count = above = levels = 0
    for e, n_power in product((12, 17, 37, 77, 199), (18, 36, 80, 127)):
        n = 2**n_power
        eps = F(1, 2**e)
        u = eps/n
        for d, t in product((10, 10*max(1, isqrt(n)//128), 10*(n//40960)),
                            (24*n_power, isqrt(n), n)):
            assert d % 10 == 0 and 10 <= d <= n//4096
            assert 24*mp.log(n) <= t <= n
            delta = max(F(d, n), t*u)
            K = 0
            while 2**(5*(K+1))*delta <= 1:
                K += 1
            A = 2**K
            assert A**5*delta <= 1 < (2*A)**5*delta
            budget = d/(t**2*u**3)
            m, H = A**2*d, ceil(A**2/(t*u**2))
            assert m <= n
            work = A*d/(m*t**2*u**3)
            pool = 2*d*sum(h*ceil(work/h) for h in (1, 2, t))
            J = max(K, e)
            screen = [ceil((j+1)/(2**j*u)) for j in range(K, J+1)]
            small = m*(3*H + n + sum(screen)) + pool
            assert small*A <= 60*budget
            total = 0
            bias = variance = F(0)
            if K > e:
                above += 1
            for j in range(K, J+1):
                levels += 1
                a, s = 2**j*eps, 2**j*u
                inverse = 1/(s**3*t**2)
                assert t*s <= 1 and inverse >= n and inverse*s >= 1
                L = 3+j+(j-K+3)//4
                bias += a/2**L
                # Each calibration uses two short times, a full-cap mean
                # and the remaining floor halvings, up to a bound of t.
                fixed = n + sum(screen[j-K:])
                prev = 0
                for l in range(L+1):
                    N = d*(1+L)*4**(L-l)
                    fresh = (3*ceil(4**l*inverse) + t*ceil(4**l*inverse/t) + t*4**l)
                    total += N*(fixed+fresh+prev)
                    variance += d*a**2/(4**l*N)
                    prev = fresh
            assert bias <= eps and variance <= eps**2
            assert total*A <= 10**8*(1+K)**3*budget
            count += 1
    assert above > 0
    print(count, "rounded schedules,", levels, "mass levels,", above, "enlarged tops")


if __name__ == "__main__":
    physical()
    assignments()
    sign_products()
    schedules()
