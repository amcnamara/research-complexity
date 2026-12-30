"""Exact finite replay for the simultaneous violation bound."""
from fractions import Fraction as F
from itertools import product
from math import lcm


def h(m, c, n):
    u = m - n
    return F(u, 2) * sum(F(w*w, 2*w+u) for w in [c*m, c*m-n])


def roots():
    for c, t in [(1, 51996937206279), (2, 68765790198437)]:
        lo = F(t, 10**14)
        hi = F(t+1, 10**14)
        assert lo**2 < 2*h(1, c, lo) and hi**2 > 2*h(1, c, hi)
        print("c", c, "density bracket", lo**2, hi**2)


def square(m, c, n, eps):
    # Conditional means in integral units K. There are only two
    # positive labels, regardless of the number of zero labels.
    C, u = c*m, m-n
    t = [F(w, 2*w+u) for w in (C, C-n)]
    K = lcm(t[0].denominator, t[1].denominator, eps.denominator)
    bank = [[j*K]*n + [int(K*t[j])]*u for j in (0, 1)]
    # Both selector weights are 1/2. Use denominator 2K for the output.
    z = [int(2*K*eps) if a<n and b<n else
         int(K*t[1]) if a<n or b<n else 0
         for a, b in product(range(m), repeat=2)]
    pooled = [x+y for x, y in zip(*bank)]
    for (a, b), v in zip(product(range(m), repeat=2), z):
        assert max(0, pooled[a]+pooled[b]-2*K) <= v <= min(pooled[a], pooled[b])
        if a<n and b<n:
            assert v - (bank[1][a]+bank[1][b]-K) == 2*K*eps-K
    tables = []
    for data in bank:
        choices = []
        for side, q in product(range(2), product(range(2), repeat=m)):
            loss = sum(abs(K*bit-x) for bit, x in zip(q, data))
            reading = [q[b]*data[a] if side else q[a]*data[b]
                       for a, b in product(range(m), repeat=2)]
            choices.append((loss, reading))
        tables.append(choices)
    worst = max(sum(abs(w-x-y) for w, x, y in zip(z, p, q))-C*(a+b)
                for (a, p), (b, q) in product(*tables))
    assert (worst <= 0) == ((F(1, 2)-eps)*n*n <= h(m, c, n))
    return len(tables[0])**2


def schedule(m, c, r, s, R, S, a, b):
    # r,s are counts in the main component, R,S include other components.
    u, v = m-R, m-S
    w, z = c*m-b, c*m-a
    left = F(u*w*z, 2*z+u)
    right = F(v*w*z, 2*w+v)
    assert min(left, right)**2 <= F(u*z*z, 2*z+u)*F(v*w*w, 2*w+v)
    # The two main-component classes can choose opposite schedules.
    plans = []
    for A, B in [(a, b), (r-a, s-b)]:
        zx, wy = c*m-A, c*m-B
        px, py = F(zx, 2*zx+u), F(wy, 2*wy+v)
        use_x = u*wy*px <= v*zx*py
        h0, l0 = (px, wy*u) if use_x else (py, zx*v)
        assert F(1, 3) <= h0 <= F(1, 2)
        plans.append(h0*l0)
    mid = F(R+S+r+s, 4)
    assert sum(plans)/2 <= h(m, c, mid)


if __name__ == "__main__":
    roots()
    checks = sum(square(m, c, n, eps) for m in range(2, 7)
                 for c in [1, 2] for n in range(1, m)
                 for eps in [F(0), F(1, 32)])
    print("two-label tests", checks)
    steps = 0
    for m in range(2, 9):
        for c in [1, 2]:
            for R, S in product(range(1, m), repeat=2):
                for r, s in product(range(1, R+1), range(1, S+1)):
                    for a, b in product(range(r+1), range(s+1)):
                        schedule(m, c, r, s, R, S, a, b)
                        steps += 1
    print("component and class parameters", steps)
