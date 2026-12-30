"""Exact conditional probabilities and sums. Python 3, no external packages."""
from fractions import Fraction as F
from itertools import product

BITS = (-1, 1)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def check_array(m):
    words = tuple(product(BITS, repeat=m))
    pairs = tuple(product(words, repeat=2))
    # Includes zero prefixes and widely separated components.
    def column(x, y):
        return tuple(0 if x[:1] == y[:1] == (1,) else
                     (1+sum((i+1)*(u > 0) for i, u in enumerate(x+y)))**(j+1)
                     * 2**(29*j) * (x[j] == y[-j-1]) for j in range(m))

    g = {c: column(*c) for c in pairs}
    values = {c: ([F(0)]*m, F(0)) for c in pairs}
    J = signal = norm = F(0)
    zeros = blocks = 0
    for a, b in product(range(m), repeat=2):
        groups = {}
        for x, y in pairs:
            groups.setdefault((x[:a], y[:b]), []).append((x, y))
        for group in groups.values():
            blocks += 1
            P = sum(dot(g[c], g[c]) for c in group)
            D = tuple(sum(g[x, y][j]*x[a]*y[b] for x, y in group) for j in range(m))
            if not P:
                assert not any(D)
                zeros += 1
                continue
            h = tuple(F(d, P) for d in D)
            J += F(dot(D, D), P)
            for x, y in group:
                f, w = values[x, y]
                for j in range(m):
                    f[j] += x[a]*y[b]*h[j]
                values[x, y] = f, w+dot(h, h)
            # One deterministic nonnegative multiplier on every target mask.
            z = {u: 1 + (sum((j+1)*u[j] for j in range(m)) + a-b)**2 for u in words}
            second = sum(t*t for t in z.values())
            signed = sum(z[u]*g[x, y][j]*(2*int(x[a] == y[b] == u[j])-1)
                         for u in words for x, y in group for j in range(m))
            assert max(0, signed)**2 <= len(words)*second*dot(D, D)
    for c, (f, w) in values.items():
        signal += dot(g[c], f)
        norm += dot(g[c], g[c])*w
        assert dot(f, f) <= m*m*w
    assert J == signal == norm > 0
    print(f"m={m} prefix cells={blocks} zero cells={zeros} pairing identities OK")


def direct(k):
    h = 2**k
    m = h*k
    def g(x):
        for l in range(h):
            if min(x[l*k:(l+1)*k]) == 1:
                return F(1, (2*h)**l)
        return F(0)
    values = {x: g(x) for x in product(BITS, repeat=m)}
    total = F(0)
    for t in range(m):
        cells = {}
        for x, f in values.items():
            p, d = cells.get(x[:t], (0, 0))
            cells[x[:t]] = p+f*f, d+x[t]*f
        total += sum(d*d/p for p, d in cells.values() if p)
    return total/len(values)


def first_run(k):
    # Work backwards. Moments of the first successful later block are
    # normalized to the value if the current block succeeds.
    h = 2**k
    q = F(1, h)
    b = 2*h
    mean = square = J = F(0)
    for l in reversed(range(h)):
        assert 0 <= mean <= F(1, b) and square <= F(1, b*b)
        for t in range(k):
            s = q*2**t
            d = s*(1-mean)
            p = s+(1-s)*square
            assert d*d >= p*s/8
            J += (1-q)**l * F(1, 2**t) * d*d/p
        mean = (q+(1-q)*mean)/b
        square = (q+(1-q)*square)/b**2
    if k <= 2:
        assert J == direct(k)
    assert J >= F(k, 16)
    print(f"k={k} m={h*k} tensor J={float(J*J):.5f} J/k^2={float(J*J/k**2):.5f}")


if __name__ == "__main__":
    for m in (2, 3, 4):
        check_array(m)
    for k in range(1, 6):
        first_run(k)
