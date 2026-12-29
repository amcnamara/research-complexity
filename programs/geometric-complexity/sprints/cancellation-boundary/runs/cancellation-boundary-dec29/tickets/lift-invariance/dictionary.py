"""Exact reading checks for the triangular faces. No search on the hard projection."""
from itertools import combinations, permutations, product
from math import factorial


def setup(n, m=0):
    singles, pairs, keep = [], [], [[], []]
    for i in range(n):
        row = [('a', i, j) for j in range(n) if j != i]
        prefixes = [('s', i, t) for t in range(n)]
        singles.extend(row + prefixes)
        pairs.extend(zip(row, row[1:]))
        for t, a in enumerate(row, 1):
            pairs.extend(combinations((prefixes[t-1], a, prefixes[t]), 2))
    keep[0].extend(pairs)
    keep[1].extend(pairs)
    for i, j in combinations(range(n), 2):
        pair = ('a', i, j), ('a', j, i)
        pairs.append(pair)
        for d, retained in enumerate(keep, 2):
            if i >= m or (i < m <= j and 0 <= j - m - 3*i < d):
                retained.append(pair)
    assert len(set(singles)) == len(singles) == 2*n*n-n
    assert len({frozenset(e) for e in pairs}) == len(pairs)
    assert len(singles) + len(pairs) == 13*n*(n-1)//2
    assert len(set(keep[1]) - set(keep[0])) == m
    return singles, pairs, keep


def assignment(n, bits, choices):
    x = {}
    for i in range(n):
        p = 0
        x['s', i, 0] = p
        for t, j in enumerate((j for j in range(n) if i != j), 1):
            if i < len(bits):
                a = bits[i]
            else:
                a = int(choices[i] == j)
                p += a
            x['a', i, j], x['s', i, t] = a, p
        assert p == int(i >= len(bits))
    return x


def scores(x, singles, pairs):
    # Signed weights, including every type of redundant internal coordinate.
    ws = {a: (17*j % 31) - 15 for j, a in enumerate(singles)}
    dual = {a: 2*w for a, w in ws.items()}
    val = sum(w*x[a] for a, w in ws.items())
    xor = 0
    for j, (a, b) in enumerate(pairs):
        w = 13*j % 29 - 14
        val += w*x[a]*x[b]
        dual[a] += w
        dual[b] += w
        xor -= w*(x[a] ^ x[b])
    assert 2*val == xor + sum(w*x[a] for a, w in dual.items())
    # Use raw orders D = 1 + 120*bit and subtract the affine offset.
    shifted = sum(w * (1 + 120*x[a]) for a, w in dual.items())
    offset = sum(dual.values())
    for j, (a, b) in enumerate(pairs):
        w = 14 - 13*j % 29
        shifted += w * (1 + 120*(x[a] ^ x[b]))
        offset += w
    assert shifted - offset == 240*val
    return val


def matchings(vertices):
    if not vertices:
        yield {}
        return
    i, *rest = vertices
    for t, j in enumerate(rest):
        for tail in matchings(rest[:t] + rest[t+1:]):
            yield {**tail, i: j, j: i}


def endpoints():
    counts = []
    for n in (4, 6, 8):
        singles, pairs, _ = setup(n)
        vectors = list(product((0, 1), repeat=n))
        for bits in vectors:
            x = assignment(n, bits, {})
            scores(x, singles, pairs)
            for a, b in pairs:
                expected = bits[a[1]] * bits[b[1]] if a[0] == b[0] == 'a' else 0
                assert x[a] * x[b] == expected
        count = 0
        for p in matchings(range(n)):
            count += 1
            x = assignment(n, (), p)
            scores(x, singles, pairs)
            for a, b in pairs:
                if a[1] != b[1]:
                    assert x[a] * x[b] == int(p[a[1]] == b[1])
                else:
                    i = a[1]
                    def options(c):
                        return {c[2]} if c[0] == 'a' else set([j for j in range(n) if j != i][:c[2]])
                    assert x[a] * x[b] == int(p[i] in options(a) & options(b))
            lengths = [sum(x['s', i, t] for t in range(n)) for i in range(n)]
            assert sum(lengths) == n*n//2
            for k in range(2, n):
                full = sum(all(x['s', i, t-j] for j in range(k))
                           for i in range(n) for t in range(n-1, k-1, -k))
                assert full == sum(u//k for u in lengths)
                assert 2*k*(full+n) >= n*n
        counts.append((n, len(vectors), count))
    print("Endpoints (n, correlation, matching):", counts)


def rectangles():
    for b in range(1, 5):
        h = 2*b
        cells = [(i, t) for i in range(h, h+b)
                 for t in (range(b, h) if (i-h) % 2 == 0 else reversed(range(b, h)))]
        assert len(set(cells)) == b*b
        assert all(abs(i-j)+abs(t-u) == 1 for (i, t), (j, u) in zip(cells, cells[1:]))
        tied = 0
        for p in permutations(range(h)):
            # Recover the first h-1 rows by differences, then the last by column sums.
            rows = []
            for j in p[:-1]:
                s = [int(j < t) for t in range(h+1)]
                rows.append([v-u for u, v in zip(s, s[1:])])
            rows.append([1-sum(col) for col in zip(*rows)])
            assert all(row == [int(t == j) for t in range(h)]
                       for j, row in zip(p, rows, strict=True))
            tied += all(p[i-h] < t for i, t in cells)
        assert tied == factorial(b)**2
        print(f"Bipartite order {2*h}: {b*b} coordinates, {tied} simultaneous ties")


def mixed():
    m, n = 4, 22
    singles, pairs, keep = setup(n, m)
    bits_list = list(product((0, 1), repeat=m))
    for bits in bits_list:
        # Literal examples include true row pairs, repeated exits, both signs and ties.
        for paired in (0, 6, 18):
            p = {j: (j ^ 1) if j < m+paired else (j-m)//3 % m for j in range(m, n)}
            x = assignment(n, bits, p)
            for retained in (pairs, *keep):
                scores(x, singles, retained)
        p = {j: ((j-m)//3 if (j-m) < 12 else 0) for j in range(m, n)}
        for j in range(m, m+3*m):
            i = p[j]
            p[j] = (i + bits[i]) % m  # y = 1-x
        x = assignment(n, bits, p)
        for d, retained in enumerate(keep, 2):
            cross = [(a,b) for a,b in retained if a[1] < m <= b[1]]
            assert len(cross) == m*d
            assert all(x[a] ^ x[b] for a,b in cross)
            scores(x, singles, retained)
    # One factor suffices for the expose-and-tie count on the product face.
    factor = list(product((0, 1), repeat=4))
    for d in (2, 3):
        tied = sum(all(x ^ y for y in exits[:d]) for x, *exits in factor)
        assert tied == 2**(4-d)
        print(f"Port-exit product m={m}, d={d}: {tied**m} tied configurations")
    for m in (4, 8, 16, 40):
        ends = [(i, m + 3*i + 2) for i in range(m)]
        assert all(abs(i-j)+abs(t-u) == 4 for (i,t), (j,u) in zip(ends, ends[1:]))


if __name__ == "__main__":
    assert __debug__
    endpoints()
    rectangles()
    mixed()
