"""Finite controls for copies.md, layers.md and family.md. No circuit lower bound search."""
from itertools import product, combinations


def log2floor(n):
    return n.bit_length() - 1


def margin(n, c):
    L = log2floor(n)
    r = log2floor(L)
    return L, r, L - r - c


def ceiling(a, b):
    return (a + b - 1) // b


def budgets():
    widths = 0
    for n in list(range(128, 4097)) + [
            (1 << i) + offset for i in range(8, 481) for offset in (-1, 0, 1)]:
        for c in range(-2, 5):
            L, r, p = margin(n, c)
            K = 1 << p
            d = ceiling(n, K)
            assert ceiling(n, d) <= K and (d == 1 or ceiling(n, d-1) > K)
            assert 2**(r+c) <= d <= 2**(r+c+1)
            assert r + c == L - p and L + 1 == n.bit_length()
            widths += 1

    transfers = 0
    for c, other, k in product((0, 1, 3), (-1, 0, 2, 4), (0, 2, 4)):
        beta = max(1, 2+other-c, 1+other-c+k)
        b = 1 << beta
        for m in (256, 257, 511, 512, 1023, 1024):
            l, r, first = margin(m, other)
            for n in (m**b, m**b+1, (m+1)**b-1):
                L, R, p = margin(n, c)
                d = R+c-k
                assert p+d == L-k and R >= r+beta
                # Small m can precede the eventual inequality p >= F(m).
                if p < l+1:
                    continue
                for target in range(first, l+2):
                    T = 1 << (p-target)
                    assert 2*T*m <= n and T*(1 << target) == 1 << p
                    assert ((1 << p)-1)//T == (1 << target)-1
                    for source in range(target, l+2):
                        assert source-target <= d
                        assert T*((1 << source)-1)+1 <= 1 << (p+d)
                        transfers += 1
    return widths, transfers


def groups():
    """Check nonasymptotic data counts and both NOT charges."""
    starts = tails = 0
    for L in list(range(32, 1400)) + [
            (1 << j)+a for j in range(11, 15) for a in (-1, 0, 1)]:
        r = log2floor(L)
        K, n = 1 << (L-r), 1 << L
        assert L >= 5*r
        groups = {}
        for i in range(2, r+1):
            T = K >> (4*i)
            b = 1 << (3*i)
            D = L >> i
            m = b*D-1
            assert T * (1 << (4*i)) == K
            assert (4**i)*L <= 2*(m+1) <= 2*(4**i)*L
            assert 1 <= m <= L**3
            if D > 1:
                assert m <= 2*b*(D-1)
            groups[i] = (T*m, T*b, T*(b-1))
        assert 2*sum(z[0] for z in groups.values()) <= n
        assert 2*sum(z[1] for z in groups.values()) <= K
        starts += 1
        for c in range(1, r-1):
            j = max(2, c+2)
            assert 1 + sum(x[2] for i, x in groups.items() if i >= j) <= (K >> c)
            tails += 1
    return starts, tails


def increasing(values):
    return all(values[x] <= values[x | (1 << j)] for x in range(8) for j in range(3))


def spans():
    fs = [v for v in product(range(2), repeat=8) if increasing(v)]
    assert len(fs) == 20
    w = [i.bit_count() for i in range(8)]
    checked = long = 0
    for K in (1, 2, 3, 4):
        for rank in product(range(K), repeat=8):
            if not increasing(rank):
                continue
            for f in fs:
                score = [2*r+y for r, y in zip(rank, f)]
                assert increasing(score)
                for lo, top in combinations(range(5), 2):
                    region = [x for x in range(8) if lo <= w[x] < top]
                    marked = set()
                    for j in range(1, K):
                        a = max((w[x] for x in region if f[x] and rank[x] < j), default=-1)
                        b = min((w[y] for y in region if not f[y] and rank[y] >= j), default=4)
                        marked.update(range(b, a+1))
                    free = [v for v in range(lo, top) if v not in marked]
                    assert free == [v for v in range(lo, top) if all(
                        rank[x] >= rank[y] for x in region if f[x] and w[x] >= v
                        for y in region if not f[y] and w[y] <= v)]
                    if not free:
                        continue
                    step = (len(free)-1)//K
                    for i in range(K):
                        a, b = free[i*step], free[(i+1)*step]
                        assert (b-a+1)*K >= len(free)
                        if all((score[x] >= 2*i+1) == f[x] for x in region if a <= w[x] <= b):
                            break
                        assert all(rank[x] > i for x in region if w[x] >= b and f[x])
                    else:
                        raise AssertionError((f, rank, free))
                    checked += 1
                    long += step > 0
    return checked, long


def example(t):
    # Tuple order x, u, all A, all B, then Y. Y is omitted for t=1.
    core = 2*t+2
    n = core + t-1
    def bit(w):
        x, u = w[:2]
        p = u and all(w[2:t+2])
        q = u or any(w[t+2:core])
        z = t > 1 and all(w[core:])
        f = z or p or (x and q)
        cuts = (x or z or p, x, x and (z or q))
        assert cuts == tuple(2*x+f >= j for j in (1, 2, 3))
        return f
    values = {w: bit(w) for w in product((0, 1), repeat=n)}
    for i in range(n):
        assert any(not f and not w[i] and values[w[:i]+(1,)+w[i+1:]]
                   for w, f in values.items())
    for j in range(max(1, t-1)):
        pad = (1,)*j + (0,)*(t-1-j)
        layer = [w for w in values if w[core:] == pad and sum(w) == t+1+j]
        assert any(not w[0] and values[w] for w in layer)
        assert any(w[0] and not values[w] for w in layer)
        for i in range(core):
            assert any(not values[w[:i]+(0,)+w[i+1:]] and
                       any(not w[k] and not values[tuple(0 if l == i else 1 if l == k else a
                           for l, a in enumerate(w))] for k in range(core))
                       for w in layer if w[i] and values[w])
    return len(values)


if __name__ == "__main__":
    print("widths and transfers:", budgets())
    print("family totals and tails:", groups())
    print("nonempty span tests and positive spacing:", spans())
    print("example words for t=1..5:", [example(t) for t in range(1, 6)])
