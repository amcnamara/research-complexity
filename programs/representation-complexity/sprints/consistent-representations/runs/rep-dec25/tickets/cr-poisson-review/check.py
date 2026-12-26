"""Finite adverse tests for cr-poisson-review. Run with assertions enabled."""
from functools import lru_cache
from itertools import combinations, product
from math import isqrt

import mpmath as mp
import numpy as np

mp.mp.dps = 110
R = mp.mpf


def close(x, y, tol="1e-50"):
    assert abs(x-y) <= R(tol)*max(1, abs(x), abs(y)), (x, y)


def swaps():
    # A small combinatorial test. A logical pair has two physical pairs.
    # All 10 cells can occur together. This tests the hidden table map,
    # independently of any response model or lower bound on n.
    g, m = 5, 2
    logical = range(1 << g)
    table = range(1 << (m*g))
    lifts = [sum(3 << (2*j) for j in range(g) if s >> j & 1) for s in logical]
    mult = [0]*len(table)
    for x, w in product(lifts, table):
        mult[x ^ w] += 1
    assert set(mult) == {len(logical)}
    # Every orientation fixes a uniform physical prior, but the permutation
    # table can recover every logical bit given that physical pattern.
    for x in lifts:
        assert {x ^ w for w in table} == set(table)
    masks = np.array(list(product((0, 1), repeat=2*g)))
    mass = np.array([[4 + 2*((x >> j & 1) ^ (j % 2)) for j in range(2*g)] for x in lifts])
    assert (mass.sum(1) == 10*g).all()
    for x, row in zip(logical, mass, strict=True):
        vals = (mass-row) @ masks.T
        assert list(vals.max(1)) == [2*(x ^ y).bit_count() for y in logical]
    print("logical worlds", sum(mult), "physical patterns", len(mult),
          "union answer differences", len(logical)**2*len(masks))


def response(p, t, gamma, eta):
    gamma, eta, p = map(R, (gamma, eta, p))
    disc = mp.sqrt(gamma**2-16*mp.asin(mp.sqrt(p))**2)
    slow = (gamma-disc)/2
    fast = gamma-slow
    return eta*(1-(fast*mp.exp(-slow*t)-slow*mp.exp(-fast*t))/disc)/2


def poisson_kl(p, q):
    # Stable near equal means. Equal support throughout the physical test.
    diff = (p-q)/q
    return np.maximum(0., q*((1+diff)*np.log1p(diff)-diff))


def adaptive():
    # One partially observed seven-site block in each of two cell pairs.
    # Reverse just the first sign. Others and all whole blocks have identical
    # total means on the two endpoints. The denominator depends on BOTH
    # layouts. All counts are binned, with both infinite tails included.
    n, d = 40979, 10
    b = n//(7*d)
    a = 2/(R(119)*d*b)
    assert 7*b <= n//d and n % d != 0 and 9*a <= 1/mp.sqrt(n)
    layouts = list(combinations(range(7), 4))
    m = len(layouts)
    # (index mask in block of pair 1, mask in block of pair 2, duration)
    designs = [((0, 1, 4), (1, 3), n//2), ((4,), (1, 2), n),
               ((0, 1, 2, 3), (0, 5), n//3), ((2, 5, 6), (0,), n),
               (tuple(range(7)), (0, 1, 3), n)]
    laws, local, proxies, prices = [], [], [], []
    for m1, m2, t in designs:
        A1 = response(9*a, t, "1.5", ".5")
        A2 = response(8*a, t, "1.5", ".75")
        B1 = response(8*a, t, "1.5", ".5625")
        B2 = response(9*a, t, "1.5", R(2)/3)
        close(4*A1+3*A2, 4*B1+3*B2)
        total = d*b*(4*A1+3*A2)
        center = int(mp.ceil(total))
        cutoff = center+int(3*mp.sqrt(total))

        @lru_cache(None)
        def bins(first):
            low = [mp.exp(-first)*first**k/mp.factorial(k) for k in range(4)]
            left = np.array(list(map(float, low+[1-sum(low)])))
            complement = total-first
            lo = mp.gammainc(center, complement, mp.inf, regularized=True)
            hi = mp.gammainc(cutoff, 0, complement, regularized=True)
            return np.outer(left, list(map(float, (lo, 1-lo-hi, hi)))).ravel()

        def counts(mask):
            return [len(set(s) & set(mask)) for s in layouts]

        x, y = counts(m1), counts(m2)
        score = np.array([7*u-4*len(m1) for u in x], dtype=float)
        expected = np.array([[[i*z1+(len(m1)-i)*z2+j*A1+(len(m2)-j)*A2
                              for j in y] for i in x] for z1, z2 in ((A1, A2), (B1, B2))])
        obs = np.array([bins(weight) for weight in expected.flat]).reshape(2, m, m, -1)
        assert np.all(obs > 0) and np.max(abs(obs.sum(-1)-1)) < 1e-14
        laws.append(obs)
        # Unbinned comparison (the actual binned experiment can only cost less).
        costs = np.zeros((2, m, m))
        envelopes = np.zeros(m)
        maxprice = 0.
        for means, k, nj, v in [(expected, len(m1)+len(m2), len(m1), score),
                                 (total-expected, 7*d*b-len(m1)-len(m2),
                                  14*b-len(m1), -score)]:
            mu = means.astype(float)
            divergence = poisson_kl(mu, mu[::-1])
            assert np.max(np.abs(mu[0]-mu[1]-float((A1-B1)/3)*v[:, None])) < 1e-11
            # Use the maximum observed multiple over both signs and all
            # layouts for this finite design. Check exponential moment.
            f = v**2/(343*nj)
            assert np.exp(f).mean() <= 3
            w = np.divide(divergence, f[None, :, None], out=np.zeros_like(divergence),
                          where=(f[None, :, None] > 0)).max()
            assert (divergence <= w*f[None, :, None]+1e-15).all()
            assert w <= 1000*(t/n)**3*nj/k
            envelopes += w*f
            costs += divergence
            maxprice += w
        local.append(costs)
        prices.append(maxprice)
        proxies.append(envelopes)
    # Make a second design depend on both counts, with immediate stopping
    # or a rare branch triggered by a large count in the second pool.
    paths = []
    for i in range(laws[0].shape[-1]):
        l, r = divmod(i, 3)
        j = 3 if r == 2 else 0 if l == r == 0 else 4 if l >= 4 else 1 if l < 2 else 2
        paths.append(j)
    assert set(paths) == set(range(5))
    first = laws[0]
    rare = first[..., np.array(paths) == 3].sum(-1).mean()
    assert 0 < rare < .01
    # Choose a test threshold above first-shot divergence and below some
    # second-shot cumulative divergences. It is fixed across outcomes.
    kappa = float(local[0].max())*1.01
    raw, stopped, crossed, zero = [np.zeros((2, m, m)) for _ in range(4)]
    leaves = 0
    for i, j in enumerate(paths):
        p = first[..., i]
        joint = p[..., None]*laws[j] if j else p[..., None]
        leaves += joint.shape[-1]
        k = local[0]+(local[j] if j else 0.)
        flag = k > kappa
        # In each directed comparison stop on the true endpoint's rule
        # under BOTH laws, which matters for asymmetric KL.
        tv = abs(joint-joint[::-1]).sum(-1)/2
        raw += tv
        stopped += np.where(flag, abs(p-p[::-1])/2, tv)
        crossed += flag*p
        zero += p
        proxy = proxies[0]+(proxies[j] if j else 0.)
        cost = (prices[0]+(prices[j] if j else 0.))/kappa
        assert (k <= proxy[None, :, None]+1e-15).all()
        assert not np.any(flag & (proxy[None, :, None] <= kappa))
        evidence = joint.sum((1, 2), keepdims=True)
        post = joint/evidence
        marg = post.sum(2)
        info = (marg*np.log(m*marg)).sum(1)
        hit = (post*flag[..., None]).sum((1, 2))
        larger = (marg*(proxy[None, :, None] > kappa)).sum(1)
        assert (hit <= larger+1e-14).all()
        paid = (marg*proxy[None, :, None]).sum(1)/kappa
        assert (larger <= paid+1e-13).all()
        assert (paid <= cost*(np.log(3)+info)+1e-13).all()
        assert (hit <= cost/.3+.3*(np.log(3)+info)+1e-13).all()
    assert np.max(abs(zero-1)) < 1e-13 and 0 < crossed.mean() < 1
    assert (stopped <= np.sqrt(kappa/2)+1e-14).all()
    assert (raw <= stopped+crossed+1e-14).all()
    print("layouts per direction", m*m, "leaves", leaves, "rare", float(rare),
          "directed threshold", kappa, "crossing", float(crossed.mean()),
          "mean TV", float(raw.mean()), "stopped", float(stopped.mean()))


def detection(x):
    return -mp.expm1(-x)


def clipping():
    # Direct loss above a nonintegral threshold, including probabilities
    # for two or more hits. Bound the omitted upper tail by the ratio test.
    cases = 0
    worst = R(0)
    for mu in map(R, ("1e-24", ".01", ".5", "1", "4", "8", "40", "128")):
        w = mp.exp(-mu)
        terms = [w]
        while len(terms) < 8*mu+100 or w > R("1e-95"):
            w *= mu/len(terms)
            terms.append(w)
        close(sum(terms), 1)
        close(sum(terms[1:]), detection(mu))
        for r in map(R, (".5", ".99", "1", "3.41")):
            for c in (1, 3, 11):
                cap = c*(1+r*mu)
                loss = sum(prob*max(0, k-cap) for k, prob in enumerate(terms))/mu
                assert 0 <= loss <= (1+mu)/cap <= R(2)/c
                # Quotient for our nonzero indicator analysis.
                ratio = detection(mu)/detection(mu*r)
                assert min(1, 1/r)-R("1e-80") <= ratio <= max(1, 1/r)+R("1e-80")
                assert 1/detection(mu) <= 1+1/mu
                worst = max(loss, worst)
                cases += 1
    print("multiplicity and inclusion tests", cases, "max fractional loss", float(worst))


@lru_cache(None)
def row(g, h):
    # Differentiate the zero-mass forced equation at fixed gamma g
    # using the convolution integrals of F, F_gamma, F_z. No numerical
    # differencing at nearly equal nonzero masses is used.
    def entry(t):
        i = [mp.gammainc(j+1, 0, g*t)/g**(j+1) for j in range(4)]
        return (t*i[0]-i[1], i[2]-t*i[1], -(t*t*i[1]-2*t*i[2]+i[3])/2)

    f, a, b = entry(1)
    base, dg, dx = [], [], []
    for t, factor in ((2, 1), (h, h)):
        u, v, w = entry(t)
        base.append(u/(factor*f))
        dg.append((v*f-u*a)/(factor*f**2))
        dx.append(4*(w*f-u*b)/(factor*f**2*h))
    det = dg[0]*dx[1]-dg[1]*dx[0]
    ell = (-dg[1]/det, dg[0]/det)
    close(sum(x*y for x, y in zip(ell, dg, strict=True)), 0)
    close(sum(x*y for x, y in zip(ell, dx, strict=True)), 1)
    first = -sum(x*y for x, y in zip(ell, base, strict=True))
    return first, 2*ell[0], ell[1]


def price(n, d, T, M, short):
    # Round the actual mask repetitions, paying both signs even at a
    # one-sign coefficient. Suppress fixed accuracy multipliers.
    if short:
        times = (1, 2, T)
    else:
        u = T//3
        times = (u, 2*u, 3*u)
    J = R(d)*n*n/(T*T)*(1+R(n)/M)
    masks = 2*d*sum(t*int(mp.ceil(J/t)) for t in times)
    attached = 3*((n*n+T-1)//T if short else n)+3*T
    spent = n*M+min(n, M)*attached+masks
    scale = R(d)*n**3/T**2
    target = scale*(R(d)/n+(mp.sqrt(R(T)/n) if short else R(T)/n))
    assert spent < 60*target


def calibration():
    a, rho = R(".001"), R(".002")
    num = short = long = singles = over = 0
    maxshort = maxlong = losttwo = R(0)
    for n in (2**48, 2**60):
        cut = int(mp.ceil(24*mp.log(n)))
        root = isqrt(n)
        # Simultaneously attain the cap and very small positive intensities.
        classes = [(root//2, R(1)/root), (n//4, R(1)/n),
                   (n//4, R(1)/n**2), (n//4, (1-R(1)/n)/n),
                   (n//4-root//2, R(0))]
        assert sum(k for k, _ in classes) == n
        close(sum(k*p for k, p in classes), 1)
        for d, T in product((10, 10*(n//40960)), (3, 4, cut-1, cut, cut+1, n//2, n)):
            is_short = T < cut
            M = int(mp.ceil(d*(mp.sqrt(R(n)/T) if is_short else R(n)/T)))
            price(n, d, T, M, is_short)
            over += M > n
            for g, eta in product(map(R, ("1", "1.5", "2")), map(R, (".5", ".75"))):
                massvar = R(0)
                for k, p in classes:
                    q = response(p, 1, g, eta)
                    if not p:
                        assert q == 0 and detection(M*q) == 0
                        continue
                    assert q > p/8
                    s = detection(M*q)
                    massvar += k*p**2*(1-s)/s
                    if is_short:
                        times = (1, 2, T)
                        obs = [response(p, t, g, eta)/t for t in times]
                        weights = row(g, T)
                        exact = sum(w*u for w, u in zip(weights, obs, strict=True))/(T*q)
                        wrong = exact-weights[1]*obs[1]/(2*T*q)
                        if p == 1/R(n):
                            # Omitting the normalization correction must fail.
                            losttwo = max(losttwo, abs(wrong/p-1))
                            assert abs(wrong/p-1) > 100
                    for y in (a/n, max(q/2, a/n), max(q, a/n), 2/R(root)):
                        v = q/y
                        ratio = s/detection(M*y)
                        assert ratio <= max(1, v)+R("1e-70")
                        num += 1
                        if is_short:
                            m = exact*v
                            assert abs(ratio*m/p) <= 100*n*(1+n*q/a)/(a*T)
                            if q == y:
                                maxshort = max(maxshort, abs(m/p-1))
                            short += 1
                        else:
                            u = min(T//3, int(rho/y))
                            assert u >= 6*mp.log(n)
                            if u < T//3:
                                assert y*u >= rho/2
                                singles += 1
                            norm = [response(p, t, g, eta)/t for t in (u, 2*u, 3*u)]
                            kernel = 2*(1/g+mp.expm1(-g)/g**2)
                            m = sum(w*val for w, val in zip((-1, 4, -3), norm, strict=True))
                            m *= g*g*kernel/(8*y*u)
                            assert abs(ratio*m/p) <= 100*(1+v*v)
                            if q == y:
                                maxlong = max(maxlong, abs(m/p-1))
                            long += 1
                assert M*massvar <= 8
    assert maxshort < R(".001") and maxlong < R(".1")
    assert over and singles and num == long+short
    print("accepted denominators", short, long, "individual", singles,
          "schedules with M>n", over)
    print("largest relative error at exact pilot and true damping",
          float(maxshort), float(maxlong), "without factor two", float(losttwo))


def signed_masks():
    # Integrate over all sign choices in two independent masks.
    # Poisson variance for each fixed choice equals its intensity.
    W = R("7.25")
    cases = 0
    sites = [(R(0), 1, ".75"), (R("1e-20"), "1.99", ".55"),
             (R(1)/40979, 2, ".5"), (R(".004"), 1, ".75"), (R(".002"), "1.4", ".6")]
    for t in (1, 2, 3, 7, 40979):
        qs = [response(p, t, g, e) for p, g, e in sites]
        for w in ((0, 1, 0, W, -W), (-W, -2, 3, R("-.2"), 1), (W, 1, 4, 3, 2)):
            law = mean = square = R(0)
            for take in product((0, 1), repeat=len(sites)):
                prob, drift, var = R(1), R(0), R(0)
                for bit, x, q in zip(take, w, qs, strict=True):
                    z = abs(x)/W
                    prob *= z if bit else 1-z
                    if bit:
                        drift += mp.sign(x)*q*W/t
                        var += q*(W/t)**2
                law += prob
                mean += prob*drift
                square += prob*(var+drift**2)
            close(law, 1)
            close(mean, sum(x*q/t for x, q in zip(w, qs, strict=True)))
            bound = W*sum(abs(x)*q*(1+q) for x, q in zip(w, qs, strict=True))/t**2
            assert square-mean**2 <= bound+R("1e-70")
            cases += 1
    print("signed masks", cases, "selection patterns per mask", 2**len(sites))


def pilots():
    # Complete Poisson probabilities by recurrence. Compare a single pilot
    # and the median of five for the same underlying intensity and budget.
    runs = 0
    for mu in map(R, ("1e-15", ".0001", ".2", "1", "9", "50", "125")):
        mass = mp.exp(-mu)
        cdf = prev = R(0)
        raw = [R(0)]*4
        med = [R(0)]*4
        for k in range(1000):
            cdf += mass
            new = 10*cdf**3-15*cdf**4+6*cdf**5
            for vec, w in ((raw, mass), (med, max(R(0), new-prev))):
                vec[0] += w
                vec[1] += w*(k-mu)**2
                vec[2] += w*(k-mu)**4
                if k >= 1:
                    vec[3] += w*(mu/k)**2
            prev = new
            mass *= mu/(k+1)
            if k > 8*mu+40 and mass < R("1e-92"):
                break
        close(raw[0], 1)
        close(med[0], 1)
        close(raw[1], mu)
        close(raw[2], mu+3*mu**2)
        assert med[2] <= 10*mu**2 and med[1] <= 3*mu
        assert max(med[-1], raw[-1]) < 6
        runs += 1
    print("single and median pilot laws", runs)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    swaps()
    adaptive()
    clipping()
    signed_masks()
    pilots()
    calibration()
