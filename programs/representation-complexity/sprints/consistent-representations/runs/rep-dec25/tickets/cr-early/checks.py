"""Finite checks for cr-early. Requires mpmath 1.3.0. No random seeds."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isclose, log, sqrt

from mpmath import mp

mp.dps = 60


def convolution(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def law(probs):
    p = [1]
    for a in probs:
        p = convolution(p, [1 - a, a])
    return p


def norm(v, p):
    return sum(x*x/y for x, y in zip(v, p, strict=True))


def deletion():
    # Synthetic response eta * (x - x^2/2) with x proportional to mass.
    count = 0
    for u in (F(1, 1000), F(1, 10), F(1)):
        def response(m, eta):
            x = m*u/16
            return eta * (x - x*x/2)

        a, b = response(12, F(1, 2)), response(10, F(3, 4))
        c, d = response(10, F(3, 5)), response(12, F(5, 8))
        assert 5*(a-c) == -4*(b-d)
        assert law([a]*5+[b]*4) != law([c]*5+[d]*4)
        for i, j in product(range(6), range(5)):
            if i+j < 2:
                continue
            for t in (F(0), F(1, 2), F(1)):
                p = [(1-t)*a+t*c]*i + [(1-t)*b+t*d]*j
                for h, l in combinations(range(len(p)), 2):
                    others = [x for k, x in enumerate(p) if k not in (h, l)]
                    cut = len(others)//2
                    left, right = others[:cut], others[cut:]
                    one = convolution(law(left), [-1, 1])
                    two = convolution(law(right), [-1, 1])
                    both = convolution(one, two)
                    assert both == convolution(law(others), [1, -2, 1])
                    v = convolution(law(others + [p[l]]), [-1, 1])
                    w = convolution(law(others + [p[h]]), [-1, 1])
                    assert all(x-y == (p[l]-p[h])*z for x, y, z in zip(v, w, both))
                    assert norm(both, law(p)) <= (
                        norm(one, law(left + [p[h]])) * norm(two, law(right + [p[l]])))
                    count += 1
    return count


def masks():
    # Explicitly observe only the selected count, integrating out fresh bits.
    q = [F(1, 5), F(1, 3), F(1, 8), F(1, 11)]
    weights = [F(0), F(1, 7), F(2, 3), F(1)]
    hist = [0]*5
    for mask in product((0, 1), repeat=4):
        prob = 1
        for s, w in zip(mask, weights):
            prob *= w if s else 1-w
        for k, v in enumerate(law([x for s, x in zip(mask, q) if s])):
            hist[k] += prob*v
    assert hist == law([w*x for w, x in zip(weights, q)])
    mean = sum(k*x for k, x in enumerate(hist))
    assert mean == sum(w*x for w, x in zip(weights, q))
    assert sum((k-mean)**2*x for k, x in enumerate(hist)) <= mean


def qt(p, g, eta, t):
    z = 4*mp.asin(mp.sqrt(p))**2
    r = 2*z/(g+mp.sqrt(g*g-4*z))
    fast = g-r
    return eta/2*(1 - (fast*mp.exp(-r*t)-r*mp.exp(-fast*t))/(fast-r))


def c(t, g):
    return 2*(t/g + mp.expm1(-g*t)/g**2)


def coeff(t, g):
    # Quadratic coefficient by convolution.
    k2 = t*t/(2*g**2)-2*t/g**3+3/g**4-(t/g**3+3/g**4)*mp.exp(-g*t)
    return c(t, g)/3-8*k2


def short(h, p, g, e, y, gh):
    def base(t, v):
        return c(t, v)/c(1, v)

    def dx(t):
        return (coeff(t, gh)-base(t, gh)*coeff(1, gh))/(h*c(1, gh))

    a, b = [mp.diff(lambda v: base(t, v), gh) for t in (2, h)]
    # Common h factor in second coordinate cancels from the quotient.
    det = a*dx(h)-b*dx(2)
    assert abs(det/h) > mp.mpf('0.001')
    v, w = [qt(p, g, e, t)-qt(p, g, e, 1)*base(t, gh) for t in (2, h)]
    return (a*w-b*v)/(det*h*y)


def physical():
    ns = nl = individual = 0
    worst_short = worst_long = mp.mpf(0)
    for n, g, e in product((10**12, 10**16), map(mp.mpf, ('1', '1.5', '2')),
                           map(mp.mpf, ('0.5', '0.625', '0.75'))):
        for p in (mp.mpf('0.01')/n, 1/mp.mpf(n), 1/mp.sqrt(n)):
            q = qt(p, g, e, 1)
            for h in (3, 48, 128, 512):
                for sign in (-1, 0, 1):
                    delta = sign * mp.sqrt(h*p)/100
                    gh = min(2, max(1, g+delta))
                    err = abs(short(h, p, g, e, q*(1+delta), gh)/p - 1)
                    worst_short = max(err, worst_short)
                    assert err < mp.mpf('0.005')
                    ns += 1
            for T in (int(mp.ceil(24*mp.log(n))), int(mp.sqrt(n)), n):
                for s in (-1, 0, 1):
                    y = q*(1+mp.mpf('0.0001')*s)
                    gh = min(2, max(1, g+mp.mpf('0.0001')*s))
                    L = min(T//3, int(mp.mpf('0.0001')/y))
                    individual += L < T//3
                    diff = sum(b*qt(p, g, e, a*L) for a, b in ((1, -1), (2, 2), (3, -1)))
                    for d in (10, 1000, (n//40960)*10):
                        M = (d*n+T-1)//T
                        ratio = (1-(1-q)**M)/(1-(1-y)**M)
                        val = ratio*gh**2*c(1, gh)*diff/(8*y*L**2)
                        err = abs(val/p-1)
                        worst_long = max(err, worst_long)
                        assert err < mp.mpf('0.006')
                        nl += 1
    return ns, float(worst_short), nl, float(worst_long), individual


def adaptive():
    # A legal fixed input family. One block per cell plus uniform fillers.
    # Five independent copies, one for each cell pair. Ignore complement counts.
    n, d, a = 40960, 10, mp.mpf('0.2')
    eps = a/4096
    g = d//2
    assert 12*a/(99*d) < 1/mp.sqrt(n) and (1-a)/(n-9*d) < 1/mp.sqrt(n)
    gap = 2*a/(99*d)
    assert gap > 2*eps
    choices = list(combinations(range(9), 5))
    N = len(choices)
    tables = []
    for params in (((12, '0.5'), (10, '0.75')), ((10, '0.6'), (12, '0.625'))):
        prob = {t: [float(qt(m*a/(99*d), mp.mpf('1.5'), mp.mpf(e), t))
                    for m, e in params] for t in (320, 640, 1200)}
        table = []
        for five in choices:
            def pool(indices, t):
                return law([prob[t][int(i not in five)] for i in indices])

            first = pool(range(4), 320)
            row = {(0,): first[0]}
            for k in range(1, 5):
                alt = pool(range(4), 640) if k == 1 else pool(range(4, 7), 1200)
                for l, w in enumerate(alt):
                    row[(k, l)] = first[k]*w
            assert isclose(sum(row.values()), 1)
            table.append(row)
        tables.append(table)
    leaves = list(tables[0][0])

    # Compare the Hellinger expansion on histories including the hidden assignment.
    dist = lambda xs, ys: sum((sqrt(x)-sqrt(y))**2 for x, y in zip(xs, ys))
    for x, y in zip(*tables):
        total = dist(x.values(), y.values())
        increments = 0
        for k in range(5):
            subset = [h for h in leaves if h[0] == k]
            px, py = [sum(w[h] for h in subset) for w in (x, y)]
            increments += (sqrt(px)-sqrt(py))**2
            increments += sqrt(px*py)*dist([x[h]/px for h in subset], [y[h]/py for h in subset])
        assert abs(total-increments) < 1e-13

    # Information and predictable charges at each fixed endpoint.
    for table in tables:
        def info(likelihood):
            marginal = sum(likelihood)/N
            return sum(p*log(p/marginal) for p in likelihood)/N

        final = sum(info([r[h] for r in table]) for h in leaves)
        lhs = 0
        for k in range(1, 5):
            pref = [sum(r[h] for h in leaves if h[0] == k) for r in table]
            lhs += (640 if k == 1 else 1200)*info(pref)
        assert 0 < lhs <= 1200*final

    # Posterior probability of disagreement and Bayes failure for all five pairs.
    risk = clash = 0
    for h in leaves:
        x, y = [sum(r[h] for r in tab)/N for tab in tables]
        risk += min(x, y)/2
        clash += x*y/(x+y)
    failure = 1-(1-risk)**g
    disagreement = 1-(1-clash)**g
    assert disagreement/2 <= failure <= disagreement < 1-2**(-g)
    return N, len(leaves), failure, disagreement, 1-2**(-g), float(g*gap**2*clash)


def joint_control(direct):
    # A fixed policy, one shot on four positions of the first cell of each pair.
    # The other pairs have an invariant complete multiset in the complement.
    n, d, a = 40960, 10, mp.mpf('0.2')
    gap = float(2*a/(99*d))
    assert gap > 2*a/4096 and (1-a)/200 < 1/mp.sqrt(n)

    def bit(p, e):
        return float(p if direct else qt(p, mp.mpf('1.5'), mp.mpf(e), 320))

    blocks = [[bit(m*a/(99*d), e) for m, e in species]
              for species in (((12, '0.5'), (10, '0.75')), ((10, '0.6'), (12, '0.625')))]
    full = [[x]*5+[y]*4 for x, y in blocks]
    outside = (full[0]+full[1])*4+[bit((1-a)/200, '0.5')]*200
    rows = []
    for j, (x, y) in enumerate(blocks):
        row = {}
        fixed = law(outside+full[1-j])
        for h in range(5):
            ph = comb(5, h)*comb(4, 4-h)/comb(9, 4)
            first = law([x]*h+[y]*(4-h))
            rest = convolution(fixed, law([x]*(5-h)+[y]*h))
            for u, v in product(range(len(first)), range(len(rest))):
                row[u, v] = row.get((u, v), 0) + ph*first[u]*rest[v]
        assert isclose(sum(row.values()), 1)
        rows.append(row)

    def diagnostics(pair):
        # The two answer lists for a different bit differ by more than 2 eps.
        # Five copies have independent posterior bits, so Bayes success is a product.
        risk = clash = 0.
        for k in pair[0]:
            x, y = [r[k] for r in pair]
            if x+y:
                risk += min(x, y)/2
                clash += x*(y/(x+y))
        failure = 1-(1-risk)**5
        disagreement = 1-(1-clash)**5
        assert disagreement/2 <= failure <= disagreement
        return failure, disagreement, 5*gap**2*clash

    # Keep just the five indicators of a positive first count.
    encoded = [{j: sum(v for (u, _), v in row.items() if (u>0) == j)
                for j in (False, True)} for row in rows]
    loss = 0.
    for k in rows[0]:
        x, y = [r[k] for r in rows]
        if x+y:
            a0, a1 = [r[k[0]>0] for r in encoded]
            loss += (x+y)*(x/(x+y)-a0/(a0+a1))**2 * gap**2
    before, after = diagnostics(rows), diagnostics(encoded)
    assert abs(before[2]+5*loss-after[2]) < 1e-19
    assert before[0] <= after[0] + 1e-13 and after[0] <= 1-2**(-5)
    return before, after, 5*loss


if __name__ == '__main__':
    print('exact deletion comparisons', deletion())
    masks()
    print('mask mixture OK')
    print('short/count, error, long/count, error, individual branches', physical())
    print('assignments, leaves, failure, D, constant failure, squared risk', adaptive())
    for direct in (False, True):
        print('joint control, direct =', direct, joint_control(direct))
