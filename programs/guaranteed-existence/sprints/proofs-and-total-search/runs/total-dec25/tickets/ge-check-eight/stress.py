"""Exact permutation checks followed by floating-point diagnostics only."""
from itertools import combinations_with_replacement, permutations
from math import exp, factorial, fsum, log1p, pi, sqrt


def switch(p, l, a, b):
    # Scale every entry by p*b, where R=a/b.
    V = [2*a*mask.bit_count() for mask in range(1 << p)]
    H = [[2*p*b*((x >> j) & 1)-V[x] for j in range(p)] for x in range(1 << p)]
    s = min(p, l-p)
    count = active = 0
    for bag in combinations_with_replacement(range(1 << p), l):
        total = second = 0
        # penalty[j] sums 2^(s - number of disagreements in first j pairs).
        penalty = [0]*(s+1)
        for order in permutations(bag):
            term = 1
            for i in range(p):
                term *= H[order[i]][i]
            for i in range(p, l):
                term *= V[order[i]]
            total += term
            second += term**2
            m = 1 << s
            penalty[0] += m
            for i in range(s):
                if (order[i] ^ order[p+i]) & (1 << i):
                    m //= 2
                penalty[i+1] += m
        assert penalty[0] == factorial(l) << s
        assert (total**2 << s) <= second*penalty[-1]
        for i in range(s):
            k = sum((row >> i) & 1 for row in bag)
            scale = 8*l*(l-1)
            assert scale*penalty[i+1] <= (scale-2*k*(l-k))*penalty[i]
        count += 1
        active += bool(total and penalty[0] != penalty[-1])
    print('swaps', p, l, a, b, 'multisets', count, 'nonzero with mismatch', active)


def collision(p, l, R, k):
    """Identical outside sets, k denied holes, pinned hole allowed.
    Each allowed slot equals H, each denied slot equals -V.
    """
    h = l-p
    delta = 2*R*((p-k)/p)-1
    V, H = 1+delta, 1-delta
    assert V > 0 and H > 0
    # Product of all hole slots and h-1 copies of V.
    common = (-1)**k * exp((h-1+2*k-p)*log1p(delta) + (p-k)*log1p(-delta**2))
    return common*(2*R/H+R*R*((h-1+k)/V-(p-k)/H)/p)


def density(u):
    # Fixed smooth truncation, with n taken to infinity first.
    W = 8
    rho = exp(-u*u/6)/sqrt(6*pi)
    x = max(0, abs(u)/W-1)
    c = 1-x**3*(10-15*x+6*x*x)
    cp = -30*x*x*(1-x)**2 * (1 if u >= 0 else -1)/W
    cpp = -60*x*(1-x)*(1-2*x)/W**2
    return (c*rho, (cp-u*c/3)*rho, (cpp-2*u*cp/3+(u*u/9-1/3)*c)*rho)


def repeated(t, steps):
    n, k = 2*t*t, t
    m = 2*n
    gamma = sqrt(2)/n**2.5
    vals = []
    for i in range(steps+1):
        u = 32*i/steps-16
        g, gp, gpp = density(u)
        r = (1-u/sqrt(m))/2
        z = collision(n, m, r, k)
        small = collision(n-2, m-1, (n-2)*r/(n-1), k-1)
        partial = (g+(gpp-u*gp)/2)*z
        correction = gamma*(m-2)*k*(n-1-k)*gp*small/2
        w = (1 if i in (0, steps) else 2 if i % 2 == 0 else 4)*32/(3*steps)
        vals.append((w*g*z, w*partial, w*correction, w*(partial+correction)))
    return tuple(map(fsum, zip(*vals, strict=True)))


def prices():
    # Expand I in powers of u at zero, independently of the empty-hole sums.
    from fractions import Fraction as Q
    from math import comb, isqrt

    tests = 0
    for n in tuple(range(3, 40))+(64, 100, 225):
        for m in sorted({n+1, 2*n, 3*n, *(2*n+k*isqrt(n) for k in (-2, -1, 1, 2))}):
            if m <= n:
                continue
            d = m-n
            def I(q):
                return sum(Q((-1)**j*comb(q, j)*2**(q-j), d+j) for j in range(q+1))
            C = n*comb(m, 2)*I(n-1)
            L = m*comb(n, 2)*I(n-2)
            beta = Q(comb(m-2, d-1), n*n*2**(m-2))
            cdf = Q(sum(comb(m-1, j) for j in range(n)), 2**(m-1))
            atom = Q(comb(m-2, n-1), 2**(m-2))
            assert C*beta == cdf*m/n
            assert L/C == Q(1, 2)-atom/(4*cdf)
            assert m*I(n)/C <= Q(4, n*(m-1))
            tests += 1
    print('exact prices', tests)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    prices()
    for case in ((2, 5, 1, 2), (3, 5, 3, 5), (3, 6, 1, 2)):
        switch(*case)
    print('numerical only: t, map, tilted, change, corrected, quadrature drift')
    for t in (32, 128, 512, 2048, 8192):
        a, b = repeated(t, 2048), repeated(t, 4096)
        print(t, *(f'{x:.8f}' for x in b),
              f'{max(abs(x-y) for x, y in zip(a, b, strict=True)):.2g}')
