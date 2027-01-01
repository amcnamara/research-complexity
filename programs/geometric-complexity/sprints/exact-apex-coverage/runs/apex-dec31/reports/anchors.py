"""Fixed exact checks for the anchor join and the simultaneous rank test."""
from fractions import Fraction as F
from itertools import combinations, product


def cube(k):
    return list(product(range(2), repeat=k))


def dist(x, y):
    return sum(a != b for a, b in zip(x, y))


def rows(x):
    return (1, *x, *(a*b for a, b in combinations(x, 2)))


def validate_quadratic(values):
    """All values equal the quadratic determined on weight at most two."""
    n = len(next(iter(values)))
    zero = (0,) * n
    v = values[zero]
    e = [tuple(int(i == j) for i in range(n)) for j in range(n)]
    a = [values[t]-v for t in e]
    b = [values[tuple(x+y for x, y in zip(e[i], e[j]))]-a[i]-a[j]-v
         for i, j in combinations(range(n), 2)]
    for x, val in values.items():
        assert sum(z*u for z, u in zip((v, *a, *b), rows(x))) == val


def join(r, d, extension):
    modes = cube(r+1)
    p, star = min((d(u), u) for u in modes if d(u) > 0)
    prem = extension(star[:-1])
    q, loss, base = {}, {}, {}
    corrections = [dict() for _ in range(4)]
    anchors = set()
    for u, z in product(modes, cube(2)):
        v = u[:-1]
        l = extension(v)
        y = u+z
        t = d(u)
        eps = F(dist(u, star), 2*(r+2))
        q[y] = t * (t-p+eps)
        assert q[y] >= 0 and (q[y] == 0) == (t == 0 or u == star)
        R = sum((a-b)**2 for a, b in zip(z, l))
        S = sum((a-b)**2 for a, b in zip(z, prem))
        loss[y] = R - F(t, p)*S
        if t == 0 and z == l:
            anchors.add(y)
        for j, val in enumerate(rows(z)):
            w = val - rows(l)[j] + F(t, p)*rows(prem)[j]
            corrections[j][y] = w
            if u == star:
                assert w == val
            if y in anchors:
                assert w == 0
    scale = (1+max(map(abs, loss.values()))) / min((v for v in q.values() if v), default=F(1))
    for y in q:
        base[y] = scale*q[y] + loss[y]
        assert base[y] >= 0 and (base[y] == 0) == (y in anchors or y[:-2] == star)
    assert len(anchors) >= r+1
    for table in [base, *corrections]:
        validate_quadratic(table)
    return len(base), 4*len(base)


def duplicate(r):
    k = max(2*r, r+3)
    anchors = {v+v+(0,)*(k-2*r) for v in cube(r)}
    count = 0
    for s in range(r+1):
        for fixed in combinations(range(k), s):
            modes = {tuple(a[i] for i in fixed) for a in anchors}
            for w in cube(s):
                if w in modes:
                    continue
                j = next(i for i in range(r) if i not in fixed and r+i not in fixed)
                a, b = [0]*k, [0]*k
                a[j], b[r+j] = 1, 1
                assert tuple(a) not in anchors and tuple(b) not in anchors
                assert tuple(x+y for x, y in zip(a, b)) in anchors
                assert w != (0,)*s
                count += 1
    return count


def restrictions():
    # Ambient coordinates are coefficients of the gap (constant, singles, pairs).
    centers = [(0, 0, 1, 1, -1, -1, 0), (0, 2, 0, 0, -1, -1, 0)]
    A = [(0, 0, 0), (1, 1, 1)]

    def gap(w, x):
        return sum(v*t for v, t in zip(w, rows(x)))

    def evaluate(w, test=None):
        # Record every comparison value in signed notation, including partial guards.
        record = []

        def mx(a, b):
            record.append(max(a, b))
            return record[-1]

        def low(a, b):
            return -mx(-a, -b)

        def clip(a, x):
            return low(a, mx(-a, x))

        price = list(w)
        small = [0]*4
        lam = sum(gap(w, x) for x in cube(3)) * F(1, 4)
        for i, c in enumerate(centers):
            L = [x-y*lam for x, y in zip(w, c)]
            E = lam
            for j, x in enumerate(L):
                d = 512 * (x + (4*j+4)*L[1])
                E = low(low(E, 2*lam+d), 2*lam-d)
            E = mx(0, E)
            D = mx(0, E - mx(0, lam)/2)
            # Singles and pairs are free on the flat. Reconstruct the
            # constant only AFTER clipping, including in the transition band.
            P = [0, *w[1:]]
            bump = 16*lam
            v = clip(128*D, bump)
            # Hamming distance from the chosen anchor.
            Q = [3*i, 1-2*i, 1-2*i, 1-2*i, 0, 0, 0]
            cost = [clip(128*D, x+bump)-v for x in P]
            cost[0] = -i*sum(cost[1:])
            assert gap(cost, A[i]) == 0
            for j in range(7):
                price[j] += 4096*D*Q[j] - cost[j]
            v = clip(128*E, bump)
            for j, z in enumerate(cube(2)):
                small[j] += clip(128*E, gap(w, (1-i,)+z)+bump)-v
        if test is not None:
            i, x = test
            assert [u for u in cube(3) if gap(w, u) <= 0] == [x] and gap(w, x) == 0
            # With a simple anchor contact the modified price keeps it.
            # On the free branch, the small readings agree in the active band.
            if x == A[i]:
                assert [u for u in cube(3) if gap(price, u) <= 0] == [x]
                assert gap(price, x) == 0
            else:
                assert small == [gap(w, (1-i,)+z) for z in cube(2)]
        for x in cube(3):
            mx(0, -gap(price, x))
        for u in small:
            mx(0, -u)
        return record

    count = 0
    for i, c in enumerate(centers):
        base = evaluate(c)
        # Lift one signed indicator of a payload word. On the opposite
        # branch subtract its value at the anchor, preserving the anchored flat.
        for j, z in enumerate(cube(2)):
            x, y = z
            a = (1-x)*(1-y)
            b = (2*x-1)*(1-y)
            d = (2*y-1)*(1-x)
            f = (2*x-1)*(2*y-1)
            off = int(z == (i, i))
            v = [a-(1-i)*off, (1-2*i)*off, b, d, 0, 0, f]
            assert gap(v, A[i]) == 0
            assert [gap(v, (1-i,)+t) for t in cube(2)] == [int(z == t) for t in cube(2)]
            for bits in (24, 60, 200):
                eps = F(1, 2**bits)
                lo, hi = [evaluate([a+s*eps*b for a, b in zip(c, v)]) for s in (-1, 1)]
                delta = [(x+y-2*z)/eps for x, y, z in zip(lo, hi, base)]
                assert delta[:-4] == [0]*(len(base)-4)
                assert delta[-4:] == [int(j == l) for l in range(4)]
                count += 1
    bands = 0
    for i, c in enumerate(centers):
        for x in [A[i]] + [(1-i,)+z for z in cube(2)]:
            high = [F(t, 3) for t in (sum(x), *(1-2*y for y in x), 0, 0, 0)]
            diff = [a-b for a, b in zip(high, c)]
            slope = 512*max(abs(v+(4*j+4)*diff[1]) for j, v in enumerate(diff))
            for bits in (2, 10, 80, 240):
                for sign in (-1, 0, 1):
                    t = (F(3, 2)+sign*F(1, 2**bits))/slope
                    evaluate([u+t*v for u, v in zip(c, diff)], (i, x))
                    bands += 1
    return count, len(base), bands


def bands():
    # Probe a graph with the eight raw comparisons, including its additions.
    centers = [(0, 0, 1, 1, -1, -1, 0), (0, 2, 0, 0, -1, -1, 0)]
    power, gain = 2**80, 2**20

    def probes(i, z):
        c = centers[i]
        v = (0, -i*(3+z), 1, 2+z, 0, 0, 0)
        lam = sum(sum(a*b for a, b in zip(v, rows(x))) for x in cube(3))*F(1, 4)
        d = [a-lam*b for a, b in zip(v, c)]
        norm = max(map(abs, d))
        raw = [a+512*norm*b for a, b in zip(d, c)]
        assert max(map(abs, raw)) <= gain
        assert sum(a*b for a, b in zip(v, rows((i, i, i)))) == 0
        assert min(v[2:4]) == 1 and v[3]-2*v[2] == z
        out = {}
        p = 0
        for x in cube(3):
            terms = [-a for a, b in zip(raw[1:], rows(x)[1:]) if b]
            p += max(0, len(terms)-1) + 1
            out[p] = max(raw[0]+gain*256**p*power*z, sum(terms)+gain*512**p)
        return out

    count = 0
    for i in range(2):
        for p in probes(i, F(1, power)):
            lo, mid, hi = [probes(i, F(j*2**p, 4*power)) for j in (3, 4, 5)]
            assert all(lo[t]+hi[t]-2*mid[t] == 0 for t in lo if t < p)
            assert lo[p]+hi[p]-2*mid[p] >= (F(1, 4)-F(12, 256))*gain*2**p*256**p
            count += 1
    return count


if __name__ == "__main__":
    cases = [join(0, lambda u: u[0], lambda v: (0, 1)),
             join(1, lambda u: u[1]-u[0], lambda v: (v[0], 1-v[0])),
             join(2, lambda u: u[2]-sum(u[:2]), lambda v: v),
             join(3, lambda u: 2*u[3]-sum(u[:3]),
                  lambda v: (F(v[0]+v[1]-v[2], 2), v[0]))]
    print("center gaps and extensions", tuple(map(sum, zip(*cases))))
    print("disjoint cubes blocked", [duplicate(r) for r in range(1, 6)])
    print("joint second differences, columns, transition prices", restrictions())
    print("independent comparisons on anchored prices", bands())
