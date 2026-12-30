"""Exact checks of the fixed examples in this ticket. Standard library only."""

from collections import Counter
from functools import reduce
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod
from operator import xor


def bits(n):
    return tuple(product((0, 1), repeat=n))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def flip(x, i):
    return x[:i] + (1 - x[i],) + x[i + 1:]


def unit(n, i):
    return tuple(int(a == i) for a in range(n))


def small_prices():
    # t=q=m=2, no spares. Work directly with the eight bits of each word.
    settings = tuple(product(bits(4), repeat=2))
    rows = range(2)
    dest = tuple(product(rows, repeat=2))
    words = tuple(product(bits(2), repeat=4))
    penalty = 23
    box = (1, 3, 4, 5)
    prices = (box,) + tuple(tuple(x + int(i == j) for j, x in enumerate(box))
                            for i in range(4))

    def row(a, i):
        return a[2*i:2*i+2]

    def left_mul(y, a):
        return tuple(dot(y, a[j::2]) for j in rows)

    def pair(u, v):
        return tuple(x * z for x in u for z in v)

    def dist(u, v):
        return sum((x - z)**2 for x, z in zip(u, v, strict=True))

    def endpoint(a, c, i, j):
        return unit(2, i), unit(2, j), row(a, i), row(c, j) if j >= 0 else (0, 0)

    maps = {(a, c): tuple(pair(row(a, i), row(c, j)) for i, j in dest)
            for a, c in settings}
    for a, c in settings:
        scores = {}
        for word in words:
            y, z, x, h = word
            target_x, target_h = left_mul(y, a), left_mul(z, c)
            loss = ((sum(y) - 1)**2 + sum(z) * (sum(z) - 1)
                    + dist(x, target_x) + dist(h, target_h))
            scores[word] = tuple(penalty * (1 - loss) + dot(pair(x, h), w)
                                 - dot(pair(target_x, target_h), w) for w in prices)
        valid = {endpoint(a, c, i, j) for i in rows for j in (-1, 0, 1)}
        assert len(valid) == 6
        for word, values in scores.items():
            if word in valid:
                assert min(values) == max(values) == penalty
            else:
                assert max(values) < penalty
        for b, h in settings:
            for p, (i, j) in enumerate(dest):
                before = scores[endpoint(b, h, i, -1)]
                after = scores[endpoint(b, h, i, j)]
                left = penalty * dist(row(a, i), row(b, i))
                right = penalty * dist(row(c, j), row(h, j))
                delta = tuple(x - y for x, y in zip(maps[a, c][p], maps[b, h][p]))
                assert before == (penalty - left,) * 5
                assert before[0] - after[0] == right + dot(delta, box)
                assert tuple(after[0] - x for x in after[1:]) == delta

        for u, v in product(range(4), repeat=2):
            b, h = flip(a, u), flip(c, v)
            for p, (i, j) in enumerate(dest):
                for l, (x, y) in enumerate(dest):
                    mixed = (maps[b, h][p][l] - maps[a, h][p][l]
                             - maps[b, c][p][l] + maps[a, c][p][l])
                    expected = (b[u] - a[u]) * (h[v] - c[v])
                    assert mixed == expected * int((2*i+x, 2*j+y) == (u, v))
    print("prices: 256 subfamilies, 6 winners each, 65536 ordered pairs, 4096 flips")


def options(t, groups, signed):
    # Exhaust the words in a small choice of products, including the baseline.
    m, d = t * groups, t**2
    r = t * m
    settings = tuple(product(bits(r), repeat=2))
    cells = tuple(product(range(groups), range(r)))
    positions = tuple(product(range(d), cells))
    markers = tuple(product(range(groups), range(d)))
    sign = {(p, (v, h)): (-1 if signed and (p + v + h) % 2 else 1)
            for p, (v, h) in positions}

    def right(v, p):
        i, j = divmod(p, t)
        return j*m + v*t + i

    def coefficient(c, p, cell):
        w = sign[p, cell]
        return int(w < 0) + w*c[right(cell[0], p)]

    def selected(a, c, p):
        return tuple(a[h] * coefficient(c, p, (v, h)) for v, h in cells)

    words = [(-1, (0,)*groups, (0,)*len(cells))]
    for p, flags, data in product(range(d), bits(groups), bits(len(cells))):
        if all(not bit or flags[cell[0]] == int(sign[p, cell] > 0)
               for bit, cell in zip(data, cells)):
            words.append((p, flags, data))

    def readout(x, u, z=None):
        pos = tuple(max(0, value) for value in x)
        values = []
        branches = {}
        for p in range(d):
            total = 0
            for v in range(groups):
                block = pos[v*r:(v+1)*r]
                weights = tuple(sign[p, (v, h)] for h in range(r))
                base = sum(cost for w, cost in zip(weights, block) if w < 0)
                gap = u[v, p] + dot(weights, block)
                branches[v, p] = (0, 1) if not gap else (int(gap > 0),)
                total += base + max(0, gap)
            values.append(total)
        if z is None:
            z = tuple(-x for x in values)
        tops = tuple(x + y for x, y in zip(values, z))
        value = max(0, *tops)
        generated = {words[0]} if not value else set()
        for p in range(d):
            if tops[p] != value:
                continue
            for flags in product(*(branches[v, p] for v in range(groups))):
                choices = []
                for cost, cell in zip(x, cells):
                    if flags[cell[0]] != int(sign[p, cell] > 0):
                        choices.append((0,))
                    else:
                        choices.append((0, 1) if not cost else (int(cost > 0),))
                generated.update((p, flags, data) for data in product(*choices))
        direct = {word: (0 if word[0] < 0 else
                          z[word[0]] + dot(x, word[2])
                          + sum(u[v, word[0]] * bit for v, bit in enumerate(word[1])))
                  for word in words}
        assert value == max(direct.values())
        assert generated == {word for word, score in direct.items() if score == value}
        return generated

    # Exhaust a three-value price grid on the smaller option example.
    if t == 1:
        for prices in product((-1, 0, 1), repeat=len(cells) + len(markers) + d):
            readout(prices[:len(cells)], dict(zip(markers, prices[len(cells):])),
                    prices[-d:])
    else:
        assert len(readout((0,)*len(cells), dict.fromkeys(markers, 0))) == len(words)

    # Multiply all test prices by 5 to keep the open-box coordinates integral.
    maps = {}
    for a, c in settings:
        x = tuple(l + 1 + 10*(2*a[h]-1) for l, (_, h) in enumerate(cells))
        u = {(v, p): 5*(3*r+1)*(2*c[right(v, p)]-1) for v, p in markers}
        options_only = {(p, tuple(c[right(v, p)] for v in range(groups)), selected(a, c, p))
                        for p in range(d)}
        assert readout(x, u) == options_only | {words[0]}
        maps[a, c] = tuple(selected(a, c, p) for p in range(d))

    for (a, c), (b, h) in product(settings, repeat=2):
        for p, cell in positions:
            v, j = cell
            k = right(v, p)
            data = (a[j]*(1-b[j]) + (a[j]-1)*b[j]) * coefficient(h, p, cell)
            marker = (c[k]*(1-h[k]) + (c[k]-1)*h[k]) * sign[p, cell]*a[j]
            l = v*r + j
            assert data + marker == maps[a, c][p][l] - maps[b, h][p][l]
    zero = (0,) * r
    nonzero = set()
    for p in range(d):
        loc = set()
        i, j = divmod(p, t)
        for u, v in product(range(r), repeat=2):
            a, c = unit(r, u), unit(r, v)
            row = tuple(x-y for x, y in zip(maps[a, c][p], maps[a, zero][p]))
            for l, value in enumerate(row):
                if value:
                    assert (u, v) not in nonzero and value == sign[p, cells[l]]
                    nonzero.add((u, v))
                    if (u//m, v//m) == (i, j):
                        loc.add(l)
        assert len(loc) == m*m//t
    assert len(nonzero) == r*r
    print(f"product: t={t} m={m} signed={signed}, {len(words)} words, "
          f"{len(settings)**2} crossings, local rank {m*m//t}/{m*m}")


def tiny_walks():
    # Enumerate only fixed 3-bit words. Independence is tested by subset sums.
    for k, expected in enumerate((1, 6, 168), 1):
        words = [w for w in permutations(range(1, 8), k)
                 if all(reduce(xor, subset) for j in range(1, k+1)
                        for subset in combinations(w, j))]
        counts = Counter()
        for left, right in product(words, repeat=2):
            key = tuple(reduce(xor, (v for u, v in zip(left, right) if u & (1 << i)), 0)
                        for i in range(3))
            counts[key] += 1
        assert max(counts.values()) == expected <= 2**(k*k)
        assert sum(counts.values()) == (49, 1764, 28224)[k-1]
        print(f"walks: k={k}, {len(words)**2} paths, largest fiber {expected}")

    # Each color on the order-two plane has a nonzero alternating 8-cycle.
    for tag in (0, 1):
        edges = {(a, c) for a, c in product(bits(2), repeat=2)
                 if (c[1] - a[0]*c[0] - a[1]) % 2 == tag}
        assert len(edges) == 8
        assert all(len({c for a, c in edges if a == left and (other, c) in edges}) <= 1
                   for left, other in combinations(bits(2), 2))
        # Take the intersections along the specified sequence of lines.
        lines = ((0, 0), (1, 0), (0, 1), (1, 1), (0, 0))
        cycle = []
        for a, b in zip(lines, lines[1:]):
            (c,) = [c for c in bits(2) if (a, c) in edges and (b, c) in edges]
            cycle.extend(((a, c, 1), (b, c, -1)))
        assert {(a, c) for a, c, _ in cycle} == edges
        assert any(sum(s*a[i]*c[j] for a, c, s in cycle)
                   for i, j in product(range(2), repeat=2))
    print("colors: two rectangle-free cells, each with a nonzero 8-cycle")


def exterior():
    # Only determinants of order up to 3 on explicit unit-column witnesses.
    def signed_sum(columns):
        k = len(columns)
        return sum((-1)**sum(i > j for i, j in combinations(perm, 2))
                   * prod(col[i] for col, i in zip(columns, perm))
                   for perm in permutations(range(k)))

    m = 4
    for w, det in enumerate((1, 1, 5)):
        k = w + 1
        y = ((1, 2, -2, 3), (-1, 3, 1, 0))[:w]
        sets = tuple(combinations(range(m), k))
        coordinates = tuple(product(sets, sets, range(w, 4)))
        for left, right, p in coordinates:
            a, c = [(0, 0)] * m, [(0, 0)] * m
            for i, j, r in zip(left, right, (*range(w), p), strict=True):
                a[i], c[j] = unit(2, r//2), unit(2, r % 2)
            for lset, rset, s in coordinates:
                cols = []
                for i, j in zip(lset, rset):
                    col = tuple(x*z for x in a[i] for z in c[j])
                    cols.append(tuple(dot(row, col) for row in y) + (col[s],))
                expected = det if (left, right, p) == (lset, rset, s) else 0
                assert signed_sum(cols) == expected
        print(f"exterior: w={w}, diagonal table of order {len(coordinates)}")


def projections():
    # Check (24) on all signs and (26) on a fixed two-plane. The unit vectors
    # of the plane have disjoint left supports of size two, with the same right
    # support of size two. The realigned operator norm parameter is one.
    directions = tuple(product(range(4), repeat=2))
    inner = 0
    moments = [0]*5
    signs = []
    for a, c in product(bits(4), repeat=2):
        z = tuple((2*a[i]-1)*(2*c[j]-1) for i, j in directions)
        signs.append(z)
        inner += dot(z, tuple(a[i]*c[j] for i, j in directions))
        squared = sum(sum(z[4*i+j] for i in rows for j in (0, 1))**2
                      for rows in ((0, 1), (2, 3)))
        for i in range(5):
            moments[i] += squared**(i+1)
    assert inner == len(signs)*4
    for i, j in product(range(16), repeat=2):
        assert sum(z[i]*z[j] for z in signs) == len(signs)*int(i == j)
    for p, value in enumerate(moments, 1):
        upper = len(signs)*4**p*prod((2+2*i)*(1+2*i) for i in range(p))
        assert value <= upper
        if p == 1:
            assert value == upper
    print("projection: exact covariance, mixed mean and 5 even moments")


def partitions():
    # Transpose symmetry and the continuous envelope by integer powers in (29).
    def count(xs, width):
        return 2**width + sum(2**(x+i) for i, x in enumerate(xs))

    total = 0
    for r in range(1, 9):
        for s in range(r, 9):
            for increasing in combinations_with_replacement(range(s+1), r):
                ks = increasing[::-1]
                h = sum(ks)
                transposed = [sum(x >= j for x in ks) for j in range(1, s+1)]
                size = count(ks, s)
                assert size == count(transposed, r)
                assert (size-2**r)**s <= (2**s-1)**s * 2**h
                if set(ks) <= {0, s}:
                    assert size == 2**r + (2**s-1)*2**(h//s)
                total += 1
    print(f"one bank free: {total} partitions and transposes")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled")
    small_prices()
    for t, groups in ((2, 1), (1, 2)):
        for signed in (False, True):
            options(t, groups, signed)
    tiny_walks()
    exterior()
    projections()
    partitions()
