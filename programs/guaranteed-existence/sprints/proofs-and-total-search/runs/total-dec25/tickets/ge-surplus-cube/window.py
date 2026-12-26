"""Finite Gaussian diagnostics for identical outside sets. No interval claims."""

from math import erf, exp, fsum, log, log1p, pi, sqrt


def tail(n, m, r):
    """Sum Bin(m, 1-r) probabilities relative to its atom at n."""
    def walk(direction):
        weight, k = 1.0, n
        while 0 <= k+direction <= m:
            if direction == -1:
                weight *= k*r/((m-k+1)*(1-r))
            else:
                weight *= (m-k)*(1-r)/((k+1)*r)
            k += direction
            yield weight
            if weight < 1e-24:
                break

    left = 1+fsum(walk(-1))
    return left/(left+fsum(walk(1)))


def density(u, width, a):
    normal = exp(-u*u/6)/sqrt(6*pi)
    t = max(0.0, abs(u)/width-1)
    h = 1-10*t**3+15*t**4-6*t**5
    dh = -30*t*t*(1-t)**2*(1 if u >= 0 else -1)/width
    ddh = -60*t*(1-t)*(1-2*t)/width**2
    g = h*normal
    gp = (dh-u*h/3)*normal
    gpp = (ddh-2*u*dh/3+(u*u/9-1/3)*h)*normal
    return g, gp, a*gp+(gpp-u*gp)/2


def diagonal(p, l, k, deny_pin, R):
    """Return U and Z with full signs when every outside set denies k holes."""
    assert 0 <= k <= p and (not deny_pin or k)
    h = l-p
    V = 2*R*(1-k/p)
    b = V-1
    assert abs(b) < 1
    U = (-1)**k*exp(fsum([(h+k)*log1p(b), (p-k)*log1p(-b)]))
    D = U/(V*V)
    positive = U/(V*(2-V))
    avg = ((p-k)*positive-k*D)/p
    Z = 2*R*(-D if deny_pin else positive)+R*R*((h-1)/p*D-avg)
    return U, Z


def sample(n, m, width, steps):
    r0, slope = n/m, n/m**1.5
    a = (2*n-m)/sqrt(2*n)
    gamma = sqrt(2)/n**2.5
    k = round(sqrt(n/2))
    # Choose a clique of allowed holes excluding the pin for (15).
    q = n//2
    assert q <= n-k-1
    theta = q*(q-1)/(n*(n-1))
    chunks = []
    for i in range(steps+1):
        u = 2*width*(2*i/steps-1)
        weight = (1 if i in (0, steps) else 2+2*(i % 2))*(4*width)/(3*steps)
        g, gp, dw = density(u, width, a)
        r = r0-u*slope
        rs = r*(n-2)/(n-1)
        F = (1+erf((2*a-u)/sqrt(2)))/2
        U = diagonal(n-2, m-1, k, False, rs)[0]
        qvalue = g*gamma*(n-2)*(m-1)*(m-2)*slope/(4*r)*U
        values = [(g+dw)*tail(n, m, r), 1.5*g*F, qvalue,
                  (g+dw)*diagonal(n, m, 0, False, r)[1]]
        for denied in (False, True):
            Z = diagonal(n, m, k, denied, r)[1]
            Zs = diagonal(n-2, m-1, k-1, denied, rs)[1]
            count = (m-2)*(k-denied)
            adjust = gp*gamma*count*(n-k-(not denied))*Zs/2
            split = gp*gamma*count*q*(q-1)*Zs/(2*n)
            values.extend([g*Z, dw*Z, dw*Z+adjust, theta*dw*Z+split])
        chunks.append(tuple(v*weight for v in values))
    return tuple(map(fsum, zip(*chunks)))


def check(n, m, width):
    low = sample(n, m, width, 256)
    high = sample(n, m, width, 512)
    drift = max(abs(a-b) for a, b in zip(low, high))
    assert drift < 2e-6
    mass, predicted, row, bare = high[:4]
    map_test = max(abs(high[i]) for i in (4, 8))
    tilt = max(abs(high[i]) for i in (5, 9))
    residual = max(abs(high[i]) for i in (6, 10))
    weighted = max(abs(high[i]) for i in (7, 11))
    print(f"n={n} m={m} W={width:.3f} mass={mass:.6f} limit_test={predicted:.6f} "
          f"row={abs(row):.6f} bare={bare:.6f} map={map_test:.6f} "
          f"tilt={tilt:.6f} residual={residual:.6f} weighted={weighted:.6f} drift={drift:.2g}")


if __name__ == "__main__":
    for n in (1024, 16384, 262144):
        check(n, 2*n, sqrt(log(log(n))))
        for shift in (-1, 0, 1):
            check(n, 2*n+shift*int(sqrt(n)), 6)
