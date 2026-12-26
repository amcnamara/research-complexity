"""Small exhaustive tests for the bounded-degeneracy construction."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import prod


def subsets(bits):
    s = bits
    while s:
        yield s
        s = (s-1) & bits
    yield 0


def positions(bits):
    return (i for i in range(bits.bit_length()) if bits >> i & 1)


def graph(n, mask):
    adj = [0]*n
    for j, (x, y) in enumerate(combinations(range(n), 2)):
        if mask >> j & 1:
            adj[x] |= 1 << y
            adj[y] |= 1 << x
    full = (1 << n)-1
    clique = [all((S & ~(1 << i)) & ~adj[i] == 0 for i in positions(S))
              for S in range(full+1)]
    first = [Counter() for _ in adj]
    for S in range(1, full+1):
        if clique[S] and S.bit_count() >= 2:
            first[next(positions(S))][S] = (-1)**S.bit_count()
    D = max((a & ((1 << i)-1)).bit_count() for i, a in enumerate(adj))
    for i, terms in enumerate(first):
        assert len(terms) <= 2**D * (adj[i] >> (i+1)).bit_count()
        defect = Counter()
        for S, w in terms.items():
            defect[S] -= w
            for T, z in terms.items():
                defect[S | T] += w*z
        assert all(not clique[U] or not v for U, v in defect.items())

    for row in range(full+1):
        val = 1-row.bit_count()
        for i, terms in enumerate(first):
            local = sum(w for S, w in terms.items() if row & S == S)
            if clique[row]:
                assert local == int(bool(row & (1 << i) and row >> (i+1)))
            val += local
        if clique[row]:
            assert val == int(not row)
        else:
            stop = next(i for i in positions(row) if not clique[row % (2 << i)])
            prev = row % (1 << stop)
            assert clique[prev] and prev & ~adj[stop]

    # Color by rank among earlier neighbors and by parity in the resulting forest.
    seen = set()
    for rank in range(D):
        depth = [0]*n
        forest = [[], []]
        for j, a in enumerate(adj):
            parents = list(positions(a & ((1 << j)-1)))
            if rank < len(parents):
                i = parents[rank]
                depth[j] = depth[i]+1
                forest[depth[i] % 2].append((i, j))
                assert (i, j) not in seen
                seen.add((i, j))
        for edges in forest:
            leaves = set(j for _, j in edges)
            assert len(leaves) == len(edges) and all(i not in leaves for i, _ in edges)
    assert len(seen) == mask.bit_count()
    return first


def sign_sum(m, columns):
    # Product of independent signs at the first hole.
    full = (1 << m)-1
    def g(A, plus):
        return int(A & plus == A)-int(not A & plus)
    total = 0
    for masks in product(range(full+1), repeat=len(columns)-1):
        negative = 0
        for plus in masks:
            negative ^= full ^ plus
        total += g(columns[0], full ^ negative)*prod(
            g(A, plus) for A, plus in zip(columns[1:], masks))
    return F(total, (1 << m)**(len(columns)-1))


def sign_test(m, size):
    clean = dirty = different = 0
    for cols in product(range(1 << m), repeat=size):
        value = sign_sum(m, cols)
        raw = sum(all(A >> i & 1 for A in cols) for i in range(m))
        assert value == closed(cols)
        if all(A.bit_count() <= 1 for A in cols):
            assert value == raw
            clean += 1
        else:
            dirty += 1
            different += value != raw
    print(f"m={m} size={size} clean={clean} collisions={dirty} different={different}")


def closed(cols):
    intersection = cols[0]
    for x in cols[1:]:
        intersection &= x
    if not intersection:
        return F(0)
    return F(2**(len(cols)+intersection.bit_count()-1),
             2**sum(A.bit_count() for A in cols))


def integration(n, parts):
    tested = 0
    m = 2*n
    for rows in combinations_with_replacement(range(1 << n), m):
        cols = [sum(((x >> j) & 1) << i for i, x in enumerate(rows)) for j in range(n)]
        raw, proxy = [], []
        for terms in parts:
            K, U = 0, F(0)
            for S, coef in terms.items():
                K += coef*sum(row & S == S for row in rows)
                U += coef*closed([cols[j] for j in positions(S)])
            raw.append(K)
            proxy.append(U)
        counts = [x.bit_count() for x in cols]
        B = m-sum(counts)+sum(raw)
        # Each pair is the constant and linear coefficient in v.
        factors = [(1, -int(a == 0)) for a in counts] + [(1, -u) for u in proxy]
        defects = [(max(0, a-1), 0) for a in counts]
        defects += [(u-k, (k-1)*(u-k)+k*(k-1)) for k, u in zip(raw, proxy)]
        def times(poly, pair):
            a, b = pair
            return [a*x+b*y for x, y in zip(poly+[0], [0]+poly)]
        # Maintain full product and the sum with one factor replaced.
        full, repaired = [1], [B]
        for f, err in zip(factors, defects):
            repaired = [x+y for x, y in zip(times(repaired, f), times(full, err))]
            full = times(full, f)
        value, beta = 0, F(1, n)
        for i, a in enumerate(repaired):
            value += a*beta
            beta *= F(i+1, n+i+1)
        assert value == 1
        tested += 1
    return tested


if __name__ == "__main__":
    for n in range(1, 6):
        count = 1 << (n*(n-1)//2)
        for mask in range(count):
            graph(n, mask)
        print(f"n={n} ordered graphs={count}")
    for size in (2, 3, 4):
        sign_test(2, size)
    for size in (2, 3):
        sign_test(3, size)
    print("Integrated graph and row multiset cases", sum(integration(3, graph(3, mask))
                                                  for mask in range(8)))
