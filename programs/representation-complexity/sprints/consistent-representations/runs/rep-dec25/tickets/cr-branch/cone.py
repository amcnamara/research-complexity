"""The positive evaluation map on square cones in signed coordinates."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod

ROWS = ((1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1))


def phi(a):
    return tuple(sum(x*y for x, y in zip(r, a)) for r in ROWS)


def T(left, right):
    a, x, y = left
    b, u, v = right
    return 2*a*b + x*(u+v) + y*(u-v)


def det(mat):
    n = len(mat)
    return sum((-1)**sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
               * prod(row[j] for row, j in zip(mat, p)) for p in permutations(range(n)))


def frame(a):
    """Maximize determinant after fixing the zero coordinates to zero."""
    s = phi(a)
    if not any(s):
        return {}
    zero = [i for i, z in enumerate(s) if not z]
    active = [i for i, z in enumerate(s) if z]

    def matrix(indices):
        return [tuple(F(y)/(s[i] or 1) for y in ROWS[i]) for i in indices]

    choices = [zero+list(sel) for sel in combinations(active, 3-len(zero))]
    indices = max(choices, key=lambda inds: abs(det(matrix(inds))))
    m = matrix(indices)
    basis = {}
    for j in indices[len(zero):]:
        def replace(k):
            return [[F(i == j) if l == k else val for l, val in enumerate(row)]
                    for i, row in zip(indices, m)]

        e = tuple(det(replace(k))/det(m) for k in range(3))
        assert all(abs(x) <= b for x, b in zip(phi(e), s))
        assert all(phi(e)[l] == (s[j] if l == j else 0) for l in indices)
        basis[j] = e
    return basis


def perturb(a, h):
    t, x, y = a
    v = (t/2, x/2 + (t-abs(x))/4, y/2 - (t-abs(y))/4)
    measured = [u/s if s else F(0) for u, s in zip(phi(v), phi(a))]
    assert all(0 <= z <= 1 for z in measured)
    E = frame(a)
    assert tuple(sum(measured[i]*r[j] for i, r in E.items())
                 for j in range(3)) == v
    return E, measured, tuple(x-h*y for x, y in zip(a, v))


def run(a, b, p):
    h, A, width = F(1, 2), F(2), 3
    L = 8*width
    hh = h/(L*A)
    E, x, left = perturb(a, hh)
    G, y, right = perturb(b, hh)
    s, true = T(a, b), T(left, right)
    assert 0 <= true <= s
    lin = [(i, T(v, b)) for i, v in E.items()]
    lin += [(4+j, T(a, w)) for j, w in G.items()]
    mix = [(i, 4+j, T(v, w)) for i, v in E.items() for j, w in G.items()]
    assert all(abs(r[-1]) <= s for r in lin+mix)
    f = s*(1+hh/2)
    obs = []
    weights = [F(0)]*8
    xy = x+y
    d = A*(1-s/f)/h if f else F(0)
    obs.append((d, F(1)))
    rho = 1/A**p
    base = rho*d
    cost = F(0)
    for i, c in lin:
        w = abs(c)/(L*f) if f else F(0)
        obs.append((w, xy[i] if c >= 0 else -xy[i]))
        cost += rho*w/2*(xy[i]**p-1)**2
        base += rho*w/2
        weights[i] += rho*w/2
    for i, j, c in mix:
        w = h*abs(c)/(L*L*A*f) if f else F(0)
        obs.append((w, -xy[i]*xy[j] if c >= 0 else xy[i]*xy[j]))
        cost += rho*w/2*(xy[i]**p-xy[j]**p)**2
        weights[i] += rho*w/2
        weights[j] += rho*w/2
    rest = 1-sum(w for w, _ in obs)
    assert rest >= 0 and max(weights+[base]) <= F(1, 4)
    obs.append((rest, F(0)))
    u = sum(w*val for w, val in obs)
    assert u == (A*(1-true/f)/h if f else F(0))
    # Expand the dyadic square list. No square root arithmetic is needed.
    for w, val in obs:
        q, multiplier = p, rho*w
        while q >= 2:
            q //= 2
            cost += multiplier*(val**q-u**q)**2
            if q > 1:
                multiplier *= 2*u**q
    cost += F(1, 2)-base
    cost += sum((F(1, 4)-w)*v**(2*p) for w, v in zip(weights, xy))
    assert 1-(u/A)**p == (2-sum(v**(2*p) for v in xy))/4 + cost
    return (s == 0, any(z[-1] < 0 for z in lin+mix))


if __name__ == "__main__":
    vals = [F(-1), F(-1, 3), F(0), F(1)]
    vectors = [(F(1), x, y) for x, y in product(vals, repeat=2)]+[(F(0),)*3]
    cases = [run(a, b, p) for a, b, p in product(vectors, vectors, (2, 4, 8, 16))]
    print("positive joins, zero outputs, cases with negative coefficients",
          len(cases), sum(z for z, _ in cases), sum(n for _, n in cases))
    # Delta in the naive rounded vector leaves the subspace.
    v = list(phi((F(1), F(1, 3), F(0))))
    v[0] += F(1, 1000)
    assert v[0]+v[1] != v[2]+v[3]
