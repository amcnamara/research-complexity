"""Finite checks of the planted first-edge count. No input instance needed."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, fsum, prod


def W(k):
    return 256*k**3 - 752*k*k + 500*k + 2


def rows(k):
    """One output row, counting every distinct print, even on unused wires."""
    for j in range(min(k, 3) + 1):
        for names in permutations(range(k), j):
            addresses = [sum(((u >> b) & 1) << (j - a - 1)
                             for a, b in enumerate(names)) for u in range(1 << k)]
            for table in product((0, 1), repeat=1 << j):
                yield tuple(table[addr] for addr in addresses)


def maps(rs, k):
    counts = Counter(rs)
    for outputs in product(counts, repeat=k):
        yield (tuple(sum(bit << j for j, bit in enumerate(bits)) for bits in zip(*outputs)),
               prod(counts[o] for o in outputs))


def literal(k, v, rs):
    """Count all conditioned pairs by multiplicity. Include the source."""
    ss = [(s, w) for s, w in maps(rs, k) if s[0] == v]
    ps = [(p, w) for p, w in maps(rs, k) if p[0] == p[v] == 0]
    total = tails = 0
    for s, sw in ss:
        for p, pw in ps:
            total += sw*pw
            tails += sw*pw*sum(p[target] == u for u, target in enumerate(s))
    assert total == (W(k)*(W(k)+W(k-v.bit_count()))//8)**k
    return F(tails, total)


def by_rows(k, v, rs):
    """Compute the conditional expectation directly from complete truth vectors."""
    words = range(1 << k)
    ps = [r for r in rs if r[0] == r[v] == 0]
    ones = [F(sum(r[y] for r in ps), len(ps)) for y in words]
    ss = [[r for r in rs if r[0] == bit] for bit in range(2)]
    total = F(0)
    for u in words:
        p = [F(sum(r[u] for r in pool), len(pool)) for pool in ss]
        for y in words:
            total += prod((p[(v >> j) & 1] if (y >> j) & 1 else 1-p[(v >> j) & 1])
                          * (ones[y] if (u >> j) & 1 else 1-ones[y]) for j in range(k))
    return total


def binom(n, i, p):
    return comb(n, i) * p**i * (1-p)**(n-i)


def diagonal(k, q, exact=True, drop=False):
    wts = [W(k-j) for j in range(k+1)]
    divide = F if exact else lambda a, b: a/b

    def terms():
        for i in range(k+1):
            p = divide(wts[0]-wts[i], 2*wts[0])
            inside = [binom(q, j, p) for j in range(q+1)]
            outside = [binom(k-q, j, p) for j in range(k-q+1)]
            for u, pu in enumerate(inside):
                for w, pw in enumerate(outside):
                    r, t = q-u+w, u+w
                    base = wts[0] if drop else wts[0]+wts[q]
                    bias = divide(base-wts[r]-(0 if drop else wts[t]), 2*base)
                    assert 0 <= bias <= 0.5
                    yield pu*pw*binom(k, i, bias)
    return (sum if exact else fsum)(terms())


if __name__ == "__main__":
    for k in (1, 2, 3):
        rs = list(rows(k))
        assert len(rs) == W(k)
        for v in range(1, 1 << k):
            val = diagonal(k, v.bit_count())
            assert val == by_rows(k, v, rs)
            if k <= 2:
                assert val == literal(k, v, rs)
        print(f"k={k}, {len(rs)} rows, {(1 << k)-1} nonzero plantings verified")
    good, dropped = diagonal(2, 1), diagonal(2, 1, drop=True)
    assert good != dropped
    print("k=2 q=1 conditional", good, "dropping P(v)=0", dropped)
    for k in (4, 8, 16, 32, 64, 128):
        q = max(1, round(0.3*k))
        print("illustration", k, q, f"{diagonal(k, q, exact=False):.8f}")
