"""Two-name tables, subcubes of blue heads, and the two simultaneous queries."""
from collections import Counter
from itertools import product
from random import Random


def bit(x, i):
    return x >> i & 1


def gathers(records, x):
    return tuple((bit(x, a), bit(x, b)) for a, b, _ in records)


def apply(records, replies):
    return sum(bit(t, a + 2*b) << i for i, ((_, _, t), (a, b))
               in enumerate(zip(records, replies, strict=True)))


def run(records, x):
    return apply(records, gathers(records, x))


def mark(replies):
    return sum((a | b) << i for i, (a, b) in enumerate(replies))


def failures(s, p, x):
    v = run(p, x)
    return (1 - bit(v, 0)) | ((run(s, v) ^ x) << 1)


def supports(s, p):
    yield p[0][:2]
    for i, (a, b, _) in enumerate(s):
        yield (i,) + p[a][:2] + p[b][:2]


def mask(x, r, k):
    selector = x >> 1 & ((1 << r)-1)
    return ((1 << k)-1) << (1+r+k*selector)


def coarse(s, p, high, low):
    # Outer bank order is (P inputs, S inputs). No old values are given free.
    q = mark(gathers(p, low))
    a = run(p, high) & ~q
    blocked = (1 - bit(q, 0)) | (~(low | mark(gathers(s, q))) << 1)
    bad = ((1 - bit(a, 0)) | ((run(s, a) ^ high) << 1)) & blocked
    return bad, (high, a), (low, q)


def blocks(s, p, r, k):
    m = len(s)
    assert 1 + r + k*(1 << r) <= m
    rows = {}
    for x in range(0, 1 << m, 2):
        u = mask(x, r, k)
        rows.setdefault(x & ~u, []).append(x)
    assert len(rows) == 1 << (m-k-1)
    return rows


def verify(s, p, r, k, stats):
    support = list(supports(s, p))
    charges = {}
    for base, words in blocks(s, p, r, k).items():
        assert len(words) == 1 << k
        low = mask(base, r, k)
        veto, (h, a), (u, q) = coarse(s, p, base, low)
        insensitive = sum(int(all(not bit(low, j) for j in js)) << i
                          for i, js in enumerate(support))
        for x in words:
            b = failures(s, p, x)
            assert b & insensitive == veto
            assert h == x & ~u and a == run(p, x) & ~q
            stats['points'] += 1
            if veto:
                assert b
                stats['fast'] += 1
            elif b:
                first = (b & -b).bit_length()-1
                js = support[first]
                token = tuple((j, bit(x, j)) for j in js if 1 <= j <= r)
                pos = next(i for i, j in enumerate(js) if bit(low, j))
                other = x & ~(((1 << r)-1) << 1)
                key = other, token, pos
                assert key not in charges
                charges[key] = x
                stats['slow miss'] += 1
            else:
                stats['hit'] += 1


def sample(m, rng):
    def new():
        a, b = sorted(rng.sample(range(m), 2))
        return (a, b, rng.randrange(16))
    y = rng.randrange(1, 1 << m)
    s, p = [], []
    for i in range(m):
        a, b, t = new()
        s.append((a, b, (t & ~1) | bit(y, i)))
        a, b, t = new()
        p.append((a, b, t & ~1 & ~(1 << (bit(y, a) + 2*bit(y, b)))))
    return s, p


def cases():
    for aa, bb, cc, dd in product(range(16), repeat=4):
        s, p = [(0, 1, aa), (0, 1, bb)], [(0, 1, cc), (0, 1, dd)]
        if run(p, 0) == 0 and run(s, 0) and run(p, run(s, 0)) == 0:
            yield s, p, 0, 1
    rng = Random(2519)
    for m, r, k in [(4, 1, 1), (7, 1, 2), (8, 2, 1), (11, 2, 2), (13, 2, 2)]:
        for _ in range(10):
            yield *sample(m, rng), r, k
        # Blue-red-blue paths, then constant proposals on identical names.
        s = [(0, 1, 5), (0, 1, 10)] + [(0, i, 12) for i in range(2, m)]
        p = [(0, 1, 12), (0, 1, 0)] + s[2:]
        yield s, p, r, k
        yield [(a, b, 15 * (i == 1)) for i, (a, b, _) in enumerate(s)], [
            (a, b, 0) for a, b, _ in p], r, k


if __name__ == '__main__':
    totals = Counter()
    for case in cases():
        verify(*case, totals)
        totals['cases'] += 1
    print(dict(totals))
