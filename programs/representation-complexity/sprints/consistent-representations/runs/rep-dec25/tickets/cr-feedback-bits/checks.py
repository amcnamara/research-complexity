"""Component checks for cr-feedback-bits. Uses exact rationals and small periodic quadrature."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, floor, isqrt

import numpy as np


def groups():
    checks = 0
    for size in (4, 5, 7, 8, 9):
        for weights in (range(size), (1,)*(size-1)+(16,), (1, 4)+(0,)*(size-2)):
            p = [F(w, sum(weights)) for w in weights]

            def f(x):
                return x*x/(1+x)

            g = 1
            previous = sum(map(f, p))
            while 2*g <= size:
                difference = collision = value = 0
                for union in combinations(range(size), 2*g):
                    total = sum(p[i] for i in union)
                    value += f(total)
                    for child in combinations(union, g):
                        a = sum(p[i] for i in child)
                        b = total-a
                        collision += a*b
                        difference += f(a)+f(b)-f(total)
                        checks += 1
                pairs = comb(size, 2*g)*comb(2*g, g)
                value *= F(size, 2*g*comb(size, 2*g))
                assert difference*size/(2*g*pairs) == previous-value
                assert collision/pairs == g*g*(1-sum(x*x for x in p))/(size*(size-1))
                previous = value
                g *= 2
    print("ordered disjoint pairs", checks)


def encode(values, cap):
    payload = "".join(str(int(z < 0)) + "1"*abs(z) + "0" for z in values)
    return "0" if len(payload) > cap else "1"+payload


def decode(code):
    if code[0] == "0":
        return None
    i = 1
    values = []
    while i < len(code):
        end = code.index("0", i+1)
        values.append((1-2*int(code[i]))*(end-i-1))
        i = end+1
    return tuple(values)


def coding():
    for i in range(-200, 201):
        y = F(i, 13)
        k, r = floor(y), y-floor(y)
        assert (1-r)*k+r*(k+1) == y
        assert (1-r)*abs(k)+r*abs(k+1) == abs(y)
        assert (1-r)*k*k+r*(k+1)**2 <= y*y+abs(y)
    checks = 0
    for values in product(range(-4, 5), repeat=4):
        cost = sum(2+abs(v) for v in values)
        for cap in (cost-1, cost):
            code = encode(values, cap)
            assert len(code) <= cap+1
            assert decode(code) == (values if cap == cost else None)
            checks += 1
    print("rounding points", 401, "code tests", checks)


def ceiling_root(x):
    k = isqrt(x.numerator//x.denominator)
    return k if k*k == x else k+1


def schedules():
    # Round upper error bounds up to the next point on a fine dyadic grid
    # to avoid large products of coprime denominators.
    def up(x):
        return F(-((-x.numerator << 40)//x.denominator), 2**40)

    # All absolute multipliers are one. Round each summand separately.
    for power in range(4, 301):
        N = 2**power
        # Include one extra j=0 subtraction in the group sum below.
        bits = time = noise = clipping = 0
        for j in range(power+1):
            w = 2**j
            M = ceiling_root(F(N**4, w**3))+ceiling_root(F(N**3, w))
            bits += M
            time += w*M
            noise += up(F(N*N, w*w*M))
            clipping += up(F(N, M))
        assert bits <= 8*N*N and time <= 10*N*N
        assert noise <= 4 and clipping <= 4
        # Group scales, including a separate subtraction at m=n.
        scaled_cost, variance = F(0), F(0)
        for j in [0]+list(range(2*power+6)):
            s = 2**j
            M = ceiling_root(F(N**4*s))
            scaled_cost += F((j+1)*M, s*N*N)
            variance += up(F((j+1)*N*N, M))
        assert scaled_cost <= 14 and variance <= 13
    print("dyadic schedules", 297)


def count(prob, omit, h):
    # Generating polynomial after deletions and multiplication by (z-1)^|omit|.
    p = [F(1)]
    for i, q in enumerate(prob):
        a, b = (-1, 1) if i in omit else (1-q, q)
        p = [a*x+b*y for x, y in zip(p+[0], [0]+p)]
    return p[h]


def curvature():
    rows = 0
    for k in range(3, 8):
        for den in (9, 16, 64, 513):
            q = [F(i % 4 + 1, den) for i in range(k)]
            a = [(-1)**i*z*z for i, z in enumerate(q)]
            b = [z*z for z in q]
            fisher = hess = grad = 0
            for h in range(k+1):
                prob = count(q, (), h)
                d = {J: count(q, J, h)/prob for size in (1, 2, 3)
                     for J in combinations(range(k), size)}

                def D(*idx):
                    return d[tuple(sorted(idx))]

                def K(i, j):
                    return D(i)*D(j)-(D(i, j) if i != j else 0)

                first = sum(a[i]*D(i) for i in range(k))
                grad += prob*first
                fisher += prob*first*first
                hess += prob*(sum(a[i]*a[j]*K(i, j) for i, j in product(range(k), repeat=2))
                              -sum(b[i]*D(i) for i in range(k)))
                for i in range(k):
                    assert sum(K(i, j)*q[j]*(1-q[j]) for j in range(k) if j != i) <= 1/(q[i]*(1-q[i]))
                    for j, l in combinations(set(range(k))-{i}, 2):
                        assert K(i, j) >= 0 and K(i, l) >= 0
                        assert K(i, j)-K(i, l) == (q[l]-q[j])*(D(i)*D(j, l)-D(i, j, l))
                        rows += 1
            assert fisher == hess and grad == 0
    print("exact curvature comparisons", rows)


def physical(x, c, n, w, time, side):
    factor = 1+side*.05*np.cos(x)
    p = factor/(n*w)
    k = 4*np.arcsin(np.sqrt(p))**2
    slow = 2*k/(1.5+np.sqrt(2.25-4*k))
    fast = 1.5-slow
    response = (-np.expm1(-slow*time)-slow/(fast-slow) *
                (np.exp(-slow*time)-np.exp(-fast*time)))/2
    return c*response/factor


def posterior():
    # Periodic spectral derivatives give independent checks of the divergence and
    # transport formulas. Use two active coordinates, 1 count, and a list that
    # switches between a singleton, a pair and the other singleton.
    grid = 72
    axis = np.arange(grid)*(2*np.pi/grid)
    x = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
    frequency = np.fft.fftfreq(grid)*grid

    def derivative(f, i):
        shape = [1]*f.ndim
        shape[i] = grid
        return np.fft.ifft(np.fft.fft(f, axis=i)*(1j*frequency.reshape(shape)), axis=i).real

    def dot(u, v):
        return (u*v).sum(axis=-1)

    def gradient(f):
        return np.stack([derivative(f, i) for i in range(2)], axis=-1)

    def divergence(u):
        return sum(derivative(u[..., i], i) for i in range(2))

    def counts(p):
        return [(1-p).prod(axis=-1), p.sum(axis=-1)-2*p.prod(axis=-1), p.prod(axis=-1)]

    n, w, theta = 4096, 3., .15
    tests = 0
    max_error = 0.
    centered = np.zeros_like(x)
    for signs in product((-1., 1.), repeat=2):
        S = np.array(signs)
        c = np.where(S == 1, .60, .65)
        rho = 1+theta*S*np.cos(x)/c
        density = rho.prod(axis=-1)
        H = S/rho
        J = -np.sin(x)/c
        centered += density[..., None]*H
        score = (H*np.cos(x)/c).sum(axis=-1)
        first = physical(x, c, n, w, n, 1)
        other = physical(x, c, n, w, n//2, -1)
        for h, P in enumerate(counts(first)):
            post = P*density
            post /= post.sum()
            G = gradient(np.log(P))
            mask = np.array([[1., 0.], [1., 1.], [0., 1.]][h])
            second = counts(other) if h == 1 else [other[..., h//2], 1-other[..., h//2]]
            stack, freq2 = [], []
            for pattern in [np.ones(2), mask]:
                for j in range(5):
                    stack.append(np.cos(j*x)*pattern/(j+1)**3)
                    freq2.append(j*j)
            A = np.stack(stack, axis=-2)
            Q = np.linalg.inv(np.eye(2) + A.swapaxes(-1, -2) @ A)
            y = (Q @ H[..., None])[..., 0]
            u = H-y
            residual = (A @ y[..., None])[..., 0]
            l = np.stack([dot(derivative(A[..., i], i), residual) for i in range(2)], axis=-1)
            drift = S*(-theta*np.sin(x))/(rho*c)
            integrand = (-np.array(freq2)*residual**2).sum(axis=-1)+dot((G+drift)*y, l)
            for i in range(2):
                dy = derivative(y, i)
                da = derivative(A[..., i], i)
                integrand += (dy[..., i]*l[..., i]+y[..., i]*dot(da, (A@dy[..., None])[..., 0])
                              +y[..., i]**2*dot(da, da))
            assert abs((post*integrand).sum()) < 1e-11
            V = J*u
            div = divergence(post[..., None]*V)/post
            lhs = (post*div**2).sum()
            loggrad = gradient(np.log(post))
            rhs = sum((post*(derivative(V[..., i], j)*derivative(V[..., j], i)
                             -V[..., i]*V[..., j]*derivative(loggrad[..., i], j))).sum()
                      for i, j in product(range(2), repeat=2))
            assert abs(lhs-rhs) < 1e-10
            for R in second:
                weight = post*R
                direct = (weight*score).sum()/weight.sum()
                projected = (weight*(dot(J*H, G)-div+dot(J*y, gradient(np.log(R))))).sum()/weight.sum()
                max_error = max(max_error, abs(direct-projected))
                tests += 1
    assert np.max(np.abs(centered)) < 1e-13
    assert max_error < 1e-10
    print("posterior comparisons", tests, "max error", max_error)


if __name__ == "__main__":
    groups()
    coding()
    schedules()
    curvature()
    posterior()
