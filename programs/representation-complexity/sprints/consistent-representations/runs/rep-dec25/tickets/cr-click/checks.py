"""Deterministic component tests for the click timing and exposure comparisons."""

from functools import lru_cache
from itertools import product
from math import comb, isqrt

import mpmath as mp

mp.mp.dps = 80
R = mp.mpf


def close(a, b, tol='1e-57'):
    assert abs(a-b) <= R(tol)*max(1, abs(a), abs(b)), (a, b)


def cycles():
    # Mix exact conditional laws (up to precision) over geometric run lengths.
    # Retain only the first 12 masses. Dropped high record numbers cannot return.
    trials = 0
    for z in map(R, ('0', '1e-12', '.01', '.3', '.75', '.95')):
        pmf = [R(1)] + [R(0)]*11
        out = [R(0)]*len(pmf)
        tail = R(1)
        k = 0
        while tail > R('1e-68'):
            for j in range(len(out)):
                out[j] += (1-z)*tail*pmf[j]
            tail *= z
            k += 1
            for j in reversed(range(len(out))):
                pmf[j] += ((pmf[j-1] if j else 0) - pmf[j])/k
        lam = -mp.log1p(-z)
        for j, p in enumerate(out):
            close(p, mp.exp(-lam)*lam**j/mp.factorial(j))
            trials += 1
    print('cycle masses', trials)


def split_cost(blocks):
    # Each entry is (number of sites, intensity per site).
    mu = sum(n*q for n, q in blocks)
    size = sum(n for n, _ in blocks)
    m = 1
    survival = R(1)
    cost = stop = R(0)
    while survival*m > R('1e-65'):
        p0 = mp.fprod((1+mp.expm1(-q)/m)**n for n, q in blocks)
        growth = mp.fprod((1+mp.expm1(q)/m)**n for n, q in blocks)
        empty = (1-R(1)/m)**size
        # Empty subpools are skipped in both stages.
        cost += survival*6*(1-empty)
        hit = survival*p0**6
        stop += hit
        cost += hit*m*(growth-empty)
        assert 1-p0**6 <= 6*mu/m + R('1e-60')
        assert hit*growth <= mp.exp(-mu/m)*(1+R('1e-60'))
        assert growth <= mp.exp(2*mu/m)*(1+R('1e-60'))
        survival *= 1-p0**6
        m *= 2
    close(stop, 1)
    return cost/(1+mu)


def split():
    ratios = []
    for n in (1, 7, 64, 4096, 10**9):
        for q in map(R, ('0', '1e-18', '.001', '.1', '1')):
            ratios.append(split_cost([(n, q)]))
            ratios.append(split_cost([(n, q), (19, R('.605')), (300, R('1e-5'))]))
    assert min(ratios) > 0 and max(ratios) < 80
    print('split tests', len(ratios), 'cost/(1+mu)', float(min(ratios)), float(max(ratios)))


@lru_cache(maxsize=None)
def pair(n, d, t):
    b = n//d
    def response(factor, eta):
        p = R(factor)/(5*d*b)
        assert 0 < p <= 1/mp.sqrt(n)
        omega = 4*mp.asin(mp.sqrt(p))**2
        fast = (1+mp.sqrt(1-4*omega))/2
        slow = omega/fast
        return eta*(-mp.expm1(-slow*t)-slow/(fast-slow) *
                    (mp.exp(-slow*t)-mp.exp(-fast*t)))/2
    return response(6, R(1)/2), response(4, R(3)/4)


def divergence(a, b):
    lo, hi = sorted((a, b))
    if not lo:
        assert not hi
        return R(0)
    delta = hi-lo
    r = mp.exp(-lo)
    diff = -r*mp.expm1(-delta)
    j = diff*(delta+mp.log1p(diff/(-mp.expm1(-lo))))
    assert 0 <= j <= delta**2/mp.expm1(lo)*(1+R('1e-53'))
    if hi < 75:
        x, y = mp.exp(-lo), mp.exp(-hi)
        close(j, (x-y)*(mp.log(x/y)+mp.log((1-y)/(1-x))))
    return j


def physical():
    contrasts = []
    saturation = []
    costs = []
    for n in (40960, 41137, 131072, 10**6, 2**32, 2**52):
        for d in sorted({10, 10*(n//40960)}):
            b = n//d
            g = d//2
            assert 5*d*b*R(1)/(5*d*b) == 1 and n-d*b < d
            for t in sorted({1, 2, *range(3, 25), int(24*mp.log(n)), isqrt(n), n//8, n}):
                v = R(t)/n
                lo, hi = pair(n, d, t)
                gap = abs(hi-lo)
                assert v/10 < min(lo, hi) <= max(lo, hi) < 3*v
                assert gap < 3*v**2
                if t >= 3:
                    contrasts.append((hi-lo)/v**2)
                    m = min(b, n//t)
                    p_gap = mp.exp(-m*lo)*(-mp.expm1(-m*gap))
                    assert p_gap > m*v**2/500
                    # Compare separate schedules before and after thresholding.
                    H, L, B = d*n**2/R(t), (R(d)*n/t)**2, d*n**3/R(t)**2
                    click = d*t*mp.ceil(1/(m*v**3))
                    blind = t*mp.ceil(d/v**3)
                    assert max(H, L) <= click <= 4*max(H, L)
                    assert B <= blind <= 2*B
                    long = t >= 24*mp.log(n)
                    M = mp.ceil(d*(1/v if long else 1/mp.sqrt(v)))
                    U = 1+n/M
                    assert t/U <= d+1
                    X = n*M if long else M*n**2/t
                    Y = d*t+L*U
                    assert X+Y <= 6*(L+(H if long else B*mp.sqrt(v)))
                    costs.append((X/B, Y/B))
                # r logical pairs, s positions per pair, all aligned.
                for r in sorted({1, 2, g}):
                    for s in sorted({1, min(b, max(1, n//t)), b}):
                        k = r*s
                        a, z = sorted((lo, hi))
                        j = r*divergence(k*a, k*a+s*gap)
                        limit = min(4*gap**2/a**2, 2*b*gap**2/a)
                        assert j <= limit*(1+R('1e-50'))
                        saturation.append(j/limit)
    assert min(contrasts) > R('.01')
    print('pair tests', len(contrasts), 'scaled contrast', float(min(contrasts)),
          float(max(contrasts)), 'masks', len(saturation), 'max fraction', float(max(saturation)))
    print('separate stage schedules', len(costs))

def kl(p, q):
    return mp.fsum(x*mp.log(x/y) for x, y in zip(p, q) if x)


def average_info(paths, flip):
    values = []
    for omega, p in paths.items():
        q = paths[flip(omega)]
        values.append(kl(p, [(x+y)/2 for x, y in zip(p, q)]))
    return mp.fsum(values)/len(paths)


def toggle(v, j):
    return v[:j]+(1-v[j],)+v[j+1:]


def adaptive():
    # Two logical signs. Use two physical pairs per sign. Every unused
    # physical pair lands wholly in the complement, with fixed total mean.
    n, d = 40960, 10
    b = n//d

    @lru_cache(maxsize=None)
    def law(a, count, time):
        plus, minus = pair(n, d, time)
        mean = a*plus+(count-a)*minus
        total = d*b*(plus+minus)/2
        def bits(mu):
            return mp.exp(-mu), -mp.expm1(-mu)
        return tuple(x*y for x, y in product(bits(mean), bits(total-mean)))

    def orient(s, swaps):
        return tuple(s[j//2] ^ swaps[j] for j in range(4))

    # First stage has one bit from a small mask and one from a dense one.
    first = {xi: law(xi[0]+xi[1]+xi[2], 3, 1) for xi in product(range(2), repeat=4)}
    prefix, full, tree = {}, {}, {}
    events = [R(0)]*4
    for omega in product(product(range(2), repeat=2), product(range(2), repeat=4)):
        signs, swaps = omega
        xi = orient(signs, swaps)
        prefix[omega] = p = first[xi]
        # Neither clicked: stop. Complement only: measure one disclosed site.
        # Rare small-pool click: measure four sites or concentrate on one pair.
        tree[omega] = ((R(1),), law(signs[0], 1, n//8),
                       law(2*sum(signs), 4, n), law(2*signs[1], 2, n))
        full[omega] = tuple(prob*r for prob, dist in zip(p, tree[omega]) for r in dist)
        close(mp.fsum(full[omega]), 1)
        events = [x+y/64 for x, y in zip(events, p)]
    assert 0 < events[2]+events[3] < R('.001') and min(events) > 0
    bound = sum(average_info(first, lambda x: toggle(x, i)) for i in range(4))
    blind = after = charge = R(0)
    for j in range(2):
        def other(omega):
            s, w = omega
            return toggle(s, j), w
        v = average_info(prefix, other)
        blind += v
        after += average_info(full, other)-v
        for omega, p in prefix.items():
            for i, prob in enumerate(p):
                charge += prob*kl(tree[omega][i], tree[other(omega)][i])/len(prefix)
    assert 0 < blind <= bound and 0 < after <= charge and charge < 2
    duration = (0, n//8, n, n)
    suffix = mp.fsum(t*prob for t, prob in zip(duration, events))
    # Integrate the two sign bounds (6) over all histories and both pools.
    saturation = R(0)
    for t, prob in zip(duration[1:], events[1:]):
        low, high = pair(n, d, t)
        gap = high-low
        saturation += 2*prob*min(4*gap**2/low**2, 2*b*gap**2/low)
    assert charge <= saturation and suffix > duration[1]*events[1]
    print('expected additional and total duration', float(suffix), float(1+suffix))
    print('adaptive worlds', len(full), 'leaves', len(next(iter(full.values()))),
          'rare', float(events[2]+events[3]))
    print('prefix information and ceiling', float(blind), float(bound),
          'additional and charge', float(after), float(charge))


def logpsi(z):
    return mp.log(mp.expm1(z)/z) if z else R(0)


def h2(z, w, k):
    rate = (logpsi(z)+logpsi(w))/2-logpsi(mp.sqrt(z*w))
    assert rate >= 0
    return -2*mp.expm1(-k*rate)


def image():
    floors = []
    ceilings = []
    for K in (1, 4, 16, 64, 256):
        for cap in (R('1e-8'), R('.03'), R('.8'), R(1), R('1.1'), mp.sqrt(K), R(K), 2*R(K)):
            scale = min(1, cap*min(1, cap)/K)
            t = min(cap, K)
            s = t/2 if cap <= 1 else t-mp.sqrt(t)/64
            z, w = t/K, s/K
            p, q = -mp.expm1(-z), -mp.expm1(-w)
            posterior = upper = moment = R(0)
            for k in range(K+1):
                a = comb(K, k)*p**k*(1-p)**(K-k)
                b = comb(K, k)*q**k*(1-q)**(K-k)
                # All arrangements with a common count k have the same posterior.
                posterior += a*b/(2*(a+b))*h2(z, w, k)
                plug = -mp.log1p(-min(R(k)/K, 1-mp.exp(-1))) if cap > 1 else R(0)
                upper += a*h2(z, plug, k)
                moment += a*k*(R(k)/K-p)**2
            close(moment, p**2*(1-p)+p*(1-p)*(1-2*p)/K)
            assert 0 < posterior <= scale and upper < 20*scale
            floors.append(posterior/scale)
            ceilings.append(upper/scale)
    # Scalar lower bound without a consistency constraint.
    for a in map(R, ('.01', '.1', '1', '4')):
        K = 10**18
        b = a+1/mp.sqrt(K)
        p, q = mp.exp(-a), mp.exp(-b)
        bit = (mp.sqrt(p*q)+mp.sqrt((1-p)*(1-q)))**K
        ideal = mp.exp(-K*(mp.sqrt(a)-mp.sqrt(b))**2/2)
        assert bit > ideal
        close(bit, mp.exp(-1/(8*mp.expm1(a))), '1e-7')
        close(ideal, mp.exp(-1/(8*a)), '1e-7')
    print('exposure tests', len(floors), 'scaled minimum Bayes floor',
          float(min(floors)), 'maximum construction', float(max(ceilings)))


if __name__ == "__main__":
    cycles()
    split()
    physical()
    adaptive()
    image()
