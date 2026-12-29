"""A small support for each moving product, with caps connecting extra sheets."""
from math import factorial

from torus import TORUS, cycles, data, frame, inv, joined, mul, pairs, perm, power, trace
from blocks import conjugator, sample
from witness import transitive


def copies(K):
    return K if K % 2 else K+1


def bits(K):
    return (factorial(K)**(2*(copies(K)+1)+1)).bit_length()


def orders(K):
    for p in range(2, K+1):
        if any(p % i == 0 for i in range(2, p)):
            continue
        r = 4 if p == 2 else p
        while r <= (K-2 if p == 2 else K):
            yield r
            r *= p


def core(r):
    return r+2 if r % 2 == 0 else max(5, r)


def colors(r):
    """Align the first five or six letters for a uniform two-choice test."""
    d = core(r)
    a, b = sample(d, r)
    if any(len(c) == 4 for c in cycles(a)):
        swaps = [(i, i+1) for i in range(5, d, 2)]
        x = perm(d, (1, 2, 3, 4), *swaps)
        y = perm(d, (1, 4, 3, 2), *swaps)
    else:
        tail = [(i, i+1) for i in range(6, d, 2)]
        x = perm(d, (1, 2), (3, 4), *tail)
        y = perm(d, (1, 5), (3, 4), *tail)
    g = conjugator(a, x)
    z = frame(b, g)
    h = mul(x, z)
    assert power(h, r) == perm(d)
    assert all(frame(x, power(h, j)) != x for j in range(1, r))
    return x, y, z


def extend(g, k):
    assert len(g) <= k
    return g + tuple(range(len(g), k))


def extra(m, point):
    """Active longitude and five-factor with a new fixed letter in its orbit."""
    k = len(m)
    if m == inv(m):
        active = perm(k, (1, 2), (3, 4))
        u = perm(k, (1, 3, point))
    else:
        a, b, c, d = next(c for c in cycles(m) if len(c) == 4)
        active = perm(k, (a, b, c, d), (5, 6))
        u = perm(k, (b, c, point), (d, 5, 6))
    v = mul(inv(u), active)
    assert power(u, 3) == power(v, 5) == perm(k)
    return active, v


def caps(K, k, r):
    """Read copies from right to left, fixing the last meridian of the sum."""
    d = core(r)
    assert d <= k <= K
    m = inv(extend(colors(r)[0], k))
    more = [extra(m, j) for j in range(d+1, k+1)]
    if more:
        while len(more) % (2 if m == inv(m) else 4):
            more.append(more[0])
    table = list(data["factors"](m)) + more
    assert len(table) <= k
    table += [(perm(k), perm(k))]*(copies(K)-len(table))
    parts = []
    s = perm(k)
    for active, v in reversed(table):
        t = mul(power(v, -2), s)
        top = pairs(frame(m, t), frame(m, mul(v, t)), frame(m, s))
        result = trace(top, TORUS, first=4)
        assert result and result[3] == frame(active, s)
        parts.append((top, TORUS))
        s = t
    top, word = joined(reversed(parts))
    assert top[-2] == m and trace(top, word, first=len(top)-2)[3] == m
    return top, word


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    K = 12
    for r in orders(K):
        d = core(r)
        for k in range(d, K+1):
            top, word = caps(K, k, r)
            # The moving factor contains the entire alternating group on d.
            assert transitive(top + [perm(k, (1, 2, i)) for i in range(3, d+1)])
        print("order, core, last degree, copies:", r, d, K, copies(K))
