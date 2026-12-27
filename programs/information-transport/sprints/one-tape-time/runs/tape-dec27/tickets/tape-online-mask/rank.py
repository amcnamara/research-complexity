"""Finite dimension and signed rectangle checks for the interaction matrix.

Only supports, ranks and finite sums appear here. No tape machine is run.
"""
from collections import Counter
from itertools import product


def dim(rows):
    basis = {}
    for row in rows:
        while row:
            lead = row.bit_length()
            if lead not in basis:
                basis[lead] = row
                break
            row ^= basis[lead]
    return len(basis)


def parts(n):
    if not n:
        yield ()
        return
    bit = 1 << (n-1)
    for old in parts(n-1):
        yield old + (bit,)
        for j in range(len(old)):
            yield old[:j] + (old[j] | bit,) + old[j+1:]


def unions(blocks):
    out = [0]
    # Pin the last part. The opposite coloring has the same rank.
    for block in blocks[:-1]:
        out += [m | block for m in out]
    return out


def cross(n, s):
    p = (n-1).bit_length()
    rows = [0]*n
    for j in range(p):
        d = 1 << j
        for i in range(d, n):
            if (s >> i ^ s >> (i-d)) & 1:
                rows[i] |= 1 << (i-d)
    # The two blocks act on different types of variables.
    left = [i for i in range(n) if (s >> i) & 1]
    right = [i for i in range(n) if not (s >> i) & 1]
    mixed = [rows[i] for i in left]
    mixed += [sum(1 << (t+n) for t in right if (rows[t] >> i) & 1)
              for i in left]
    r = dim(rows)
    assert dim(mixed) == r
    for j in range(p):
        lag = 1 << j
        edges = [i for i in range(lag, n) if rows[i] & (1 << (i-lag))]
        for bit in range(2):
            use = [i for i in edges if (i >> j) & 1 == bit]
            assert len(use) <= r
            for k, i in enumerate(use):
                assert all(not (rows[i] >> (t-lag) & 1) for t in use[:k])
    return r


def ranks():
    cuts = partitions = colors = 0
    for n in range(2, 13):
        p = (n-1).bit_length()
        rs = [cross(n, s) for s in range(1 << n)]
        cuts += len(rs)
        if n & (n-1) == 0:
            for s, r in enumerate(rs):
                a = s.bit_count()
                assert 2*(a*(n-a))**2 <= p*(r*n)**2
            assert rs[(1 << (n//2))-1] == n//2
        if n > 9:
            continue
        for blocks in parts(n):
            partitions += 1
            masks = unions(blocks)
            colors += len(masks)
            best = max(rs[s] for s in masks)
            ds = []
            for j in range(p):
                lag = 1 << j
                inside = sum((a & (a << lag)).bit_count() for a in blocks)
                ds.append(n - lag - inside)
            assert max(ds) <= 4 * best
            h = max(x.bit_count() for x in blocks)
            assert 2**(n*p) <= (2**(sum(ds)+(1 << p)-1)) * h**n
    print(cuts, "cuts,", partitions, "partitions,", colors, "colorings up to reversal")


def signs():
    trials = 0
    # All binary bilinear forms on a pair of two-bit spaces. Zero weights
    # select arbitrary supports, both signs allow arbitrary internal terms.
    weights = list(product((-1, 0, 1), repeat=4))
    for r0, r1 in product(range(4), repeat=2):
        rows = [0, r0, r1, r0 ^ r1]
        rank = dim([r0, r1])
        assert set(Counter(rows).values()) == {4 >> rank}
        H = [[(-1)**((row & j).bit_count()) for j in range(4)] for row in rows]
        for i, k in product(range(4), repeat=2):
            assert sum(H[i][j]*H[k][j] for j in range(4)) == 4*(rows[i] == rows[k])
        for a in weights:
            left = [sum(v*row[j] for v, row in zip(a, H)) for j in range(4)]
            for b in weights:
                corr = sum(x*y for x, y in zip(left, b))
                size = (4-a.count(0))*(4-b.count(0))
                assert corr*corr * (1 << rank) <= 16*size
                if abs(corr) == size:
                    assert size * (1 << rank) <= 16
                trials += 1
    print(trials, "signed rectangle tests")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    ranks()
    signs()
