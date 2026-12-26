"""Small floating-point checks. The identities and estimates are proved in the notes."""
from cmath import exp
from fractions import Fraction
from itertools import product
from math import ceil, comb, cos, fsum, pi, sin, sqrt

tol = 2e-9


def close(a, b):
    assert abs(a-b) < tol, (a, b)


def window(q, L, j):
    return abs(sum(exp(2j*pi*a*j/q) for a in range(L)))**2 / (q*L)


def sample(p, g):
    # Construct the actual finite law using all distinct threshold cuts.
    q = [x+y for x, y in zip(p, g)]
    levels = {0.0, 1.0}
    for a in [g, q, [x-1 for x in q]]:
        assert all(v <= w + tol for v, w in zip(a, a[1:]))
        levels.update(x for x in a if 0 < x < 1)
    levels = sorted(levels)
    got_p, got_g = [0.]*len(p), [0.]*len(p)
    tiny = 0.
    for lo, hi in zip(levels, levels[1:]):
        # Ignore rounding-width intervals, and charge their full mass to error.
        if hi-lo < 1e-13:
            tiny += hi-lo
            continue
        t = (lo+hi)/2
        for i, (v, b) in enumerate(zip(g, q)):
            gate = v >= t
            A, B = b >= 1+t, b >= t
            assert A <= gate <= B
            got_p[i] += (hi-lo) * (A or (B and not gate))
            got_g[i] += (hi-lo) * gate
    assert tiny < tol
    for a, b in zip(got_p+got_g, p+g):
        close(a, b)


def adverse(N, gamma):
    # Shift each observed probability by the permitted error to reduce
    # all three drops. Put the unused guard rise on an intervening step.
    n, m = N-1, (N+1)//2
    eps, rho, d = 1/256, 1/48, (1-gamma)/2
    vals = [d-eps, eps, gamma-eps, eps, 1-eps, 1-d+eps]
    p = [vals[min(5, max(0, w-m+4))] for w in range(N+1)]
    inc = [0.]*N
    inc[m-4], inc[m-2], inc[m-1], inc[m] = d-2*eps, gamma-2*eps, 6*eps, d-2*eps
    assert min(inc) >= 0
    g = [fsum(inc[:w]) for w in range(N+1)]
    sample(p, g)
    L = 2*N+1
    u = [(-1)**(j-m)*6*window(6*L, L, j-m) for j in range(N)]
    assert sum(map(abs, u)) <= 6+tol
    B = comb(n, n//2)
    c = [u[j]*(comb(n, j)/B) for j in range(N)]
    w = [a-b for a, b in zip([0.]+c, c+[0.])]
    # Worst independent layer errors for the linear functional.
    worst = [v-rho if a > 0 else v+rho for a, v in zip(w, g)]
    ratio = fsum(a*v for a, v in zip(w, worst))
    assert ratio >= (16/17)*d-8*eps-12*rho > 1/32
    print("noisy layers", N, "gamma %.6g" % gamma, "D/B %.6g" % ratio)


def expansion(N, a):
    m, q = (N+1)//2, 3*(N+1)
    L = ceil(a*q)
    inc = [window(q, L, j-m) for j in range(N)]
    close(fsum(window(q, L, j) for j in range(q)), 1.)
    assert inc[m]+tol >= a
    g = [fsum(inc[:w]) for w in range(N+1)]
    p = [3/8 if w < m else 1. if w == m else 1.-float(a) for w in range(N+1)]
    sample(p, g)
    # Enumerate individual literal products in the real expansion of G.
    empty = (-1,)*N
    terms = {face: 0j for face in product((-1, 0, 1), repeat=N)}
    for i in range(N):
        terms[empty[:i]+(1,)+empty[i+1:]] += 1/q
    bound = N/q
    for ell in range(1-L, L):
        if not ell:
            continue
        theta = 2*pi*ell/q
        z = exp(1j*theta)
        c, s = cos(theta/2), abs(sin(theta/2))
        v = exp(1j*theta/2) * (c-s/sqrt(3))
        choices = {-1: v, 0: 1-v, 1: z-v}
        b = c + sqrt(3)*s
        close(sum(map(abs, choices.values())), b)
        coeff = ((L-abs(ell))/(q*L))*z**(-m)/(1-z)
        bound += abs(coeff)*(1+b**N)
        terms[empty] += coeff
        for face in terms:
            val = coeff
            for bit in face:
                val *= choices[bit]
            terms[face] -= val
    assert max(abs(a.imag) for a in terms.values()) < tol
    mass = fsum(abs(a.real) for a in terms.values())
    assert mass <= bound + tol
    for x in product((0, 1), repeat=N):
        image = product(*[(-1, b) for b in x])
        close(fsum(terms[face].real for face in image), g[sum(x)])
    print("expanded", N, str(a), len(terms), "mass %.6g" % mass, "bound %.6g" % bound)


def critical(N):
    # Sum the unsimplified triangle bound in units of 2^N/N.
    q, L = 3*(N+1), N+1
    small = 2.**(-N)
    total = small*N/q
    for ell in range(1, L):
        half = pi*ell/q
        normalized = cos(pi/3-half)**N
        total += 2*(L-ell)/(q*L)*(small+normalized)/(2*sin(half))
    return N*total


def repair(N):
    # Keep a common fraction of the three original circuits, then test
    # every weight of every new deterministic answer.
    q, m, gamma = 3*(N+1), (N+1)//2, (N-1).bit_length()/N
    L = ceil(Fraction(q, 24))
    keep = L/q
    assert L >= 2 and keep < 1/12
    d = (1-gamma)/2
    old = [(m-4, d), (m-2, gamma), (m, d)]
    h = [window(q, L, k) for k in range(q)]
    close(fsum(h), 1.)
    b = [fsum(p*h[(j-i) % q] for i, p in old) for j in range(N)]
    assert min(b) >= 0 and max(b) <= keep + tol and fsum(b) <= 1+tol
    f = [int(w >= m) for w in range(N+1)]
    law = []
    for i, prob in old:
        if i == m-4:
            y = [int(f[w] or w <= i) for w in range(N+1)]
        elif i == m-2:
            y = [int(f[w] or w == i) for w in range(N+1)]
        else:
            y = [int(f[w] and w <= i) for w in range(N+1)]
        law.append((prob*keep, i, y))
    for j in range(N):
        prob = b[j]-sum(p*keep for i, p in old if i == j)
        assert prob >= -tol
        if j < m-1:
            y = [int(f[w] or w == j) for w in range(N+1)]
        elif j == m-1:
            y = [1-v for v in f]
        else:
            y = [int(f[w] and w != j+1) for w in range(N+1)]
        law.append((prob, j, y))
    for _, i, y in law:
        assert [j for j in range(N) if y[j] > y[j+1]] == [i]
    errors = [fsum(p for p, _, y in law if y[w] != f[w]) for w in range(N+1)]
    assert max(errors) <= 3*keep + tol < d
    for j in range(N):
        close(fsum(p for p, i, _ in law if j == i), b[j])
    # Direct check of the three frequency tests and the weighted identity.
    n = N-1
    weights = [comb(n, j)/comb(n, n//2)*v for j, v in enumerate(b)]
    omega = (1j, -1, -1j)
    for theta in (0.0, 0.025, -0.04):
        def W(k):
            return (1-cos(k*theta))*(1-cos((k-4)*theta))
        residue = fsum((3 if k % 4 == 0 else -1)*v*W(k)
                       for k, v in enumerate(weights, 4-m))
        freq = sum(z**k*v*W(k) for k, v in enumerate(weights, 4-m) for z in omega)
        close(residue, freq)
    print("repair", N, "kept %.6g" % keep, "max error %.6g" % max(errors))


if __name__ == "__main__":
    for N in (64, 65, 128, 255, 512):
        for gamma in (1/3, (N-1).bit_length()/N):
            adverse(N, gamma)
        repair(N)
    for N in (7, 8):
        for den in (3, 6, 16):
            expansion(N, Fraction(1, den))
    print("critical bound times N/2^N",
          [(n, round(critical(n), 6)) for n in (64, 128, 256, 512, 1024, 2048, 4096)])
