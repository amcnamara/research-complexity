"""Finite and numerical checks for the cr-prefix proof. Run with Python and mpmath."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, isqrt, log, sqrt

import mpmath as mp


def rates(gamma, p):
    z = 4 * mp.asin(mp.sqrt(p))**2
    slow = 2*z/(gamma+mp.sqrt(gamma**2-4*z))
    return slow, gamma-slow


def response(gamma, p, t):
    slow, fast = rates(gamma, p)
    return (-mp.expm1(-t*slow) - slow/(fast-slow) *
            (mp.exp(-t*slow)-mp.exp(-t*fast)))/2


def pair(gamma, s, cap):
    p = s/cap
    q = response(gamma, p, 1)
    return mp.matrix([response(gamma, p, 2)/q, response(gamma, p, cap)/(cap*q)])


def large(gamma, w, p):
    A = response(gamma, p, 1)/p
    R = response(gamma, p, 1/(p*w))
    return mp.matrix([response(gamma, p, 2)/(p*A), w*R/A, p*A/R])


def jacobian(fun, point):
    columns = []
    # Symmetric differences well within the positive-mass, positive-w chart.
    for k, x in enumerate(point):
        step = x * mp.mpf("1e-30")
        plus, minus = list(point), list(point)
        plus[k], minus[k] = x+step, x-step
        columns.append((fun(*plus)-fun(*minus))/(2*step))
    return mp.matrix([[v[j] for v in columns] for j in range(len(point))])


def c(g, t):
    return 2*(t/g + mp.expm1(-g*t)/g**2)


def beta(g, s):
    return -mp.expm1(-4*s/g)/(2*s*c(g, 1))


def physical():
    mp.mp.dps = 160
    small_count = large_count = corrections = total = 0
    min_small = min_large = mp.inf
    for power, g in product((16, 32, 56), map(mp.mpf, ("1", "1.5", "2"))):
        n = 2**power
        tiny = mp.mpf("1e-60")/n
        for cap in (int(mp.ceil(24*mp.log(n))), max(isqrt(n), 512), n):
            L = cap//3
            for p in (tiny, mp.mpf(1)/n**4, mp.mpf(1)/(4096*n), mp.mpf(1)/n,
                      *[mp.mpf(s)/cap for s in ("0.2", "1", "1.5", "2", "3", "25")],
                      1/mp.sqrt(n)):
                if p > 1/mp.sqrt(n):
                    continue
                total += 1
                s = cap*p
                slow, fast = rates(g, p)
                J = (fast/(2*(fast-slow)) * mp.exp(-L*slow) * mp.expm1(-L*slow)**2)
                e = (-slow/(2*(fast-slow)) * mp.exp(-L*fast) * mp.expm1(-L*fast)**2)
                D = 2*response(g, p, 2*L)-response(g, p, L)-response(g, p, 3*L)
                assert abs(D-J-e) < mp.mpf("1e-138")*p
                assert abs(e) < 10*p/n**6
                if p == tiny and power == 16 and cap == 267 and g == 1:
                    assert D < 0 < J
                actual = pair(g, s, cap)
                inferred = mp.findroot(lambda v: c(v, 2)/c(v, 1)-actual[0], g)
                if s <= 1:
                    assert actual[1] > beta(inferred, mp.mpf(4)/3)
                if s >= 2:
                    assert actual[1] < beta(inferred, mp.mpf(5)/3)
                if s <= 2:
                    small_count += 1
                    det = abs(mp.det(jacobian(lambda v, z: pair(v, z, cap), (g, s))))
                    min_small = min(min_small, det)
                    assert det > mp.mpf("1e-5")
                    for eta in (mp.mpf(".5"), mp.mpf(".75")):
                        q = eta*response(g, p, 1)
                        coef = s**2*response(g, p, 1)/(p*J)
                        assert mp.almosteq(eta*J*coef/(cap**2*q), p, rel_eps=mp.mpf("1e-100"))
                if s >= 1:
                    large_count += 1
                    w = 1/s
                    det = abs(mp.det(jacobian(large, (g, w, p))))
                    min_large = min(min_large, det)
                    assert det > mp.mpf("1e-5")
                    coords = large(g, w, p)
                    assert mp.norm(actual-mp.matrix([coords[0], coords[1]])) < mp.mpf('1e-130')
                    assert mp.almosteq(coords[2], response(g, p, 1)/response(g, p, cap))
                if s <= mp.mpf(".25"):
                    # In (10), both inputs are on the chi = 1 plateau. Perturb
                    # the two ratios jointly and also the pilot denominator.
                    def ratios(v, z):
                        return pair(v, z, cap)
                    for step in map(mp.mpf, ("1e-4", "1e-12", "1e-36")):
                        point = (g+step*(1 if g < 2 else -1), s+step)
                        inv = jacobian(ratios, point)**-1
                        update = (inv*(actual-ratios(*point)))[1]
                        corrected = point[1]+update/(1+step)
                        assert abs(corrected-s) < 100*step**2
                        corrections += 1
    print(total, "physical settings,", corrections, "ratio corrections")
    print("small/large Jacobians", small_count, large_count, "minimum absolute determinants",
          mp.nstr(min_small, 7), mp.nstr(min_large, 7))


def convolve(law, trial):
    out = defaultdict(F)
    for v, prob in law.items():
        for x, weight in trial.items():
            out[v+x] += prob*weight
    return out


def waits_and_clipping():
    # The time factor is suppressed. Use signed artificial calibration draws
    # with known mean. Allow repeated hits on the same label.
    cases = clips = 0
    for q, cap, slope in product((F(1, 25), F(1, 5), F(3, 4)), (2, 4, 7), (2, 4)):
        wait = {k: (1-q)**(k-1)*(q if k < cap else 1) for k in range(1, cap+1)}
        assert sum(wait.values()) == 1
        assert sum(k*v for k, v in wait.items()) == (1-(1-q)**cap)/q
        trial = defaultdict(F)
        trial[0] = 1-q
        for a, b in product(wait, repeat=2):
            trial[-a*b] += q*wait[a]*wait[b]*F(2, 3)
            trial[slope*a*b] += q*wait[a]*wait[b]*F(1, 3)
        mean = F(slope-2, 3)*(1-(1-q)**cap)**2/q
        var = sum((k-mean)**2*v for k, v in trial.items())
        law = {0: F(1)}
        for m in range(1, 6):
            law = convolve(law, trial)
            assert sum(law.values()) == 1
            avg = {F(k, m): v for k, v in law.items()}
            assert sum(x*v for x, v in avg.items()) == mean
            assert sum((x-mean)**2*v for x, v in avg.items()) == var/m
            for W in (2*abs(mean)+F(1, 2), 2*abs(mean)+F(cap**2, m)):
                error = sum(abs(x-max(-W, min(W, x)))*v for x, v in avg.items())
                assert W*error <= 2*var/m
                cases += 1
                clips += int(error > 0)
    assert clips > cases//2
    print(cases, "exact wait/clip laws,", clips, "with active clipping")


def antithetic():
    # The finite telescoping identity for a nonlinear smooth function on [0,1].
    def law(n, p):
        return {F(i, n): comb(n, i)*p**i*(1-p)**(n-i) for i in range(n+1)}

    def g(t):
        return t**3-2*t**2+3*t

    tests = 0
    for p in (F(1, 12), F(1, 2), F(3, 4)):
        approx = p*g(1)+(1-p)*g(0)
        for level in range(1, 7):
            half = law(2**(level-1), p)
            second = F(0)
            for a, b in product(half, repeat=2):
                d = g((a+b)/2)-(g(a)+g(b))/2
                approx += d*half[a]*half[b]
                second += d**2*half[a]*half[b]
            assert approx == sum(g(x)*v for x, v in law(2**level, p).items())
            assert 4**level * second <= 1
            tests += 1
    print(tests, "exact antithetic level identities")


def mixed_budget():
    tests = tiny = 0
    for power, e in product((16, 32, 64, 120), (12, 18, 36, 72, 203, 601)):
        n, eps = 2**power, F(1, 2**e)
        for t, d in product((24*power, max(512, isqrt(n)), n),
                            (10, 10*max(1, isqrt(n)//256), 10*(n//40960))):
            assert 24*log(n) <= t <= n and 10 <= d <= n//4096
            u, z, r = eps/n, t*eps/n, F(d, n)
            B = d/(t**2*u**3)
            H, L = B*z, B*r
            assert L*n/u == H**2 == B*d/u
            if eps < F(1, n**3):
                assert n*ceil(1/(t*u**2)) <= 2*L
                assert H <= L
                tiny += 1
            else:
                for x in (0, H/3, H, 2*H, B/32, B):
                    # Unit design constants, with integer prefix and mask counts.
                    wait = x <= 2*H
                    M = ceil(H/n) if wait else x//n
                    assert M >= d/eps**2 and (wait or n*M <= x)
                    W = (1+M*u)/(M*t*t*u*u)
                    remaining = d*t*ceil(d*W*n/(t*eps**2)) + (M*n if wait else 0)
                    target = max(L, H**2/(H+x))
                    assert remaining <= 8*target
                    assert target*(d/u+x+target) >= H**2/2
                    tests += 1
    for k in range(12, 61):
        n, eps, d = 2**(4*k), F(1, 2**k), 10
        for t, exponents in ((n, (14, 12, 13, 11)), (isqrt(n), (22, 16, 19, 14))):
            # Exponents in eighths of n. k need not be even, so square the bounds.
            B = d*n**3/(t**2*eps**3)
            H, L = B*t*eps/n, B*d/n
            x2 = B*H
            y2 = max(L**2, H**4/x2)
            a, b, c, e = exponents
            assert B**2 == d**2*2**(a*k) and H**2 == d**2*2**(b*k)
            assert x2 == d**2*2**(c*k)
            assert y2 == (d**2 if t == n else d**4)*2**(e*k)
    print(tests, "rounded budgets,", tiny, "tiny-tolerance budgets, 98 endpoint comparisons")


def adaptive_control():
    # Four physical pairs of nine-site blocks in two groups. This small
    # channel conditions on one assignment of the five distinguished sites.
    # Keep just the first count on masks using one such position per block.
    def law(vector):
        probs = [1.]
        for q in vector:
            out = [0.] * (len(probs)+1)
            for j, p in enumerate(probs):
                out[j] += p*(1-q)
                out[j+1] += p*q
            probs = out
        return probs

    def h2(p, q):
        return sum((sqrt(a)-sqrt(b))**2 for a, b in zip(p, q))

    def js(p, q):
        return sum((a*log(2*a/(a+b))+b*log(2*b/(a+b)))/2 for a, b in zip(p, q))

    masks = (3, 12)
    checks = 0
    for t in (2, 12, 37):
        values = [float(eta*response(mp.mpf('1.5'), mp.mpf(units)/792, t))
                  for units, eta in ((12, mp.mpf('.5')), (10, mp.mpf('.6')))]

        def prob(xi, bit, swap=0):
            return values[((xi ^ swap) >> bit) & 1]

        def prefix(xi):
            first = law([prob(xi, 0), prob(xi, 2)])
            out = [first[0]]  # request disclosure on zero
            for k, bits in ((1, (1, 3)), (2, (2, 3))):
                out.extend(first[k]*v for v in law([prob(xi, b) for b in bits]))
            return out

        def suffix(xi, swap, k):
            start = 2*(k % 2)
            return law([prob(xi, b, swap) for b in (start, start+1)])

        prefixes = [prefix(xi) for xi in range(16)]
        for mask in masks:
            def avg(fun, flip):
                return sum(fun(prefixes[x], prefixes[x ^ flip]) for x in range(16))/16
            info = avg(js, mask)
            assert avg(h2, mask) <= 4*info + 1e-14
            assert info <= sum(avg(js, k) for k in (1, 2, 4, 8) if k & mask) + 1e-14
            for swap, orientation in product(range(16), (0, 3, 12, 15)):
                x = swap ^ orientation
                y = x ^ mask
                p, q = prefixes[x], prefixes[y]
                path_p, path_q = [], []
                acc = h2(p, q)
                for k, (a, b) in enumerate(zip(p, q)):
                    u, v = suffix(x, swap, k), suffix(y, swap, k)
                    path_p.extend(a*s for s in u)
                    path_q.extend(b*s for s in v)
                    acc += sqrt(a*b)*h2(u, v)
                assert abs(sum(path_p)-1) < 1e-14
                assert abs(acc-h2(path_p, path_q)) < 1e-14
                checks += 1
    print(checks, "adaptive prefix/suffix affinity checks on small physical channels")


if __name__ == "__main__":
    physical()
    waits_and_clipping()
    antithetic()
    adaptive_control()
    mixed_budget()
