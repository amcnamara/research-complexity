"""Count-only masks. Standard library rational checks and complex frequency controls."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from cmath import exp, pi


def flip(d):
    return d[::-1]


def shell(n, k, devices):
    """Exact law by conditioning on the clean exceptional bits."""
    col = [Q(0)] * (n+1)
    m = len(devices)
    for x in product((0, 1), repeat=m):
        rest = k-sum(x)
        if not 0 <= rest <= n-m:
            continue
        v = [Q(comb(n-m, rest), comb(n, k))]
        for t, (a, b) in zip(x, devices):
            p = 1-b if t else a
            v = [(1-p)*h+p*j for h, j in zip(v+[0], [0]+v)]
        for j, mass in enumerate(v):
            col[rest+j] += mass
    assert sum(col) == 1
    return col


def undo(a, b, u, v):
    d = 1-a-b
    return ((1-b)*u-b*v)/d, ((1-a)*v-a*u)/d


def deconvolve(y, z, i, j):
    """Two full totals only. Never observe either output bit separately."""
    a, b = i
    h = a-b
    n = len(y)-1
    marginal = [sum(z[:k+1])-sum(y[:k+1]) for k in range(n)]
    marginal = [c/h for c in marginal]
    noisy_one = [sum(marginal[:k+1])-sum(y[:k+1]) for k in range(n)]
    clean = [undo(a, b, t-u, u) for t, u in zip(marginal, noisy_one)]
    v = [p for p, _ in clean]+[0]
    for k, (_, q) in enumerate(clean):
        v[k+1] += q
    result = [Q(0)]*(n+1)
    for k, (p, q) in enumerate(clean):
        e = (n-k)*v[k]-(n-1)*p
        f = (k+1)*v[k+1]-(n-1)*q
        s, t = undo(*j, e, f)
        result[k] += s
        result[k+1] += t
    return result


def checks():
    devices = [(Q(a, 8), Q(b, 8)) for a, b in
               [(0, 0), (0, 6), (5, 2), (1, 2), (2, 2), (2, 1), (7, 0)]]
    count = 0
    for i, j in product(devices, repeat=2):
        if i[0] == i[1]:
            continue
        for n in (2, 3, 7, 16, 32):
            for k in range(n+1):
                y = shell(n, k, [i, j])
                z = shell(n, k, [flip(i), j])
                assert deconvolve(y, z, i, j) == [int(l == k) for l in range(n+1)]
                count += 1
    print("two-mask inverse columns", count)


def obstruction(n, pair):
    q = Q(3, 4)
    d = (0, q)
    devices = [d, flip(d)] if pair else [d]
    a, b, t = [], [], []
    for k in range(n+1):
        col = shell(n, k, devices)
        if pair:
            assert col == shell(n, k, devices[::-1])
        a.append(col[k-1] if k else Q(0))
        b.append(col[k+1] if k < n else Q(0))
        t.append(col[k])
        assert a[k]+b[k]+t[k] == 1
    r = t[:]
    for k in range(1, n+1):
        r[k] -= b[k-1]*a[k]/r[k-1]
        assert 0 < r[k] <= t[k]
    u = [Q(0)]*(n+1)
    u[n] = 1/r[n]
    for k in reversed(range(n)):
        u[k] = -u[k+1]*a[k+1]/r[k]
        if 10*k >= 9*n:
            assert abs(u[k]) >= Q(3, 2)*abs(u[k+1])
    assert sum(u) == 1
    pos = [max(x, 0) for x in u]
    neg = [max(-x, 0) for x in u]
    assert sum(pos) >= Q(3, 2)**(n//10)/2

    def output(w):
        v = [t[k]*x for k, x in enumerate(w)]
        for k in range(n):
            v[k] += a[k+1]*w[k+1]
            v[k+1] += b[k]*w[k]
        return v

    x, y = output(pos), output(neg)
    assert [l-h for l, h in zip(x, y)] == [0]*n+[1]
    p, q = sum(pos), sum(neg)
    assert sum(abs(l/p-h/q) for l, h in zip(x, y))/2 <= 1/p
    return [x/p for x in pos], [x/q for x in neg]


def adverse():
    for n in (10, 11, 20, 40, 80, 160, 320):
        obstruction(n, True)
        x, y = obstruction(n, False)
        mixture = [[[(s+t)/2 for s, t in zip(a, b[::-1])]
                    for b in (x, y)] for a in (x, y)]
        for pair in (mixture, list(zip(*mixture))):
            for l, h in pair:
                assert sum(abs(u-v) for u, v in zip(l, h)) == 1
    print("14 exact inverse tails and 28 clean mixture distances")

def recover_coefficients(rows):
    """Solve m+1 complex interpolation equations by pivoting."""
    m = len(rows)
    for k in range(m):
        j = max(range(k, m), key=lambda r: abs(rows[r][k]))
        rows[k], rows[j] = rows[j], rows[k]
        diag = rows[k][k]
        rows[k] = [v/diag for v in rows[k]]
        for j in range(m):
            if j != k:
                r = rows[j][k]
                rows[j] = [a-r*b for a, b in zip(rows[j], rows[k])]
    return [row[-1] for row in rows]


def frequency():
    # Independently form all masked kernels by enumerating the shells.
    tests = 0
    for a in ([(4, 1), (2, 6)], [(7, 2), (2, 7), (3, 1)],
              [(5, 1), (3, 4), (6, 1), (1, 5)]):
        raw = [(Q(x, 12), Q(y, 12)) for x, y in a]
        ds = sorted([(min(d), max(d)) for d in raw],
                    key=lambda d: (d[1]-d[0])/(1-sum(d)), reverse=True)
        m = len(ds)
        n = m+1
        paths = {bits: [shell(n, k, [flip(d) if t else d for t, d in zip(bits, ds)])
                        for k in range(n+1)] for bits in product((0, 1), repeat=m)}
        for r in range(1, n+1):
            z = exp(2j*pi*r/(n+1))
            def characteristic(law):
                return sum(v*z**k for k, v in enumerate(law))

            def eq(x):
                spins = [(1+z)/(1-z)/float(1-a-b)+x for a, b in ds]
                biases = [float((b-a)/(1-a-b)) for a, b in ds]
                chain = [prod(s+(-t if i<k else t) for i, (s, t) in
                              enumerate(zip(spins, biases))) for k in range(m+1)]
                return [chain[0]]+[l-h for l, h in zip(chain, chain[1:])]+[prod(spins)]
            c = recover_coefficients([eq(2*k/m-1) for k in range(m+1)])
            assert abs(c[0]-1) < 1e-7
            assert max(abs(t)**2 for t in c[1:]) <= m+1e-7
            for k in range(n+1):
                signals = [characteristic(paths[(1,)*l+(0,)*(m-l)][k]) for l in range(m+1)]
                recon = signals[0]+sum(t*(u-v) for t, u, v in
                                       zip(c[1:], signals, signals[1:]))
                mean = sum(characteristic(laws[k]) for laws in paths.values())/len(paths)
                assert abs(recon-mean) < 1e-8
                tests += 1
    print("prefix versus all masks, complex frequencies", tests)


def orientation():
    tests = 0

    def linear(poly, a, b):
        return [a*t+b*u for t, u in zip(poly+[0], [0]+poly)]

    def mul(bits):
        v = [Q(1)]
        for a, b in bits:
            v = linear(v, a, b)
        return sum(map(abs, v))

    for root in (3, 4, 5):
        n = root**3
        d = Q(1, root)
        p = 1-d
        m = n.bit_length()-1
        block = (n-m)//m
        down = (d-p/2, p/2)
        up = (d/2, p-d/2)
        perfect = (d, p)
        peak = max(Q(comb(block, k))*p**k*d**(block-k) for k in range(block+1))
        assert mul([perfect]*block+[(-1, 1)]) == 2*peak
        for h in range(m+1):
            v = mul([perfect]*(n-m)+[down]*h+[up]*(m-h))
            assert v <= (d+p*peak)**h
            tests += 1
        masks = [0, 1, (1<<m)-1]
        for radius in range(m+1):
            hits = sum(min((mask ^ orientation).bit_count() for mask in masks) <= radius
                       for orientation in range(1<<m))
            assert hits <= len(masks)*sum(comb(m, j) for j in range(radius+1))
    print("exact signed-output bounds and orientation covers", tests)


if __name__ == "__main__":
    checks()
    adverse()
    frequency()
    orientation()
