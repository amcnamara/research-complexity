"""Floating point diagnostics at the critical window. No interval certification."""

from math import exp, floor, fsum, log, log1p, sqrt


def binomial(n, m, q):
    """Probability of at most n successes. Sum relative to a mode."""
    k = floor((m+1)*q)
    odds = q/(1-q)
    top = bottom = 0.0
    value = 1.0
    for i in range(k, -1, -1):
        if i <= n:
            bottom += value
        else:
            top += value
        value *= i/((m-i+1)*odds)
        if value < 1e-30:
            break
    value = 1.0
    for i in range(k+1, m+1):
        value *= odds*(m-i+1)/i
        if i <= n:
            bottom += value
        else:
            top += value
        if value < 1e-30:
            break
    return bottom/(bottom+top)


def common(n, d, k, r):
    """Absolute mass in beta units up to the common sign (-1)^(n-k).
    All outside sets are equal, size k and contain the pinned hole."""
    p = k/n
    V = 2*p*r
    b = V-1
    assert abs(b) < 1
    D = exp(fsum([(n-k+d-2)*log1p(b), k*log1p(-b)]))
    B = V/(2-V)
    return D*(2*r*B+r*r*((d-1)/n-p*B+(1-p)))


def integrate(n, d, steps):
    m = n+d
    r0 = n/m
    width = sqrt(log(log(n)))
    k = min(m//2, n)
    values = []
    for i in range(steps+1):
        u = width*(2*i/steps-1)
        r = r0-u*sqrt(r0**3/n)
        weight = (1 if i in (0, steps) else 2+2*(i % 2))*exp(-u*u/6)
        values.append((weight, weight*binomial(n, m, 1-r), weight*common(n, d, k, r)))
    z, mass, column = map(fsum, zip(*values))
    return mass/z, column/z


if __name__ == "__main__":
    for n in (1024, 16384, 262144):
        for step in (-1, 0, 1):
            d = n+step*int(sqrt(n))
            r0 = n/(n+d)
            reference = binomial(n-1, n+d-1, 0.5)
            small = integrate(n, d, 64)
            large = integrate(n, d, 128)
            change = max(abs(a-b) for a, b in zip(large, small))
            assert change < 1e-6
            print(f"n={n} d={d} F'={reference:.6f} mass={large[0]:.6f} "
                  f"common/(r0 beta)={large[1]/r0:.6f} grid change={change:.3g}")
