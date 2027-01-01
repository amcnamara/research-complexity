"""Exact local tests for common-columns.md. All wall labels are prescribed."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter


def scaled(c, w):
    return tuple(c*a for a in w)


def plus(w, v):
    return tuple(a+b for a, b in zip(w, v, strict=True))


def gap(w, x):
    # Coordinates throughout this file are gap polynomial coefficients.
    k = len(x)
    return w[0] + sum(w[i+1] for i in range(k) if x[i]) + sum(
        v for v, (i, j) in zip(w[k+1:], combinations(range(k), 2), strict=True)
        if x[i] and x[j])


def pair(k, i, j):
    return k+1+list(combinations(range(k), 2)).index((i, j))


def central(k, b, beta):
    t = (k+1)//2
    return (-t*b, *(b+(1-t)*a for a in beta),
            *(u+v for u, v in combinations(beta, 2)))


def rebuild(k, coeff):
    t = (k+1)//2
    _, s, *rest = coeff
    u, v = rest[:k], rest[k:]
    m = sum(coeff)*F(1, 2)
    return central(k, s-(t+1)*m+sum(v),
                   [m+a-b for a, b in zip(u, v, strict=True)])


def components(k, w):
    t = (k+1)//2
    def bij(i, j):
        return w[pair(k, i, j)]
    first = (bij(0, 1)+bij(0, 2)-bij(1, 2))*F(1, 2)
    beta = [first]+[bij(0, j)-first for j in range(1, k)]
    terms = [w[i+1]+(t-1)*beta[i] for i in range(k)]
    b = sum(terms[:-1])+(2-k)*terms[-1]
    m = sorted(beta)[t]
    u, v = [max(0, a-m) for a in beta], [max(0, m-a) for a in beta]
    coeff = (-b-(t-1)*m-sum(u), b+(t+1)*m-sum(v), *u, *v)
    assert rebuild(k, coeff) == central(k, b, beta)
    return coeff, plus(w, scaled(-1, central(k, b, beta)))


def clip(k, w):
    coeff, v = components(k, w)
    cost = k*k*sum(max(0, -r) for r in coeff)
    R = sum(map(abs, v))+cost
    kept = tuple(min(2*R, a) for a in coeff)
    changed = plus(rebuild(k, kept), v)
    t = (k+1)//2
    edge = pair(k, 2, 3)
    u = sorted(scaled(-1, v[1:k+1]), reverse=True)
    d = min(map(abs, w[1:k+1]))-sum(map(abs, w[k+1:]))
    e = min(u[t-1], -u[t])-sum(map(abs, v[k+1:]))-cost
    x = max(0, min(-w[edge], d), min(-v[edge], e))
    return changed, R, max(0, d, e), x


def fixed_wall(x, z, balanced):
    k, t = len(x), (len(x)+1)//2
    u = [2*v-1 for v in x]
    if balanced:
        i = x[:-1].index(x[-1])
        u[i] += (k-2)*u[-1]-sum(u[:-1])
        assert sum(u[:-1]) == (k-2)*u[-1]
        assert all((2*v-1)*a >= 1 for v, a in zip(x, u))
    a = sum(v*b for v, b in zip(x, u))+z*x[2]*x[3]
    w = [a]+[-v for v in u]+[0]*(k*(k-1)//2)
    w[pair(k, 2, 3)] = -z
    assert gap(w, x) == 0
    return tuple(w)


def rays(k):
    for j in range(2*k+2):
        yield rebuild(k, tuple(int(i == j) for i in range(2*k+2)))


def contact_tests(k, rows, ctr):
    t = (k+1)//2
    for r in rays(k):
        for x in rows:
            j = sum(x)-t
            assert gap(r, x) in (j*(j-1)//2, j*(j+1)//2)
            ctr['ray values'] += 1
    for x in rows:
        w = fixed_wall(x, F(1, 4), False)
        for r in rays(k):
            if gap(r, x):
                continue
            for a in (0, 5, 2**40):
                v = plus(w, scaled(a, r))
                q, R, _, _ = clip(k, v)
                assert R > 0 and gap(q, x) == gap(v, x) == 0
                assert q != v or a < 2**40
                for other in rows:
                    old, new = gap(v, other), gap(q, other)
                    assert (new == 0) == (other == x)
                    assert old == new or R <= new < old
                    ctr['contact inequalities'] += 1


def probe_tests(k, rows, ctr):
    t = (k+1)//2
    centers = list(rays(k))
    # Extra ties on boundary rays and strictly positive adjacent slacks.
    centers += [central(k, -t, [1]*k),
                rebuild(k, [2, 1]+list(range(1, 2*k+1)))]
    zero = scaled(0, centers[0])
    for c in centers:
        assert clip(k, c) == (zero, 0, 0, 0)
    # A physical fragment with shared inputs, additions and repeated arms.
    ops = [(1, 0, 2), (0, -1, -1), (1, -1, 3), (1, -3, -3),
           (0, -1, -2), (1, -1, -4), (0, -4, -1), (1, -1, 0)]
    Q, gain = 2**32, 2**16
    for x in rows:
        middle = sum(x) == t
        for c in ([zero]+centers if middle else [zero]):
            eps = F(1, 2**80)
            for p, (is_max, _, _) in enumerate(ops, 1):
                if not is_max:
                    continue
                values = []
                for mul in (3, 4, 5):
                    z = F(mul*2**p, 4*Q)
                    v = fixed_wall(x, z, middle)
                    w = plus(c, scaled(eps, v))
                    assert gap(w, x) == 0
                    q, R, Y, X = clip(k, w)
                    assert (Y, X) == (eps*(1-z), eps*z)
                    assert gap(q, x) == 0
                    s = [q[0]]+list(scaled(-1, q[1:]))
                    for i, (test, l, r) in enumerate(ops, 1):
                        a, b = s[l], s[r]
                        if test:
                            a, b = a+gain*256**i*Q*X, b+gain*512**i*Y
                            if i < p:
                                assert a > b
                            s.append(max(a, b))
                        else:
                            s.append(a+b)
                    values.append(s)
                diff = [u-2*v+w for u, v, w in zip(*values)]
                j = len(zero)+p-1
                assert not any(diff[:j])
                assert 8*diff[j] > gain*eps*2**p*256**p
                ctr['three-price rows'] += 1
            ctr['wall and center pairs'] += 1


if __name__ == '__main__':
    totals = Counter()
    for size in (4, 5, 6):
        labels = list(product((0, 1), repeat=size))
        contact_tests(size, labels, totals)
        probe_tests(size, labels, totals)
    for key, value in sorted(totals.items()):
        print(key, value)
