"""Independent finite tests for cr-timing. Run with the repository research venv."""
from functools import lru_cache
from fractions import Fraction
from itertools import combinations, product
from math import ceil, floor, log, sqrt

import mpmath as mp
import numpy as np


def response(p, v, eta, t):
    z = 4 * np.arcsin(np.sqrt(p)) ** 2
    fast = (v + np.sqrt(v * v - 4 * z)) / 2
    slow = z / fast
    return eta / 2 * (-np.expm1(-slow * t) - slow / (fast - slow)
                      * (np.exp(-slow * t) - np.exp(-fast * t)))


def count_pmf(ps):
    a = np.array([1.])
    for p in ps:
        a = np.convolve(a, [1 - p, p])
    return a


def adaptive_tree():
    # One seven-site block per cell with total mass 1/5 across the ten
    # blocks, 20 fixed fillers per cell, the rest zeros. Only the first
    # block's assignment is hidden. The second cell is always intact.
    n, d = 40960, 10
    scale = Fraction(2, 119 * d * 5)
    a = [(9 * scale, Fraction(1, 2))] * 4 + [(8 * scale, Fraction(3, 4))] * 3
    b = [(8 * scale, Fraction(9, 16))] * 4 + [(9 * scale, Fraction(2, 3))] * 3
    assert all(p * eta == r * nu for (p, eta), (r, nu) in zip(a, b))
    for v in (8, 9):
        assert len({sum(e for p, e in block if p == scale * v)
                    for block in (a, b)}) == 1
    fixed = (a + b) * 4 + [(Fraction(1, 250), Fraction(1, 2))] * 200
    active = a + b + fixed
    assert sum(p for p, _ in active) == 1
    assert all(n * p * p <= 1 and 1 <= 2 * eta <= Fraction(3, 2)
               for p, eta in active)
    assert d * 27 < n and n % d == 0
    layouts = list(combinations(range(7), 4))
    actions = list(combinations(range(7), 3))
    overlaps = np.array([[len(set(m).intersection(s)) for s in layouts]
                         for m in actions])
    scores = (7 * overlaps - 12) ** 2
    # The two pool scores are opposites since full blocks have zero sum.
    # Fixed fillers never reverse, so omit them from the pair charge.
    f = np.stack([scores / (48 * k) for k in (3, 11)], axis=2)
    assert np.allclose(f.mean(1), f.mean(1)[0])
    L = log(np.exp(f).mean(1).max())
    assert L < log(3)
    fraction = np.array([1., 11. / (len(active) - 3)])

    @lru_cache(None)
    def laws(t, first):
        # The four possible intersection sizes determine both counts.
        def bits(items):
            p, eta = np.array(items, dtype=float).T
            return response(p, 1.5, eta, t)
        rows = []
        for left, right in ((a, b), (b, a)):
            pa, pb = bits(left)[[0, -1]]
            rest = count_pmf(bits(right + fixed))
            group = []
            for j in range(4):
                x = count_pmf([pa] * j + [pb] * (3 - j))
                y = np.convolve(rest, count_pmf([pa] * (4 - j) + [pb] * j))
                if first:
                    # A policy may retain only bins of a count. The last
                    # bin lies in the extreme upper tail at the first time.
                    y = np.add.reduceat(y, [0, 42, 50, 78])
                group.append(np.outer(x, y).ravel())
            rows.append(group)
        result = np.array(rows)
        assert np.allclose(result.sum(-1), 1) and result.min() > 0
        return result

    def information(joint):
        marginal = joint.mean(1, keepdims=True)
        # Joint is stored conditional on the hidden uniform layout.
        return (joint * np.log(joint / marginal)).sum((1, 2)) / len(layouts)

    def h2(p):
        return ((np.sqrt(p[0]) - np.sqrt(p[1])) ** 2).sum(-1)

    t1, quota = 125, 300
    initial = laws(t1, True)[:, overlaps[0], :]
    chain = h2(initial)
    bound = chain.copy()
    direct = np.zeros_like(chain)
    info = np.zeros(2)
    total = np.zeros(2)
    used = np.zeros(2)
    excess = np.zeros(2)
    bias = np.zeros(2)
    weighted = np.zeros(2)
    stops = 0
    leaves = 0
    for i in range(initial.shape[2]):
        x, ybin = divmod(i, 4)
        p = initial[:, :, i]
        # Choose a test with high posterior squared score under the
        # first orientation as working model, even if that model is false.
        chosen = np.argmax((scores * p[0]).sum(1))
        t2 = 0 if x == 0 and ybin == 0 else (120, 120, 160, 250)[ybin]
        charge = t1 * (f[0] * fraction).sum(1)
        if t2:
            continued = laws(t2, False)[:, overlaps[chosen], :]
            local = h2(continued)
            chain += np.sqrt(p[0] * p[1]) * local
            if (t1 + t2) * fraction.sum() <= quota:
                bound += p.mean(0) * local
                selected = t2 * (f[chosen] * fraction).sum(1)
                bias += (p * (selected - selected.mean())).mean(1)
                charge += selected
                used += p.mean(1)
            else:
                # Drop the complete first-excess subtree.
                bound += p.sum(0)
                excess += p.mean(1)
            joint = p[:, :, None] * continued
        else:
            stops += 1
            joint = p[:, :, None]
        assert joint.min() > 0
        leaves += joint.shape[-1]
        direct += h2(joint)
        total += joint.sum((1, 2)) / len(layouts)
        info += information(joint)
        weighted += (joint.sum(-1) * charge).mean(1)
    assert stops and np.all((used > 0) & (excess > 0) & (excess < .0001))
    assert np.allclose(total, 1) and np.all(info > 0)
    assert np.max(abs(chain - direct)) < 1e-13
    assert np.all(direct <= bound + 1e-13)
    assert bias[0] > 1e-6 and np.all(weighted <= quota * (L + info))
    print(f"adaptive: {len(layouts)} layouts, {leaves} leaves per orientation and layout")
    print("selection gain over fresh assignments", bias, "information in nats", info)
    print("charged score", weighted, "bound", quota * (L + info))
    print("overflow probability", excess)
    print("joint H^2", direct.mean(), "first-excess bound", bound.mean())


def short_calibration():
    # Differentiate the integrated equation at zero mass. For
    # F=(1-Z)/z, F_z(t)=-int_0^t (t-u)^2 u exp(-v u) du / 2.
    def kernel(v, t):
        def moment(k):
            return mp.gammainc(k + 1, 0, v * t) / v**(k + 1)
        return mp.matrix([t * moment(0) - moment(1),
                          -t * moment(1) + moment(2),
                          -(t * t * moment(1) - 2 * t * moment(2) + moment(3)) / 2])

    def boundary(h, v):
        base = kernel(v, 1)
        jac = mp.matrix(2, 2)
        b = mp.matrix(2, 1)
        for i, (t, scale) in enumerate(((2, 1), (h, h))):
            a = kernel(v, t) / scale
            b[i] = a[0] / base[0]
            jac[i, 0] = (a[1] - b[i] * base[1]) / base[0]
            jac[i, 1] = 4 * (a[2] - b[i] * base[2]) / (h * base[0])
        return b, (jac**-1)[1, :]

    def true_ratios(h, v, p):
        z = 4 * mp.asin(mp.sqrt(p))**2
        fast = (v + mp.sqrt(v * v - 4 * z)) / 2
        slow = z / fast

        def signal(t):
            return 1 - (fast * mp.exp(-slow * t) - slow * mp.exp(-fast * t)) / (fast - slow)
        return mp.matrix([signal(2), signal(h) / h]) / signal(1)

    with mp.workdps(75):
        ratios, residuals = [], []
        for n in (10**14, 10**24):
            for h, v, p in product((3, 10, floor(24 * log(n))),
                                   map(mp.mpf, ("1", "1.5", "2")),
                                   (mp.mpf(".01") / n, mp.mpf(1) / n, 1 / mp.sqrt(n))):
                x = h * p
                b, ell = boundary(h, v)
                exact = true_ratios(h, v, p)
                # Relative error is O(x) at exact damping.
                residuals.append(abs((ell * (exact - b))[0] - x) / x**2)
                errors = []
                for divisor in (8, 16):
                    delta = (1 if v < 2 else -1) * mp.sqrt(x) / divisor
                    shifted, row = boundary(h, v + delta)
                    errors.append(abs((row * (b - shifted))[0]))
                    assert abs((row * (exact - shifted))[0] / x - 1) < mp.mpf(".2")
                ratios.append(float(errors[0] / errors[1]))
        assert max(residuals) < 100
        assert all(3.9 < r < 4.1 for r in ratios)
        print(f"short: {len(ratios)} settings, quadratic remainder / x^2 <= "
              f"{float(max(residuals)):.6g}, damping error ratios {min(ratios):.6g}..{max(ratios):.6g}")


def binomial_grid(trials, q):
    # Recurrence out from a mode, renormalized on a wide central window.
    # Use integers for trials (can exceed 2^53). Diagnostic only.
    mode = floor((trials + 1) * q)
    radius = ceil(12 * sqrt(trials * q) + 32)
    lo, hi = max(0, mode - radius), min(trials, mode + radius)
    j = np.arange(lo, hi + 1)
    prob = np.ones(len(j))
    k = mode - lo
    odds = q / (1 - q)
    if k:
        cur = j[k:0:-1]
        prob[:k] = np.cumprod(cur / ((float(trials) - cur + 1) * odds))[::-1]
    cur = j[k:-1]
    prob[k+1:] = np.cumprod(((float(trials) - cur) * odds) / (cur + 1))
    prob /= prob.sum()
    assert abs((prob * j).sum() - trials * q) < 1e-8
    return j / float(trials), prob


def long_calibration():
    def c(t, v):
        return 2 * (t * v + np.expm1(-t * v)) / v**2

    def hit(q, M):
        return -np.expm1(float(M) * np.log1p(-q))

    # Invert c2/c1 by interpolation, including both projection endpoints.
    grid = np.linspace(2., 1., 100001)
    ratios = c(2, grid) / c(1, grid)
    assert (np.diff(ratios) > 0).all()
    coeff = grid**2 * c(1, grid) / 8
    n = 10**16
    rho, cutoff = .001, .02
    durations = [(ceil(24 * log(n)), 10), (10**8, 10**8), (n, 10)]
    sizes = [100, 1600]
    summaries = []
    for v, eta, scale in product((1., 1.5, 2.), (.5, .75), (.01, 1., 2.)):
        p = scale / n
        r1, r2 = response(p, v, eta, np.array([1, 2]))
        fast = (v + sqrt(v * v - 16 * np.arcsin(sqrt(p))**2)) / 2
        slow = 4 * np.arcsin(sqrt(p))**2 / fast
        for P in sizes:
            y, masses = binomial_grid(P * n, r1)
            z, prob = binomial_grid(P * n, r2)
            keep = y >= cutoff / n
            miss = masses[~keep].sum()
            y, masses = y[keep], masses[keep]
            assert max(y) < 2 / sqrt(n)
            multiplier = np.interp(z[None, :] / y[:, None], ratios, coeff)
            for T, d in durations:
                M = (d * n + T - 1) // T
                L = np.minimum(T // 3, np.floor(rho / y))
                assert np.all((L >= 6 * log(n)) & (3 * L <= T))
                def diff(rate):
                    return np.exp(-rate * L) * np.expm1(-rate * L)**2
                D = eta / 2 * (fast * diff(slow) - slow * diff(fast)) / (fast - slow)
                factor = D / (y * L**2 * p) * hit(r1, M) / hit(y, M)
                relative = np.abs(factor[:, None] * multiplier - 1)
                avg = miss + (masses * (relative * prob).sum(1)).sum()
                assert np.isfinite(avg)
                summaries.append((scale, P, T, avg))
    print(f"long: {len(summaries)} pilot distributions and designs")
    for P in sizes:
        bulk = max(a for s, k, _, a in summaries if k == P and s >= 1)
        tiny = max(a for s, k, _, a in summaries if k == P and s < 1)
        print(f"P={P} max relative absolute error, bulk {bulk:.6f}, tiny {tiny:.6f}")
        assert tiny > .9
        assert bulk < (1 if P == sizes[0] else .4)


def mixed_cells():
    # All expected unweighted counts agree analytically, even with a
    # near-cap component and varying block damping. Test the weighted
    # long-shot conditional means with exact (population) pilots.
    n, d = 10**24 + 37, 10
    root = 10**12 + 1
    b, rare = n // (7 * d), root // (20 * d)
    top = Fraction(1, 9 * root)
    bulk = (Fraction(2, 119 * d) - rare * top) / (b - rare)
    half = (b - rare) // 2
    blocks = [(rare, top, 2.), (half, bulk, 1.), (b - rare - half, bulk, 1.5)]
    assert n % d and 7 * b <= n // d
    assert 0 < bulk < top and n * (9 * top)**2 <= 1
    assert sum(k * unit for k, unit, _ in blocks) * d * 119 == 2
    types = [[(4, 9, .5), (3, 8, .75)], [(4, 8, 9 / 16), (3, 9, 2 / 3)]]
    vgrid = np.linspace(2., 1., 100001)
    c1 = 2 * (vgrid + np.expm1(-vgrid)) / vgrid**2
    ratio = (2 * vgrid + np.expm1(-2 * vgrid)) / (vgrid + np.expm1(-vgrid))
    worst = 0
    truth = np.array([60, 59]) * (2 / (119 * d))
    for T in (ceil(24 * log(n)), root, n):
        means, weighted = np.zeros(2), np.zeros(2)
        for sign, rows in enumerate(types):
            for (k, unit, v), (m, a, eta) in product(blocks, rows):
                p = float(a * unit)
                y, z = response(p, v, eta, np.array([1, 2]))
                coeff = np.interp(z / y, ratio, vgrid**2 * c1 / 8)
                L = min(T // 3, floor(1e-6 / y))
                assert 3 * L <= T and L >= 6 * log(n)
                fast = (v + sqrt(v * v - 16 * np.arcsin(sqrt(p))**2)) / 2
                slow = 4 * np.arcsin(sqrt(p))**2 / fast
                def diff(r):
                    return np.exp(-r * L) * np.expm1(-r * L)**2
                curved = eta / 2 * (fast * diff(slow) - slow * diff(fast)) / (fast - slow)
                # Screen probability cancels exactly for y=q.
                weighted[sign] += float(k * m) * coeff * curved / (y * L**2)
                means[sign] += float(k * m) * response(p, v, eta, float(T))
        assert abs(means[0] - means[1]) < 1e-12 * means[0]
        worst = max(worst, d / 2 * abs(weighted - truth).sum())
        assert weighted[0] > weighted[1]
    assert worst < 1 / 4096
    print(f"mixed cells: three caps, population-pilot absolute cell error sum <= {worst:.7g}")


if __name__ == "__main__":
    adaptive_tree()
    short_calibration()
    long_calibration()
    mixed_cells()
