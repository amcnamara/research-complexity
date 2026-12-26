"""Exact finite tests of the conditional character filter. No dependencies."""
from fractions import Fraction as F
from itertools import product


def mult(a, b, q):
    # Polynomial basis. The small tests only use GF(4) and GF(8).
    poly = {4: 0b111, 8: 0b1011}[q]
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & q:
            a ^= poly
    return out


def line(a, b, q):
    # Two anchors, 0 and 1.
    return [a ^ mult(u, a ^ b, q) for u in range(q)]


def encode(bits, q, r):
    assert len(bits) == 2**r
    values = dict(zip(product(range(2), repeat=r), bits))
    for _ in range(r):
        nxt = {}
        for idx in values:
            if not idx[0]:
                prev = idx[1:]
                coded = line(values[0, *prev], values[1, *prev], q)
                for u, val in enumerate(coded):
                    nxt[*prev, u] = val
        values = nxt
    words = list(values.values())
    assert len(words) == q**r
    return [1-((h & z).bit_count() % 2) for z in words for h in range(q)]


def transform(q, r):
    size = 2**r
    basis = [encode([int(i == j) for i in range(size)], q, r) for j in range(size)]
    return [sum((1-v) << j for j, v in enumerate(col)) for col in zip(*basis)]


def parity(word, mask):
    return (word & mask).bit_count() % 2


def checks(q, r):
    for u, v in product(range(q), repeat=2):
        assert sum(x != 0 for x in line(u, v, q)) >= (q-1)*bool(u or v)
    masks = transform(q, r)
    assert F(q-1, q)**r >= F(1, 2)
    seen = 0
    for word in range(1 << (2**r)):
        bits = [(word >> j) & 1 for j in range(2**r)]
        y = encode(bits, q, r)
        assert y == [1-parity(word, m) for m in masks]
        assert all((1-u) <= sum(bits) for u in y)
        if word:
            assert 4*sum(y) <= 3*len(y)
        else:
            assert all(y)
        seen += len(y)
    print("linear mask checks", q, r, seen)
    return masks


def steps(y, k):
    # Lazy cycle of fixed size for this control. With N vertices its
    # eigenvalues are cos^2(pi j/N), so lambda^2 <= 1-1/N^2.
    n = len(y)
    beta = F(3, 4)
    lam2 = 1-F(1, n*n)
    rho = lam2+(1-lam2)*beta
    avg = lambda v: sum(v)*F(1, n)
    norm = lambda v: avg([z*z for z in v])
    v = [F(1)]*n
    m = avg(y)
    total = 0
    for t in range(k):
        f = [a*b for a, b in zip(v, y)]
        u = [(2*f[i]+f[i-1]+f[(i+1) % n])/4 for i in range(n)]
        d = norm([a-b for a, b in zip(f, v)])
        assert norm(v) == norm(f)+d
        gram = m*norm(f)-avg(f)**2
        if t == 1:
            assert gram == sum((y[i]*f[j]-y[j]*f[i])**2
                               for i, j in product(range(n), repeat=2))/(2*n*n)
        gap = lam2*norm(f)+(1-lam2)*avg(f)**2-norm(u)
        assert gram >= 0 and gap >= 0
        loss = rho*d+(1-lam2)*((beta-m)*norm(f)+gram)+gap
        assert loss == rho*norm(v)-norm(u)
        if m < 1:
            assert loss >= 0
        total = rho*total+loss
        v = u
    z = avg(v)
    assert total+norm(v)-z**2 == rho**k-z**2
    if m < 1:
        assert z**2 <= rho**k
    else:
        assert z == 1
    assert (1-z)**2 <= k*(1-m)
    return z


def paths(word, masks, k):
    # Rebuild the acceptance probability by literal expansion of the walks.
    n = len(masks)
    ok = 0
    for start in range(n):
        for walk in product((-1, 0, 0, 1), repeat=k):
            i = start
            for delta in walk:
                i = (i+delta) % n
                if parity(word, masks[i]):
                    break
            else:
                ok += 1
    return F(ok, n*4**k)


def main():
    masks = checks(4, 2)
    checks(8, 3)
    for word in range(16):
        y = [1-parity(word, mask) for mask in masks]
        assert steps(y, 4) == paths(word, masks, 4)
    print("walk decisions", 16*len(masks)*4**4)


if __name__ == "__main__":
    main()
