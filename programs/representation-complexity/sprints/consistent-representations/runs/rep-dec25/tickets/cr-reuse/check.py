"""Whole-word checks for reuse.md and composition.md. Python 3.12+, standard library."""

from fractions import Fraction as F
from itertools import product
from math import comb, cos, factorial, isqrt, pi, prod
from random import Random


def normalize(w):
    z = sum(w.values())
    return {x: p / z for x, p in w.items()}


def tv(p, q):
    assert p.keys() == q.keys() and sum(p.values()) == sum(q.values()) == 1
    return sum(abs(px - q[x]) for x, px in p.items()) / 2


def field(values, y):
    """Exponentiated linear interpolant of the log weights on monotone words."""
    return values[0] * prod(F(values[i + 1], values[i]) for i, a in enumerate(y) if a)


def rises(y):
    return sum(a < b for a, b in zip(y, y[1:]))


def count_test(n, m, rho, eps):
    # Aggregate equal head counts ONLY. Every law here is constant on each such fiber.
    l = n - m
    eta = F(1, 4**n)
    cells = list(product(range(m + 1), product((0, 1), repeat=l)))
    binom = [comb(l, k) for k in range(l + 1)]
    base = normalize({(j, y): comb(m, j) * field(binom, y) * F(1, 2**(3*n*rises(y)))
                      for j, y in cells})
    ideal = normalize({(j, y): p * (not rises(y)) for (j, y), p in base.items()})
    bins = [sum(p for (j, y), p in base.items() if j + sum(y) == t)
            for t in range(n + 1)]
    target = [F(comb(n, t), 2**n) * (1 + rho*(-1)**t) for t in range(n + 1)]
    p = {(j, y): v * target[j+sum(y)] / bins[j+sum(y)] for (j, y), v in base.items()}
    p0 = {(j, y): v * (1 + rho*(-1)**(j + sum(y))) for (j, y), v in ideal.items()}
    for x, v in p.items():
        assert 0 < v <= (1 + rho)*(1 + eta)*base[x]
    for t in range(n + 1):
        assert F(1, 1 + eta) <= bins[t]*2**n/comb(n, t) <= 1 + eta
        assert sum(v for (j, y), v in p.items() if j + sum(y) == t) == target[t]
    assert tv(p, base) == rho/2 and tv(p, p0) <= eta

    # Use finite parameters on the full cube, including the wrong parity and every rise.
    M = 6*n
    if m == 1:
        g = [[v*(1 + rho*(-1)**(j+k)) for k, v in enumerate(binom)] for j in (0, 1)]
        single = normalize({(j, y): field(g[j], y) * F(1, 2**(M*M*rises(y)))
                            for j, y in cells})
        assert tv(single, p) < eps

    lam = rho - 2*eps + 4*eta
    assert 0 < lam < rho
    even = [x for x in cells if (x[0] + sum(x[1])) % 2 == 0]
    masses = [2*sum(ideal[x] for x in even if x[0] == j) for j in range(m + 1)]
    assert sum(masses) == 1
    selected = []
    w = F(0)
    for j in sorted(range(m + 1), key=lambda a: -masses[a]):
        selected.append(j)
        w += masses[j]
        if w >= 2*lam/(rho+lam):
            break
    q0 = {(j, y): v * (1-lam + 2*lam/w * (j in selected and (j+sum(y)) % 2 == 0))
          for (j, y), v in ideal.items()}
    q = {x: (1-lam)*v for x, v in base.items()}
    for j in selected:
        weights = [v * F(1, 2**(M*((j+k) % 2))) for k, v in enumerate(binom)]
        component = normalize({
            (i, y): comb(m, i) * field(weights, y) * F(1, 2**(M*(i-j)**2 + M*M*rises(y)))
            for i, y in cells})
        for x in q:
            q[x] += lam*masses[j]/w * component[x]
    assert tv(q0, p0) == eps - 2*eta
    assert tv(q, q0) <= eta and tv(p, q) <= eps
    return len(cells)


def clipped_test(m, rng):
    """Include arbitrary cross edges, large spikes and a nonuniform tail reference."""
    n = m + 3
    words = list(product((0, 1), repeat=n))
    ref = normalize({x: F(2)**(2*x[m] - 4*x[m]*x[m+1]) for x in words})
    chi = {x: (-1)**sum(x[:m+2]) for x in words}
    # Last coordinate stands in for an independent spectral register.
    p = {x: v * (1 + F(3, 4)*chi[x]) * (1 + F(1, 3)*(-1)**x[-1])
         for x, v in ref.items()}
    B = F(7, 3)
    D = F(comb(m, m//2), 2**m)
    assert all(v <= B*ref[x] for x, v in p.items())
    # A centered layer attains the event discrepancy used in (5).
    assert abs(sum(v * (-1)**sum(x[:m]) for x, v in ref.items()
                   if (2*sum(x[:m]) - 2*(m//2))**2 < 1)) == D
    q = dict.fromkeys(words, F(0))
    cap = q.copy()
    charge = F(0)
    crossed = False
    for weight, strength in zip((521, 401, 73, 4, 1), (1, 3, 12, 80, 1)):
        mass = F(weight, 1000)
        J = [(i, j, rng.randint(-strength, strength))
             for i in range(n) for j in range(i+1)]
        if weight == 521:
            # Force a spike on the rare all-one word even in the smallest test.
            J.extend((i, i, 32) for i in range(n))
        law = normalize({x: v * F(2)**sum(c*x[i]*x[j] for i, j, c in J)
                         for x, v in ref.items()})
        clipped = {x: min(mass*v, B*ref[x]) for x, v in law.items()}
        charge += min(mass, B*D)
        assert abs(sum(chi[x]*v for x, v in clipped.items())) <= min(mass, B*D)
        for x in words:
            q[x] += mass*law[x]
            cap[x] += clipped[x]
            crossed |= clipped[x] < mass*law[x]
    assert crossed
    assert all(abs(p[x] - cap[x]) <= abs(p[x] - q[x]) for x in words)
    assert F(3, 4) <= 2*tv(p, q) + charge
    # Each sign gets its own event. Check the two conditionings on one clipped law.
    for lo, hi in product(range(4), repeat=2):
        def event(x, sign):
            return bool((hi if sign == 1 else lo) & (1 << x[-1]))

        def avg(x):
            return F(event(x, 1) + event(x, -1), 2)

        gap = sum((p[x]-cap[x])*event(x, chi[x]) for x in words)
        assert gap <= tv(p, q)
        diff = sum(cap[x]*(event(x, chi[x])-avg(x)) for x in words)
        assert abs(diff) <= charge/2
        assert sum(cap[x]*avg(x) for x in words) <= sum(q[x]*avg(x) for x in words)
    return len(words)


def sqrt_range(x):
    scale = 10**12
    b = isqrt(int(x * scale**2))
    return F(b, scale), F(b+1, scale)


def pi_range():
    # Machin's identity and two consecutive alternating sums.
    def atan(x, n):
        return sum((-1)**k * x**(2*k+1)/(2*k+1) for k in range(n))
    return (16*atan(F(1, 5), 12) - 4*atan(F(1, 239), 13),
            16*atan(F(1, 5), 13) - 4*atan(F(1, 239), 12))


def log_range(x):
    assert x >= 1
    t = (x-1)/(x+1)
    low = 2*sum(t**(2*k+1)/(2*k+1) for k in range(40))
    return low, low + 2*t**81/(81*(1-t*t))


def gaussian_interval(low_sq, high_sq):
    """Enclose P(|G| <= r) from a bracket on r^2. All inputs rational."""
    # Integrate Taylor polynomials for exp(-x^2/2) of odd and even degrees.
    def integral(r, n):
        return sum(r*(-r*r/2)**k/((2*k+1)*factorial(k)) for k in range(n+1))
    p, P = pi_range()
    low = integral(sqrt_range(low_sq)[0], 21)
    high = integral(sqrt_range(high_sq)[1], 22)
    assert 0 <= low <= high
    return low*sqrt_range(2/P)[0], high*sqrt_range(2/p)[1]


def D(a, q):
    if not q:
        return a/2, a/2
    low = high = F(0)
    for sign in [-1, 1]:
        weight = 1 + a*sign
        x = (1+q)*weight**2
        if x <= 1:
            continue
        s, t = (u/q for u in log_range(x))
        u, v = gaussian_interval(s, t)
        l, h = gaussian_interval((1+q)*s, (1+q)*t)
        low += (weight*l-v)/2
        high += (weight*h-u)/2
    return low, high


def thresholds():
    table = {}
    for a, q in product([F(1, 2), F(0)], [F(1), F(1, 4), F(0)]):
        low, high = table[a, q] = D(a, q)
        assert 0 <= high - low < F(1, 10**9)
        print(f"D({a}, {q}) = {float(low):.8f} (rounded)")
    half = F(1, 2)
    assert table[0, 1][1] < F(27, 100) < table[half, 1][0]
    assert table[half, 0][1] < F(27, 100)
    assert table[0, F(1, 4)][1] < table[0, 1][0]
    assert F(29788, 10**5) < table[half, 1][0] <= table[half, 1][1] < F(29789, 10**5)
    assert F(16606, 10**5) < table[0, 1][0] <= table[0, 1][1] < F(16607, 10**5)


def pair_polynomial(n, rho):
    # Floating-point control only. Compare all coefficients, including the tails.
    r = rho**(1/n)
    poly = [1.]
    for j in range(n//2):
        u = r*cos((2*j+1)*pi/n)
        pair = [(1+r*r-2*u)/4, (1-r*r)/2, (1+r*r+2*u)/4]
        assert min(pair) > 0
        new = [0.]*(len(poly)+2)
        for k, a in enumerate(poly):
            for i, b in enumerate(pair):
                new[k+i] += a*b
        poly = new
    return sum(abs(x-comb(n, k)/2**n*(1+rho*(-1)**k)) for k, x in enumerate(poly))/2


def main():
    if not __debug__:
        raise RuntimeError("Checks require Python assertions")
    cases = cells = 0
    for n in range(4, 9):
        for m, rho, frac in product(range(1, n+1), [F(1, 2), F(3, 4)], [F(1, 4), F(9, 20)]):
            cells += count_test(n, m, rho, rho*frac)
            cases += 1
    print(f"count laws and finite lists: {cases} cases, {cells} cells")
    rng = Random(20261226)
    words = sum(clipped_test(m, rng) for m in range(1, 8) for _ in range(3))
    print(f"dense mixtures: {words} words, {7*3*16} joint events")
    thresholds()
    errors = [pair_polynomial(n, r) for n, r in
              product([2, 4, 8, 16, 32, 64, 128, 256], [.01, .25, .5, .9, .999])]
    assert max(errors) < 1e-12
    print(f"pair factorizations: {len(errors)} cases, max numerical TV {max(errors):.2g}")


if __name__ == "__main__":
    main()
