"""Exact half-binomial prices and floating point stress tests of the transfer."""

from fractions import Fraction as F
from functools import cache
from math import ceil, comb, erf, exp, fsum, lgamma, log, pi, prod, sqrt
from pathlib import Path
from runpy import run_path


@cache
def tail_num(m, s):
    return sum(comb(m-1, j) for j in range(s))


@cache
def C(m, s):
    d = m-s
    integral = sum(F(comb(s-1, j), d*comb(d+j, j)) for j in range(s))
    c = s*comb(m, 2)*integral
    assert c == F(m*s*tail_num(m, s), 2*comb(m-2, s-1))
    return c


def exact():
    checked = 0
    for n in range(4, 73):
        for k in range(2, n//2+1):
            m = 2*n-k
            for q in range(1, k//2+1):
                p = n-q
                factor = F(p*tail_num(m, p), n*tail_num(m, n))
                ratio = factor * prod(F(n-k+i, n-1-i) for i in range(q))
                assert ratio == C(m, p)/C(m, n) <= 1
                assert tail_num(m, p) >= 2**(m-2)
                checked += 1
    print(f"exact ratio checks={checked}")


# Reuse the diagonal permanent, binomial sum and compact density routines of
# ge-surplus-cube, with different masks and parameters from that script.
base = run_path(str(Path(__file__).resolve().parents[1] / "ge-surplus-cube" / "window.py"))
diagonal, density, tail = (base[k] for k in ("diagonal", "density", "tail"))


def diagonal_error(n, b, steps):
    m = 2*n-b
    s = round(b/2+sqrt(n/2))
    a = b/sqrt(2*n)
    gamma = sqrt(2)/n**2.5
    width = 6
    out = []
    for i in range(steps+1):
        u = 2*width*(2*i/steps-1)
        quadrature = (1 if i in (0, steps) else 2+2*(i % 2))*4*width/(3*steps)
        _, gp, delta = density(u, width, a)
        r = n/m - n*u/m**1.5
        rs = r*(n-2)/(n-1)
        values = []
        for pin in (0, 1):
            Z = diagonal(n, m, s, pin, r)[1]
            Zs = diagonal(n-2, m-1, s-1, pin, rs)[1]
            pairs = (s-pin)*(n-s-1+pin)
            tilt = delta*Z
            adjusted = tilt+gamma*(m-2)*gp*pairs*Zs/2
            values.extend([tilt, adjusted])
        out.append([val*quadrature for val in values])
    vals = list(map(fsum, zip(*out)))
    return max(map(abs, vals[::2])), max(map(abs, vals[1::2]))


def log_price(m, p):
    atom = lgamma(m-1)-lgamma(p)-lgamma(m-p)-(m-2)*log(2)
    return log(m*p)+log(tail(p-1, m-1, .5))-atom


def diagnostic(n):
    # B=1 illustrates only the binomial price ratios in (18). It is not
    # inferred to dominate the external plain lower bound at these sizes.
    k = int(sqrt(n*log(n)))
    q = ceil(sqrt(k*(log(n)+k*k/n)))
    m = 2*n-k
    assert 0 < 2*q < k
    c = log_price(m, n)
    predicted = log(sqrt(pi)*(1+erf(k/(2*sqrt(n))))) + 2.5*log(n)+k*k/(4*n)
    delta = log_price(m, n-q)-c
    assert delta <= 0
    b = int(n**(2/3))
    b += int((b+1)**3 <= n*n)
    assert b**3 <= n*n < (b+1)**3
    small = diagonal_error(n, b, 256)
    large = diagonal_error(n, b, 512)
    drift = max(abs(x-y) for x, y in zip(small, large))
    assert drift < 2e-5
    print(f"n={n} k={k} q={q} log price error={c-predicted:.6f} "
          f"removed log ratio={delta:.6f} b={b} tilt={large[0]:.6f} "
          f"residual={large[1]:.6f} drift={drift:.3g}")


if __name__ == "__main__":
    exact()
    for n in (4096, 65536, 1048576, 16777216):
        diagnostic(n)
