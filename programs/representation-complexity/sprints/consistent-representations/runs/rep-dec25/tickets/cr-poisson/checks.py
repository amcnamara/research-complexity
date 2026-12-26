"""Finite tests of Poisson transfer, posterior selection, schedules and the controls."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt

import mpmath as mp
import numpy as np

mp.mp.dps = 80
R = mp.mpf


def response(p, t, g, eta):
    g = R(g)
    z = 4*mp.asin(mp.sqrt(p))**2
    fast = (g + mp.sqrt(g*g - 4*z))/2
    slow = z/fast
    return eta*(-mp.expm1(-slow*t)-slow/(fast-slow) *
                (mp.exp(-slow*t)-mp.exp(-fast*t)))/2


def kl(a, b):
    return a*mp.log(a/b)-a+b if a else b


def close(a, b, tol='1e-62'):
    assert abs(a-b) <= R(tol)*max(1, abs(a), abs(b)), (a, b)


def block(n, d, t):
    b = n//(7*d)
    a = 2/(R(119)*d*b)
    data = [[(9, R(1)/2), (8, R(3)/4)], [(8, R(9)/16), (9, R(2)/3)]]
    means = [[response(m*a, t, '1.5', eta) for m, eta in row] for row in data]
    total = 4*means[0][0]+3*means[0][1]
    close(total, 4*means[1][0]+3*means[1][1])
    return means, total, a


def physical():
    count = 0
    maxima = [R(0)]*3
    for n, d in ((40960, 10), (41137, 10), (131072, 30), (2**26, 10240)):
        for t in (1, 2, 3, 37, n//8, n):
            means, total, a = block(n, d, t)
            v = R(t)/n
            assert n//d >= 4096 and 9*a <= 1/mp.sqrt(n)
            slope = (means[0][0]-means[1][0])/3
            # Same whole-block Poisson law, distinct Bernoulli variances.
            var = [4*x*(1-x)+3*y*(1-y) for x, y in means]
            assert var[0] != var[1]
            # Compound countertest at the same oscillator means.
            alpha = R(1)/16
            odd = []
            for m in (60*a, 59*a):
                mu1 = alpha*m
                mu2 = (total-mu1)/2
                close(total, mu1+2*mu2)
                assert total <= mu1+4*mu2 <= 2*total
                odd.append(-mp.expm1(-2*mu1)/2)
            assert odd[0] > odd[1]
            for a1, b1, a2, b2 in product(range(5), range(4), range(5), range(4)):
                k = a1+b1+a2+b2
                if not k:
                    continue
                V = 3*(a1-a2)-4*(b1-b2)
                m0, m1 = (a1*means[j][0]+b1*means[j][1] +
                          a2*means[1-j][0]+b2*means[1-j][1] for j in range(2))
                close(m0-m1, slope*V)
                if V == 0:
                    close(m0, m1)
                for u, z in ((m0, m1), (m1, m0)):
                    cost = kl(u, z)
                    h2 = -2*mp.expm1(-(mp.sqrt(u)-mp.sqrt(z))**2/2)
                    assert h2 <= cost + R('1e-65')
                    assert cost <= (u-z)**2/z+R('1e-65')
                    if V:
                        maxima[0] = max(maxima[0], cost*k/(v**3*V*V))
                    maxima[1] = max(maxima[1], cost*k/v**3)
                # One selected position exchanged with one unselected position.
                if a1 and b1 < 3:
                    replaced = m0-means[0][0]+means[0][1]
                    maxima[2] = max(maxima[2], kl(m0, replaced)*k/v)
                count += 1
    print("pool compositions", count, "scaled KL maxima", [float(x) for x in maxima])


def bins(mean, cuts):
    # Include the entire infinite last interval using the regularized gamma function.
    cdf = [mp.gammainc(i, mean, mp.inf, regularized=True) for i in cuts]
    ans = np.array([float(b-a) for a, b in zip([0]+cdf, cdf+[1])])
    assert ans.min() > 0 and abs(ans.sum()-1) < 2e-15
    return ans


def adaptive():
    # Use the assigned lower-bound range, all positions and both pool counts.
    # Only the selected four-subset of one block needs enumeration. Other
    # blocks are whole in the complement and have deterministic equal means.
    n, d = 40960, 10
    layouts = list(combinations(range(7), 4))
    masks = [(0, 1, 2), (0, 3, 5), (2, 4, 6), (0,), (3, 4, 5, 6)]
    times = [n//2, n, n//3, n//4, n]

    def law(mask, t):
        means, whole, _ = block(n, d, t)
        total = (n//(7*d))*d*whole
        center = int(total)
        cache = {}
        out = []
        for a, b in means:
            stack = []
            for layout in layouts:
                j = len(set(mask).intersection(layout))
                first = j*a+(len(mask)-j)*b
                key = (a, j)
                if key not in cache:
                    second = total-first
                    x = bins(first, [1, 2, 3, 4, 5, 6, 7])
                    y = bins(second, [center, center+int(4*mp.sqrt(total))])
                    cache[key] = np.outer(x, y).ravel()
                stack.append(cache[key])
            out.append(stack)
        return np.array(out)

    def score(mask):
        return np.array([(7*len(set(mask).intersection(S))-4*len(mask))**2/len(mask)
                         for S in layouts])

    laws = [law(mask, t) for mask, t in zip(masks, times)]
    first = laws[0]
    joint = []
    conditional = []
    excess = []
    charges = []
    decisions = []
    for i in range(first.shape[-1]):
        # Stop on a particular joint outcome. The first or complementary
        # upper tail triggers a long measurement that crosses the quota.
        small, large = divmod(i, 3)
        choice = (0 if small == 0 and large == 0 else 4 if small >= 7 or large == 2
                  else 3 if small <= 1 else 2)
        decisions.append(choice)
        law2 = laws[choice] if choice else np.ones((2, len(layouts), 1))
        joint.append(first[..., i, None]*law2)
        conditional.append(np.square(np.sqrt(law2[0])-np.sqrt(law2[1])).sum(-1))
        excess.append(choice == 4)
        charges.append(times[choice]/n*score(masks[choice]) if choice in (2, 3)
                       else np.zeros(len(layouts)))
    joint = np.concatenate(joint, axis=-1)
    assert np.allclose(joint.sum(-1), 1)
    h2 = np.square(np.sqrt(joint[0])-np.sqrt(joint[1])).sum(-1)
    prefix = np.square(np.sqrt(first[0])-np.sqrt(first[1])).sum(-1)
    local = np.array(conditional).T
    exact = prefix+(np.sqrt(first[0]*first[1])*local).sum(-1)
    assert np.max(abs(exact-h2)) < 1e-14
    at = np.array(excess)
    bound = (prefix + (first[:,:,at].sum((0, 2))) +
             (first.mean(0)[:,~at]*local[:,~at]).sum(-1))
    assert (h2 <= bound+1e-14).all()
    rare = first[:,:,at].sum(-1).mean()
    assert 0 < rare < .01 and {0, 2, 3, 4} == set(decisions)
    cost = [times[0]+(times[i] if i else 0) for i in decisions]
    assert np.max(first @ cost) < 2*n
    # Entropy tilt at each full transcript, exact countable tails already binned.
    charged = np.concatenate([np.tile(w[:,None], (1, item.shape[-1]))
                              for w, item in zip(charges, joint_parts(first, laws, decisions))], axis=-1)
    for conditional_law in joint:
        posterior = conditional_law/conditional_law.sum(0, keepdims=True)
        div = (posterior*np.log(posterior*len(layouts))).sum(0)
        tilt = np.log(np.exp(charged/20).mean(0))
        assert ((charged*posterior).sum(0)/20 <= div+tilt+1e-13).all()
    print("adaptive layouts per sign", len(layouts), "leaves", joint.shape[-1],
          "rare", rare, "squared Hellinger", h2.mean(), "bound", bound.mean())


def joint_parts(first, laws, decisions):
    for i, choice in enumerate(decisions):
        yield first[..., i, None] if not choice else first[..., i, None]*laws[choice]


def schedules():
    # Upper integer schedules at unit cost multipliers. H, L and B0 refer
    # to the functions of n,d,T in the proof, without tolerance constants.
    count = changes = 0
    for n in (40960, 41137, 2**18, 2**24, 2**36, 2**80):
        cut = int(mp.ceil(24*mp.log(n)))
        for d, T in product({10, 10*isqrt(n//40960), 10*(n//40960)},
                            {3, 4, cut-1, cut, isqrt(n), n//2, n}):
            H, L = F(d*n*n, T), F(d*d*n*n, T*T)
            B = F(d*n**3, T*T)
            if T >= cut:
                for M in (ceil(H/n), ceil(B/n)):
                    X = n*M
                    Y = d*T*ceil(F(d*n*n, T**3)*(1+F(n, M)))
                    assert Y <= 4*(L+H*H/X)
                    assert X <= 2*B
                    if M == ceil(H/n):
                        assert X+Y <= 10*(L+H)
                    changes += 1
            else:
                M = isqrt((d*d*n)//T)
                M += int(M*M*T < d*d*n)
                X = M*ceil(F(n*n, T))
                Y = d*sum(t*ceil(L*(1+F(n, M))/(d*t)) for t in (1, 2, T))
                assert X+Y <= 12*(L+B*F(T*M, d*n))
            count += 1
    print("duration schedules", count, "long allocations", changes)


def ceil(x):
    return -(-x.numerator//x.denominator)


def control():
    count = 0
    for k, alpha, theta in product((1, 2, 4, 16, 64, 256),
                                    map(R, ('.05', '.5', '.9')), map(R, ('1e-8', '.01', '.5', '1'))):
        r = 1-alpha+alpha*mp.exp(-theta)
        z = r**k
        score = [R(0)]*2
        row_info = [R(0)]*2
        for s in range(k):
            prob = comb(k-1, s)*alpha**s*(1-alpha)**(k-1-s)
            u, v = theta*s, theta*(s+1)
            e, f = mp.exp(-u), mp.exp(-v)
            score[0] += prob*alpha*(1-alpha)*(v-u)
            score[1] += prob*alpha*(1-alpha)*(f-e)
            row_info[0] += prob*kl(u, v)
            row_info[1] += prob*(e-f)**2/(f*(1-f))
        close(score[0], theta*alpha*(1-alpha))
        close(score[1]/z, -alpha*(1-alpha)*(-mp.expm1(-theta))/r)
        assert row_info[0] <= theta/(k*alpha)
        assert row_info[1] <= 100*theta**2*z/(alpha*(1-z))
        count += 1
    for theta, s in product(map(R, ('.01', '.7', '1', '3')), (0, 1, 2, 7, 23)):
        # Direct sum through h=600. The full identity is also checked in Lean.
        mu = theta*(s+1)
        term = mp.exp(-mu)
        first = second = 0
        for h in range(601):
            ratio = mp.exp(theta)*(R(s)/(s+1))**h
            first += term*ratio
            second += term*ratio**2
            term *= mu/(h+1)
        close(first, 1)
        close(second, mp.exp(theta/(s+1)))
    print("binary designs", count, "restoration sums", 20)


def pilots():
    # Analytic first moments under nonintegral winsorization of a Poisson screen.
    clipped = long = short = individual = empty = 0
    worst_loss = long_error = short_error = R(0)
    cap = R(4)
    for mu in map(R, ('1e-18', '1e-8', '.1', '1', '3', '17', '125', '600')):
        for factor in map(R, ('.5', '.75', '1', '1.33', '2')):
            limit = cap*(1+factor*mu)
            j = int(limit)
            cdf = mp.gammainc(j, mu, mp.inf, regularized=True)
            tail = mp.gammainc(j+1, 0, mu, regularized=True)
            ratio = cdf+limit*tail/mu
            bound = (1+mu)/limit
            assert -R('1e-70') <= 1-ratio <= bound <= 2/cap
            worst_loss = max(worst_loss, 1-ratio)
            clipped += 1

    def kernel(g, t):
        return 2*(t/g+mp.expm1(-g*t)/g**2)

    def ratios(g, t, p):
        if p == 0:
            return mp.matrix([kernel(g, 2), kernel(g, t)/t])/kernel(g, 1)
        q = response(p, 1, g, 1)
        return mp.matrix([response(p, 2, g, 1), response(p, t, g, 1)/t])/q

    # Exercise both conditional targets and ceilings with exact means and
    # systematically perturbed denominator pilots, independent of tail sizes.
    # With the illustrative rho and ceiling y=2/sqrt(n), the claimed
    # asymptotic minimum duration need not hold for every finite size.
    small_n = 2**32
    assert int(R('.001')*mp.sqrt(small_n)/2) == 32 < 6*mp.log(small_n)
    for n, g, eta in product((2**40, 2**60), map(R, ('1', '1.5', '2')), map(R, ('.5', '.75'))):
        for p in (R(1)/n**2, R('.1')/n, R(1)/n, R(2)/n, R(1)/mp.sqrt(n)):
            q = response(p, 1, g, eta)
            for t in (3, 7, int(24*mp.log(n)), int(24*mp.log(n))+1, n//2, n):
                is_short = t < 24*mp.log(n)
                m = int(mp.ceil(10*(mp.sqrt(R(n)/t) if is_short else R(n)/t)))
                rho = R('.001')
                a = R('.001')
                if is_short:
                    base = ratios(g, t, 0)
                    dg = mp.matrix([mp.diff(lambda v: ratios(v, t, 0)[j], g) for j in (0, 1)])
                    # Positive finite step in x=tp. Avoid subtractive loss at p=0.
                    step = R('1e-32')
                    dx = (ratios(g, t, step/t)-base)/step
                    det = dg[0]*dx[1]-dg[1]*dx[0]
                    assert abs(det) > R('1e-8')
                    ell = mp.matrix([[-dg[1]/det, dg[0]/det]])
                    close((ell*dg)[0], 0)
                    close((ell*dx)[0], 1)
                    exact = ratios(g, t, p)
                for y in (R(0), a/n, q/2, q, 2*q, 2/mp.sqrt(n)):
                    if y < a/n:
                        empty += 1
                        continue
                    z = cap*(1+m*y)
                    if is_short:
                        factor = z/(m*y)/(t*y)
                        coef = [-(ell*base)[0], 2*ell[0, 0], ell[0, 1]]
                        assert max(map(abs, coef))*factor <= (max(map(abs, coef))*cap*n
                                                               *(1+R(n)/m)/(t*a*a))
                        target = z/(m*y)*q/(t*y)*(ell*(exact-base))[0]
                        linear = factor*sum(c*response(p, h, g, eta)/h
                                            for c, h in zip(coef, (1, 2, t)))
                        close(target, linear, '1e-45')
                        if y == q:
                            short_error = max(short_error, abs(target/(z*p/(m*q))-1))
                        short += 1
                    else:
                        l0 = t//3
                        l = min(l0, int(rho/y))
                        assert l >= 6*mp.log(n)
                        diff = (2*response(p, 2*l, g, eta)-response(p, l, g, eta)
                                -response(p, 3*l, g, eta))
                        w = z*g*g*kernel(g, 1)/(8*m*y*y*l*l)
                        if l == l0:
                            assert w <= 16*cap*n*(1+R(n)/m)/(a*a*t*t)
                        else:
                            assert y*l >= rho/2
                            individual += 1
                        if y == q:
                            long_error = max(long_error, abs(w*diff/(z*p/(m*q))-1))
                        long += 1
    assert short_error < R('.1') and long_error < R('.1') and individual
    print("clipped screens", clipped, "largest expected loss", float(worst_loss))
    print("short, long, individual, discarded", short, long, individual, empty)
    print("largest relative errors at exact denominator and damping",
          float(short_error), float(long_error))


if __name__ == "__main__":
    physical()
    adaptive()
    schedules()
    control()
    pilots()
