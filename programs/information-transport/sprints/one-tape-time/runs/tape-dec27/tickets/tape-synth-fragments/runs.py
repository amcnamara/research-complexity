"""Finite incidence and address tests for runs.md."""
from fractions import Fraction
from itertools import combinations, product


def rotations(n, p):
    return [[(x+j) % n for j in range(p)] for x in range(n)]


def discrepancy(graph):
    # Enumerate X and optimize Y by taking the positive coefficients.
    n, d = len(graph), len(graph[0])
    peak = 0
    for x in range(1 << n):
        hits = [0]*n
        for i, adj in enumerate(graph):
            if (x >> i) & 1:
                for j in adj:
                    hits[j] += 1
        assert sum(hits) == x.bit_count()*d
        value = sum(max(0, v*n-x.bit_count()*d) for v in hits)
        peak = max(peak, value)
    return Fraction(peak, n*n*d)


def parts(total, k):
    for ends in combinations(range(1, total), k-1):
        yield tuple(v-u for u, v in zip((0,)+ends, ends+(total,)))


def owners(m, c):
    for a, b in product(parts(m//2, (c+2)//2), parts(m//2, (c+1)//2)):
        runs = [0]*(c+1)
        runs[::2], runs[1::2] = a, b
        base = [j % 2 for j, r in enumerate(runs) for _ in range(r)]
        assert len(base) == m and sum(base) == m//2
        yield base
        yield [1-x for x in base]


def test(r, g, p, width, m, limit):
    row, col = rotations(r, p), rotations(g, p)
    n, d, size = r*g, p*p, r*g*width
    assert size < m and width >= d and m & (m-1) == 0
    graph = [[a*g+b for a in ar for b in ag] for ar in row for ag in col]
    err = discrepancy(graph)
    assert err <= discrepancy(row)+discrepancy(col)
    main = width//d*n*d
    used = {}
    for x in range(m):
        index = (x*size+m-1)//m
        if index >= size or not x*size <= m*index < x*size+size:
            continue
        if index < main:
            level, z = divmod(index, n*d)
            base, offset = divmod(z, d)
            dest, j = graph[base][offset], d*level+offset
        else:
            dest, j = divmod(index-main, width%d)
            j += width//d*d
        assert x == m*index//size
        used[x] = dest, j
    assert len(used) == size
    assert set(used.values()) == set(product(range(n), range(width)))
    count = 0
    for c in range(1, limit+1):
        for mask in owners(m, c):
            by_block = [0]*n
            for x, (block, _) in used.items():
                by_block[block] += mask[x]
            assert abs(2*sum(by_block)-size) <= 2*(c+1)
            dev = [2*v-width for v in by_block]
            worst = max(sum(max(0, e) for e in dev), sum(max(0, -e) for e in dev))
            # Use actual discrepancy, the exact remainder and the exact
            # total count deviation instead of their upper estimates.
            cap = 2*(main*err+c*d+size-main) + abs(2*sum(by_block)-size)
            assert worst <= cap and sum(map(abs, dev)) <= 2*cap
            count += 1
    return count


if __name__ == "__main__":
    cases = [(2, 3, 2, 5, 32, 4), (2, 3, 2, 8, 64, 4), (3, 2, 2, 9, 64, 4),
             (3, 3, 3, 10, 128, 3), (3, 3, 3, 18, 256, 3)]
    print("Balanced labels", sum(test(*params) for params in cases),
          "layouts", len(cases), "addresses", sum(t[4] for t in cases))
