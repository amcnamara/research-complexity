"""Independent whole-law and local normalizer tests for the four-state tilt."""
from math import ceil, comb, exp, fsum, log, log1p, sqrt


def interpolation(a, k, t):
    """Pascal recurrence at negative as well as positive arguments."""
    acc = term = (-1)**a
    for i in range(1, k+1):
        num = term*(-2)*(t-a-i+1)
        assert num % i == 0
        term = num // i
        acc += term
    return (1-acc)//2


def residue():
    size = 0
    for n in range(2, 32):
        for a in range(n):
            for k in range(1, n-a+1):
                vals = [interpolation(a, k, t) for t in range(n+1)]
                assert all((v-t) % 2 == 0 for t, v in enumerate(vals))
                assert all(vals[t] == t % 2 for t in range(a, a+k+1))
                # Forward differences recover the square's multilinear
                # coefficients, independently of convolution on subset pairs.
                col = [v*v for v in vals]
                norm = 0
                for j in range(n+1):
                    norm += comb(n, j)*abs(col[0])
                    assert j <= 2*k or col[0] == 0
                    col = [y-x for x, y in zip(col, col[1:])]
                assert norm <= ((k+1)*2**k*comb(3*n, k))**2
                size += 1
    return size


def profile(n, eps):
    radius = ceil(sqrt(n/2*log(12/eps)))
    a = max(0, ceil(n/4-radius))
    k = min(n, n//4+radius)-a
    rows = []
    for t in range(n+1):
        H = interpolation(a, k, t)
        mu = comb(n, t)*3**(n-t)/4**n
        p = mu * 3**(-(t % 2))
        gap = (H*H - t % 2)*log(3)
        assert gap >= 0
        rows.append((p, p*exp(-gap), gap))
    A, B = [fsum(row[j] for row in rows) for j in range(2)]
    assert abs(A-(2+2**(-n))/3) < 1e-14
    # Keep log ratios even where exp(-gap) rounds to zero.
    tv = fsum(abs(p/A - q/B) for p, q, _ in rows)/2
    rev = log(A/B) - fsum(q*h for _, q, h in rows)/B
    fwd = log(B/A) + fsum(p*h for p, _, h in rows)/A
    assert tv <= 1-B/A+1e-14 <= eps
    assert rev <= log(A/B)+1e-14 <= eps
    assert fwd+rev <= tv * max(h for _, _, h in rows) + 1e-12
    return tv, rev, fwd


def local(h, sign):
    # Rescaled K for a visible finite residual in floating point.
    K = 2*(h+1)
    f = [0.0]*(2**h-1)+[sign*log(3)]
    g = f[:]
    for _ in range(10):
        err = [fsum(log1p(exp(-abs(K+g[v]-3*K*(x^v).bit_count())))
                    for v in range(2**h)) for x in range(2**h)]
        residual = max(abs(a+b-c) for a, b, c in zip(g, err, f))
        g = [c-b for c, b in zip(f, err)]
        assert max(map(abs, g)) < 3
    assert residual < 1e-13
    return residual


if __name__ == "__main__":
    print("integer windows", residue())
    print("local log residual", max(local(h, sig) for h in range(2, 9) for sig in (-1, 1)))
    for n in (8, 24, 64, 128, 256):
        print(n, "TV, reverse KL, forward KL", profile(n, 1/32))
