"""Finite projection, matching, certificate and reuse checks."""
from itertools import combinations, permutations, product
from math import comb, factorial


def pairs(order):
    return [tuple(sorted((i+2, j+2))) for i, j in zip(order, order[1:])]


def arrays_to_print(a, b):
    k = len(a)
    power = 1 << (k-1).bit_length()
    n = 12*power
    u = [4*power+2*j-1 for j in range(k)]
    v = [8*power+2*j-2 for j in range(k)]
    order = []
    for t, (i, j) in enumerate(zip(a, b)):
        order.extend([u[i], v[j], 2*t+1, 2*t+2])
    free = sorted(set(range(1, n+1))-set(order))
    for i, j in zip([f for f in free if f % 2], [f for f in free if not f % 2]):
        order.extend([i, j])
    assert sorted(order) == list(range(1, n+1))
    assert all((idx-site) % 2 == 1 for idx, site in enumerate(order))
    return u, v, pairs(order)


def projected(k):
    # Compare each bit column of every array pair with literal columns,
    # separately checking that every varying bit is a positive literal.
    perms = list(permutations(range(k)))
    columns = []
    words = list(product((0, 1), repeat=k))
    checks = 0
    for a, b in product(perms, repeat=2):
        u, v, records = arrays_to_print(a, b)
        index = {val+2: i for i, val in enumerate(u+v)}
        matched = [(index[l], index[r]) for l, r in records if l in index and r in index]
        assert matched == [(i, k+j) for i, j in zip(a, b)]
        width = (5*(len(records)+1)-2).bit_length()
        row = tuple(z >> bit & 1 for pair in records for z in pair
                    for bit in range(width))
        raw = tuple(z >> bit & 1 for z in a+b for bit in range((k-1).bit_length()))
        columns.append((row, raw))
        for x, y in product(words, repeat=2):
            both = x + y
            got = all(not (both[i] and both[j]) for i, j in matched)
            pi = [b[a.index(i)] for i in range(k)]
            assert got == all(not (x[i] and y[pi[i]]) for i in range(k))
            checks += 1
    table, arrays = zip(*columns)
    allowed = set(zip(*arrays)) | {(0,)*len(table), (1,)*len(table)}
    assert set(zip(*table)) <= allowed
    print("array length and projected tests:", k, checks)


def completed_matchings(records, m):
    def row(pair):
        z, w = pair
        odd, even = (z, w) if z % 2 else (w, z)
        assert odd % 2 and not even % 2
        return odd//2, even//2

    ends = [(set(records[j])-set(records[i])).pop() for j, i in [(0, 1), (-1, -2)]]
    u, v = row(ends)
    full = list(map(row, records[::2])) + [(0, 0), (m+1, 1)]
    short = list(map(row, records[1::2])) + [(u, 0), (0, v), (m+1, 1)]
    for matching in (full, short):
        for column in zip(*matching):
            assert sorted(column) == list(range(m+2))
    return full, short


def packet(matching, x, y, q):
    # One fixed packet library: contiguous target packets.
    used = 0
    for start in range(0, len(x), q):
        remaining = {i for i in range(start, min(len(x), start+q)) if x[i]}
        while remaining:
            t = next(j//q for i, j in matching if i in remaining)
            chosen = [(i, j) for i, j in matching if i in remaining and j//q == t]
            for i, j in chosen:
                if y[j]:
                    return False
                remaining.remove(i)
            used += 1
    assert used == len({(i//q, j//q) for i, j in matching if x[i]})
    return True


def inverse_and_packets(m):
    # Every order in either orientation, the two row parities, and every word.
    n = 2*m
    orders = []
    for a, b in product(permutations(range(1, n+1, 2)), permutations(range(2, n+1, 2))):
        for p in (zip(a, b), zip(b, a)):
            path = [i for pair in p for i in pair]
            orders.append((pairs(path), completed_matchings(pairs(path), m)))
    count = 0
    for word in product((0, 1), repeat=n):
        x = (0,)+word[::2]+(0,)
        y = (0, 0)+word[1::2]
        for path, matches in orders:
            for parity, match in enumerate(matches):
                good = all(not (word[i-3] and word[j-3]) for i, j in path[parity::2])
                for q in (1, 2, 3):
                    assert packet(match, x, y, q) == good
                    count += 1
    print("sites and completed matching checks:", n, count)


def cover(k):
    # Enumerate intersections of positive row supports. Common balanced
    # rows give the largest rectangle for each such column set.
    perms = list(permutations(range(k)))
    subsets = [frozenset(t) for t in combinations(range(k), k//2)]
    universal = (1 << len(perms))-1
    rows = {}
    for x, z in product(subsets, repeat=2):
        mask = sum(1 << j for j, p in enumerate(perms) if frozenset(p[i] for i in x) == z)
        rows[mask] = rows.get(mask, 0) + 1
    # Only intersections of row masks are needed for maximal rectangles.
    closed = {universal}
    for row in rows:
        closed |= {v & row for v in closed}
    largest = max(v.bit_count()*sum(num for r, num in rows.items() if v & r == v)
                  for v in closed)
    assert largest == 2*factorial(k//2)**2
    assert len(rows) == comb(k, k//2)**2//2 and set(rows.values()) == {2}
    assert largest*len(rows) == factorial(k)*len(subsets)
    print("k, rectangles, maximum area:", k, len(rows), largest)


def chain(bits, r):
    mask = (1 << r)-1
    return bits ^ ((bits << 1 & mask) | bits >> (r-1)) ^ (
        (bits << 2 & mask) | bits >> (r-2))


def reuse():
    for r in (4, 5, 7, 8, 10, 11, 13):
        inv = {chain(z, r): z for z in range(1 << r)}
        assert len(inv) == (1 << r)
        for i in range(r):
            required = sum(1 << j for j in range(r) if inv[1 << j] >> i & 1)
            assert required.bit_count() >= 2*(r//3)
            for equations, v in inv.items():
                # Homogeneous differences suffice by linearity.
                if equations & required == 0:
                    assert v >> i & 1 == 0
            for j in range(r):
                if required >> j & 1:
                    assert chain(inv[1 << j], r) == 1 << j
                    assert inv[1 << j] >> i & 1
        print("equations, least retained per row:", r, required.bit_count())


if __name__ == "__main__":
    for k in (2, 3, 4):
        projected(k)
    for m in (2, 3, 4):
        inverse_and_packets(m)
    for k in (2, 4, 6):
        cover(k)
    reuse()
