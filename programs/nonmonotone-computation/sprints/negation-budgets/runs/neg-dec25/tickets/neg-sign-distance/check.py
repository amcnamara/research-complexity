"""Finite, deterministic checks of the formulas in price.md, matched.md and range.md."""

from functools import cache
from itertools import combinations, product
from math import comb


def subsets(n, r):
    return [sum(1 << i for i in a) for a in combinations(range(n), r)]


def volume(n, t):
    return sum(comb(n, i) for i in range(min(n, t) + 1))


@cache
def monotone(n):
    if n == 0:
        return ((0,), (1,))
    vals = monotone(n - 1)
    return tuple(a + b for a, b in product(vals, repeat=2) if below(a, b))


def below(a, b):
    return all(x <= y for x, y in zip(a, b))


def edges(n):
    return [(x, x | (1 << i)) for i in range(n) for x in range(1 << n)
            if not x & (1 << i)]


def lists(f):
    n = len(f).bit_length() - 1
    lo = {z for z, bit in enumerate(f) if bit}
    hi = set(range(len(f))) - lo
    for x, y in edges(n):
        if f[x]:
            lo.discard(y)
        if not f[y]:
            hi.discard(x)
    return lo, hi


def height(g, h):
    n = len(g).bit_length() - 1
    best = [0] * (1 << n)
    for x in range(1 << n):
        if g[x] == h[x]:
            continue
        best[x] = 1 + max((best[x ^ (1 << i)] for i in range(n) if x & (1 << i)),
                          default=0)
    return max(best)


def price(g):
    n = len(g).bit_length() - 1
    return min((1 + min(map(len, lists(h)))) * volume(n, height(g, h))
               for h in monotone(n))


@cache
def cover(n, p, r):
    """Direct finite covering number, only used for n <= 5."""
    need = subsets(n, r)
    blocks = [sum(1 << i for i, x in enumerate(need) if x & b == x)
              for b in subsets(n, p)]
    for size in range(1, len(blocks) + 1):
        for family in combinations(blocks, size):
            union = 0
            for block in family:
                union |= block
            if union == (1 << len(need)) - 1:
                return size
    raise AssertionError("missing cover")


def check_prices():
    count = 0
    for n in range(1, 6):
        for k in range(1, n + 1):
            d = min(k, n-k+1)
            candidates = [volume(n, d)]
            for t in range(d):
                a = cover(n, n-k+t, n-k-t)
                b = cover(n, k-1+t, k-1-t)
                candidates.append(volume(n, t) * (1 + min(a, b)))
            g = tuple(int(z.bit_count() >= k) for z in range(1 << n))
            assert min(candidates) == price(g)
            count += len(monotone(n))
    # A finite case where the union bound alone strictly improves H=G.
    n, k, t = 60, 30, 6
    num, den = comb(n, k-t), comb(k+t, k-t)
    upper = volume(n, t) * (1 + ((n+1)*num + den-1)//den)
    bare = 1 + comb(n, k-1)
    assert upper < bare
    print("threshold representative comparisons", count, "height-six upper", upper,
          "unchanged price", bare)


def agreement(c, h, n, t):
    """The forced layers at every center with enough spare coordinates."""
    for z in range(1, 1 << n):
        if t < z.bit_count() <= n-t:
            assert c[z] == h[z]


def check_sections():
    count = 0
    # Each of two core words along one padding fiber, conditioned on the OR.
    for n in range(1, 6):
        for val in (0, 1):
            c = (0,) + (val,) * ((1 << n) - 1)
            for h in monotone(n):
                agreement(c, h, n, height(c, h))
                count += 1
    # Independent check of both cardinality inequalities on all four-bit guards.
    for h in monotone(4):
        u, v = lists(h)
        for mask in range(4):
            f = h[4*mask:4*mask+4]
            a, b = lists(f)
            assert len(a) <= len(u) and len(b) <= len(v)
    print("padding fibers", count, "two-bit sections", 4*len(monotone(4)))


def change(g, a, b, n, t, insertion):
    full = (1 << n) - 1

    def dual(z):
        return not g[full ^ z]

    @cache
    def evaluate(x, mask):
        w = x | mask if insertion else x & ~mask
        value = a[w] if insertion else b[w]
        if mask.bit_count() == t:
            return value
        z = 0
        for i in range(n):
            bit = 1 << i
            child = (not insertion) if mask & bit else evaluate(x, mask | bit)
            if child:
                z |= bit
        return (value or dual(z)) if insertion else (value and dual(z))

    return [evaluate(x, 0) for x in range(1 << n)]


def check_repairs():
    n = 3
    tables = monotone(n)
    dom = range(1 << n)
    pairs = [(a, b) for a, b in product(tables, repeat=2) if below(a, b)]
    allowed = set(tables)
    repairs = controls = 0
    for g in tables:
        factors = [(lists(s)[0], lists(t)[1]) for s, t in product(tables, repeat=2)
                   if tuple(x & y for x, y in zip(s, t)) == g]
        for a, b in pairs:
            f = tuple(a[x] if g[x] else b[x] for x in dom)
            if f not in allowed:
                continue
            for u, v in factors:
                ans = tuple(a[x] or any(b[x & y] for y in v)
                            or (b[x] and all(a[x | y] for y in u)) for x in dom)
                assert ans == f
                controls += 1
            for h in tables:
                t = height(g, h)
                ins = change(g, a, b, n, t, True)
                erase = change(g, a, b, n, t, False)
                low = [a[x] or (b[x] and ins[x]) for x in dom]
                high = [b[x] and (a[x] or erase[x]) for x in dom]
                assert below(low, f) and below(f, high)
                u, v = lists(h)
                for x in dom:
                    assert (low[x] if h[x] else high[x]) == f[x]
                    assert (low[x] or any(high[x & y] for y in v)) == f[x]
                    assert (high[x] and all(low[x | y] for y in u)) == f[x]
                repairs += 1
    print("mixed decompositions", controls, "full-cube repairs", repairs)


def essential(f):
    n = len(f).bit_length()-1
    return all(any(f[x] != f[x | (1 << i)] for x in range(1 << n)) for i in range(n))


def check_extensions():
    count = 0
    for a, b, g in product(monotone(3), repeat=3):
        if not below(a, b) or not essential(g):
            continue
        h = tuple(a[x] if g[x] else b[x] for x in range(8))
        if h not in monotone(3) or not h[-1] or h[0]:
            continue
        for aux in monotone(2):
            if not essential(aux):
                continue
            f, c = [], []
            for word in range(128):
                x, z = word & 7, word >> 3
                p = bool(z & 3) and aux[z >> 2]
                e = z & 1
                c.append(g[x] and p)
                answer = (p and (a[x] or (b[x] and not c[-1]))) or (e and x != 0)
                assert answer == ((p and h[x]) or (e and x != 0))
                f.append(answer)
            assert tuple(f[112:120]) == h  # z = 1110
            for table in (c, f):
                assert essential(table)
                assert all(table[x] <= table[y] for x, y in edges(7))
            count += 1
    print("essential extensions", count, "words", count*128)


def conjunction(*guards):
    size = u = v = 0
    for length, a, b in guards:
        u = u*a if size else a
        v += b
        size += length
    return size, u, v


def dual(guard):
    size, u, v = guard
    return size, v, u


def digits(b, base):
    coeffs = []
    while b:
        b, digit = divmod(b, base)
        coeffs.append(digit)
    return coeffs[::-1]


def encode(b, base=2):
    lead, *tail = digits(b, base)
    guard = (lead, 1, lead)
    for digit in tail:
        guard = dual(conjunction(dual(guard), (base, base, 1)))
        if digit:
            guard = conjunction(guard, (digit, 1, digit))
    assert guard[1:] == (1 + len(tail), b)
    return guard


def check_digits():
    for b in range(1, 16):
        width, u, v = encode(b)

        def circuit(x):
            val = x & 1
            x >>= 1
            for bit in digits(b, 2)[1:]:
                val |= (x & 3) == 3
                x >>= 2
                if bit:
                    val &= x & 1
                    x >>= 1
            assert x == 0
            return val

        f = tuple(circuit(x) for x in range(1 << width))
        assert essential(f)
        assert tuple(map(len, lists(f))) == (u, v) == (b.bit_length(), b)
        assert tuple(map(len, lists(tuple(1-i for i in f[::-1])))) == (v, u)
    for f in [tuple(x.bit_count() >= 2 for x in range(8)),
              tuple(bool(x & (x >> 1)) for x in range(16))]:
        assert tuple(map(len, lists(f))) == (3, 3) and essential(f)
    print("binary guards and duals", 30, "fillers", 2)


def check_matching():
    count = 0
    for m in range(1, 13):
        n = 100*(m+8)
        for k in range(1, m+1):
            u, v = comb(m, k), comb(m, k-1)
            j, r = u.bit_length(), v.bit_length()
            hard = conjunction((m, u, v), (r, r, 1), (j-1, 1, j-1))
            easy = conjunction(encode(v), dual(encode(u)))
            p = abs(hard[0]-easy[0])
            hard, easy = (conjunction(f, *[(3 + int(f[0] < g[0]), 3, 3)]*p)
                          for f, g in [(hard, easy), (easy, hard)])
            assert hard == easy and hard[0] <= 24*m
            assert hard[1:] == (3**p*r*u, v+j+3*p)
            for q in (2**(m+6), 2**(m+6)+1, 2**(m+8)-1, 2**(m+8)):
                d = (q-1).bit_length()
                b = q-1-hard[2]-d
                assert 1 <= b < 2**d
                aux = conjunction(encode(b), (2*d, 2**d, d))
                left = n-hard[0]-aux[0]
                assert left >= 2*(n-left)+4
                last = (left, left, 1)
                guard = conjunction(hard, aux, last)
                assert guard == conjunction(easy, aux, last)
                assert guard[0] == n and min(guard[1:]) == q
                count += 1
    print("matched core and price ledgers", count)


def check_range():
    count = 0
    for n in (1_000_000, 2_000_000, 5_000_000):
        for q in (8, n//10, n, n+1, n+2, n**2, 1 << (n//10000)):
            w = 1
            while volume(n, w) < q:
                w += 1
            g, base = 4*w, n//(64*w)
            b = q-1-g
            assert 1 <= b < q <= volume(n, w) < base**g
            s = encode(b, base)
            assert s[0] < 2*g*base and s[1] <= g
            t = (g*base, base**g, g)
            left = n-s[0]-t[0]
            assert left >= 2*(n-left)+4
            guard = conjunction(s, t, (left, left, 1))
            assert guard[0] == n and min(guard[1:]) == q
            assert 3+s[1]+g <= 8*w+3
            if q >= n//10:
                core = n//10
                aux = encode(q-1-core//2)
                pad = n-core-aux[0]
                assert pad >= 2*(n-pad)+4
                hard = conjunction((core, 1 << (core//2), core//2), aux, (pad, pad, 1))
                assert hard[0] == n and min(hard[1:]) == q
            count += 1
    print("inverse-volume ledgers", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    check_prices()
    check_sections()
    check_repairs()
    check_extensions()
    check_digits()
    check_matching()
    check_range()
