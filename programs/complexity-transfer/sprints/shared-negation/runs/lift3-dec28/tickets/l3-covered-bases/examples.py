"""Small exact checks of (2), (4), (7) and (9). No random draws."""
from itertools import combinations, product


def parity(x):
    return x.bit_count() % 2


def add(columns, mask):
    total = 0
    for i, col in enumerate(columns):
        if mask >> i & 1:
            total ^= col
    return total


def span(cols):
    values = {0}
    for c in cols:
        values |= {a ^ c for a in values}
    return values


def directions():
    # Every rank-two (or smaller) space has a missing functional.
    spaces = {frozenset(span([a, b])) for a in range(8) for b in range(8)}
    normals = {}
    for sub in spaces:
        x = next(v for v in range(1, 8) if all(not parity(v & a) for a in sub))
        normals[sub] = x
    assert len(spaces) == 15
    assert span([1, 2, 4]) == set(range(8))
    # Two maps with the same dimension bound may pool extra directions.
    assert span([1, 2]) != span([1, 2, 4]) != span([2, 4])
    pull = 0
    for rows in product(range(8), repeat=2):
        Q = [parity(v & rows[0]) + 2 * parity(v & rows[1]) for v in range(8)]
        for x in range(1, 8):
            S = [v for v in range(8) if not parity(v & x)]
            for e in range(4):
                rhs = {Q[s] ^ b for s in S for b in (0, e)}
                left = {v for v in range(8) if Q[v] in rhs}
                right = {s ^ v for s in S for v in range(8) if Q[v] in (0, e)}
                assert left == right
                pull += 8
    cuts = 0
    for menus in product(spaces, repeat=3):
        for choice in product(range(2), repeat=3):
            for sub, neg in zip(menus, choice):
                x = normals[sub]
                S = {v for v in range(8) if not parity(v & x)}
                e = next(b for b in (1, 2, 4) if b & x)
                a, b = e, e + (16 if neg else 8)
                # The first column is missing whichever order is used.
                cover = {v ^ u for v in S for u in sub}
                assert not {a, b}.intersection(cover)
                options = {(l, r) for l, r in product(range(2), repeat=2)
                           if (8 ^ (l*a) ^ (r*b)) in S}
                assert options == (set() if neg else {(1, 1)})
                assert span(list(S) + [e]) == set(range(8))
                cuts += 1
    print("pullback identities, successive cut checks", pull, cuts)


def data_pair():
    # The seven nonzero binary coordinates of a three-dimensional space.
    code = [sum(parity(a & x) << (a-1) for a in range(1, 8)) for x in range(8)]
    assert all(x & y for x, y in combinations(code[1:], 2))
    # Four checks set each non-unit coordinate to the sum on its support.
    probes = (3, 5, 6, 7)
    slopes = [sum(int(a == j or (a in (1, 2, 4) and bool(a & j))) << k
                  for k, j in enumerate(probes)) for a in range(1, 8)]
    cols = [1 << i | (v * slopes[i] << 7) for i in range(7) for v in (0, 1)]
    solutions = [sum(1 << (2*i + (word >> i & 1)) for i in range(7)) for word in code]
    target = (1 << 7) - 1
    assert {w for w in range(1 << 14) if add(cols, w) == target} == set(solutions)
    # Add arbitrary top parts together with all eight initial unit positions.
    tops = [(11 * i * i + 77*i + 9) % 256 for i in range(14)]
    full = [1 << i for i in range(8)] + [(v << 8) | t for v, t in zip(cols, tops)]
    lifted = [(w << 8) | (add(tops, w) ^ 165) for w in solutions]
    assert all(add(full, v) == (target << 8) | 165 for v in lifted)
    pair_masks = {}
    for i, j in combinations(range(8), 2):
        union = solutions[i] | solutions[j]
        allowed = [k for k, v in enumerate(solutions) if v & union == v]
        assert allowed == [i, j] and union.bit_count() == 11
        partial = span([v for k, v in enumerate(cols) if union >> k & 1])
        assert len(partial) == 1 << 10
        for k, v in enumerate(cols):
            if v not in partial:
                union |= 1 << k
                break
        assert union.bit_count() == 12
        assert [k for k, v in enumerate(solutions) if v & union == v] == [i, j]
        mask = (union << 8) | 255
        diff = lifted[i] ^ lifted[j]
        assert (diff & mask) == diff and diff and add(full, diff) == 0
        pair_masks[i, j] = mask
    total = 0
    for values in product(range(4), repeat=8):
        # All arbitrary joint labels of two bits on the eight candidate vectors.
        assert any(values[i] == values[j] for i, j in pair_masks)
        total += 1
    print("rank-extended pairs, nonlinear label banks", len(pair_masks), total)


def dimensions():
    checks = 0
    for exponent in range(16, 65):
        P = 1 << exponent
        M = 16 * P
        for g in range(16, exponent+1):
            r, d = P // 256, P // (256*g)
            for dim in (g*d, (g-1)*d + r):
                K = M - 16*r - dim - 2*g + 1
                F = M - 16*r - 18*dim + 1
                assert K + 32*r + 19*dim + 2*g - 2 + F == 2*M
                assert min(K, F) >= M-P
                assert K + 16*r + dim + 2*g <= M + 2*g
                assert M + 2*g - K <= P + 3*g
                rank = K + 15*r + (r-1) + (dim-g) + 2*g
                for extra in range(g):
                    size = rank + 1 + (g-1) + extra
                    assert rank == M-g and size == M+extra
                    assert g <= size - rank <= 7*g
                    for j in range(1, g+1):
                        w = K + 15*r + 1 + r-1 + dim-g + (g-1) + extra + 2*(j-1)
                        assert w == M + extra - 2*(g-j+1)
                        checks += 1
    print("physical cut count checks", checks)


if __name__ == "__main__":
    directions()
    data_pair()
    dimensions()
