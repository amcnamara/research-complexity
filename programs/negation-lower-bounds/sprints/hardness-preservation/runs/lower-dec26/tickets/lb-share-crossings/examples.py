"""Exact small examples for the crossing ticket. No length claim uses these tests."""

from collections import Counter
from itertools import combinations
from math import comb, factorial


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x -= low


def vector_sum(words, n):
    data = [[0] * (n + 1) for _ in range(n + 1)]
    for x, v in words:
        if v:
            row = data[x.bit_count()]
            row[n] += v
            for i in bits(x):
                row[i] += v
    return data


def monotone(values, n):
    return all(values[x ^ (1 << i)] <= val for x, val in enumerate(values)
               for i in bits(x))


def packet():
    # Two 7-bit branches, identity seeds. One mark at depth zero or one
    # at the terminal level. Repeat orbits with multiplicity to test (5).
    n = 14
    translated = []
    for branch in (0, 1):
        for side in (0, 1):
            for shift in range(3):
                def pos(parent, d, t):
                    return 2 + 6 * (parent ^ branch) + 3 * (d ^ side) + (t + shift) % 3

                support = (1 << branch) + sum(
                    1 << pos(parent, d, t) for parent, d in [(0, 0), (1, 0), (1, 1)]
                    for t in (0, 1))
                translated.append((support, branch, pos(1, 0, 0)))
    assert len(set(p for p, _, _ in translated)) == 12
    entries = [(p, i, mult) for p, root, leaf in translated
               for i, mult in [(root, 1), (leaf, 6)]]
    # Sum over all free thresholds simultaneously. Each internal winner
    # passes exactly as many thresholds as its number of free zeros.
    N = 8
    mark, free = Counter(), Counter()
    for p, i, mult in entries:
        mark[i] += mult
        for a in bits(((1 << n) - 1) ^ (p ^ (1 << i))):
            free[a] += mult
    assert all(N * mark[a] == free[a] for a in range(n))

    def difference(x):
        d = 0
        for p, i, mult in entries:
            internal = p ^ (1 << i)
            if x & internal == internal:
                d += mult * ((x & ~internal).bit_count() - N * ((x >> i) & 1))
        return d

    all_d = [difference(x) for x in range(1 << n)]
    assert any(all_d)
    assert not any(map(any, vector_sum(enumerate(all_d), n)))
    # Unbalanced marks must not pass the incidence test.
    entries[:] = [(p, i, 1) for p, i, _ in translated]
    bad = vector_sum(((x, difference(x)) for x in range(1 << n)), n)
    assert all(row[n] == 0 for row in bad) and any(map(any, bad))

    # Check that replacing one term can encounter a different branch witness.
    p, i, _ = translated[0]
    internal = p ^ (1 << i)
    overlap = [x for x in range(1 << n) if x & internal == internal and
               not x & (1 << i) and x & ~internal and
               any(x & y == y for y, _, _ in translated if y != p)]
    assert overlap
    print("Packet", len(translated), "images,", sum(d != 0 for d in all_d),
          "nonzero word changes cancel,", len(overlap), "overlaps in adverse test")


def changes():
    # Internal minimum words require one position from each pair.
    # The lower section also requires both of the first pair.
    n, p = 9, 4
    mins = (5, 6, 9, 10)
    source, dest = 5, 6
    checked = 0

    def decision(x, length, upward=True):
        u, v = x & 15, x >> p
        hi = bool((u & 3) and (u & 12))
        lo = hi and (u & 3) == 3
        if v.bit_count() != 2:
            return hi if v.bit_count() > 2 else lo
        if v == source:
            return hi and u not in mins[:length]
        if v == dest:
            return lo or any((u & a == a if upward else u == a) for a in mins[:length])
        return lo

    base = [decision(x, 0) for x in range(1 << n)]
    assert monotone(base, n)
    for length in range(1, len(mins) + 1):
        updated = [decision(x, length) for x in range(1 << n)]
        assert monotone(updated, n)
        diff = [(x, val - base[x]) for x, val in enumerate(updated)]
        counts = vector_sum(diff, n)
        assert not any(map(any, counts[:4]))
        unit = [0] * (n + 1)
        unit[p], unit[p + 1] = -length, length
        assert counts[4] == unit
        for x, sign in diff:
            if sign and x.bit_count() > 4:
                assert x >> p == dest and sign == 1
        for l in range(1, n - 4 + 1):
            assert 0 <= counts[4 + l][-1] <= length * comb(p, l)
        checked += 1
    broken = [decision(x, 1, False) for x in range(1 << n)]
    assert not monotone(broken, n)
    print("Ordered exchange", checked, "prefixes, missing closure breaks order")


def first(w):
    # Real HALF-CLIQUE, toy tree of two height-two branches with identity seeds.
    r, t = 14, 3
    Q, k = comb(w, 2), (w + 1) // 2
    edges = list(combinations(range(w), 2))
    cliques = [sum(1 << i for i, (a, b) in enumerate(edges)
                   if a in z and b in z) for z in combinations(range(w), k)]

    def ballot(x):
        return sum([x & 1, ((x >> 1) & 7).bit_count() >= 2,
                    ((x >> 4) & 7).bit_count() >= 2]) >= 2

    U, dis = Counter(), Counter()
    for x in range(1 << r):
        a, b = ballot(x), ballot(x >> 7)
        if a and b:
            U[x.bit_count()] += 1
        if a != b:
            dis[x.bit_count()] += 1
    assert min(dis) == t and min(U) == 2 * t
    c = w - 2 * (k - 1)
    a = k - 1 - c
    u = a + 3 * c
    R = factorial(w) // (2**a * 6**c * factorial(a) * factorial(c))
    J, M = u + t, R * dis[t]
    loss = Counter()
    edge = Counter()
    first_inc = Counter()
    for s in range(u + 3):
        for idx in combinations(range(Q), s):
            z = sum(1 << i for i in idx)
            if all(z & witness for witness in cliques):
                loss[s] += 1
                edge[s] += z & 1
                if s == u:
                    first_inc.update(idx)
    assert min(loss) == u and loss[u] == R
    assert all(Q * first_inc[i] == u * R for i in range(Q))
    # Count and a named graph incidence. Recover pivots by subtraction.
    n = J + 2
    def conv(seq, other, h):
        return sum(v * other[h - d] for d, v in seq.items() if d <= h)
    layer = Counter({s: comb(Q, s) for s in range(Q + 1)})
    with_edge = Counter({s: comb(Q - 1, s - 1) for s in range(1, Q + 1)})
    total = [conv(U, layer, h) + conv(dis, loss, h) for h in range(n + 1)]
    z = [conv(U, with_edge, h) + conv(dis, edge, h) for h in range(n + 1)]
    P = Counter({h: z[h + 1] + z[h] - total[h] for h in range(n)})
    assert all(P[h] == 0 for h in range(J - 1)) and Q * P[J - 1] == u * M
    # Test formal integer division only. These small lengths can have
    # impossible quotas or negative tree coefficients.
    positive = layer.copy()
    positive[0] = 0
    A = Counter()
    for h in range(n + 1):
        A[h] = total[h] - conv(P, positive, h) - conv(A, layer, h)
        assert z[h] == conv(A, with_edge, h) + conv(P, with_edge, h)
    assert all(A[h] == U[h] for h in range(J))
    assert U[J] - A[J] == (u - 1) * M
    print("Graph", w, "u R M first pivot U[J] A[J]", u, R, M, P[J - 1], U[J], A[J])


def ordered_trade():
    # The groups (12) with f=8, three complementary tag pairs and Q=4.
    f, Q, r, J = 8, 4, 14, 7
    g = 2 * f
    T = g * comb(Q, 2)
    groups = {}
    for h, tag, count, pair in [(J - 2, 7, g, (3, 2)), (J - 1, 11, g * (Q - 1), (1, 2)),
                                 (J, 13, T, (1, 0))]:
        selected = set()
        for x in range(1 << f):
            if x.bit_count() != h - 3:
                continue
            orbit = {((x << i) | (x >> (f - i))) & ((1 << f) - 1) for i in range(f)}
            if len(orbit) == f:
                selected.update(orbit)
            if len(selected) == count // 2:
                break
        assert len(selected) == count // 2
        for tag_value in (tag, 63 ^ tag):
            for x in selected:
                groups[(x << 6) | tag_value] = pair
    assert len(groups) == g * Q + T
    # Upward closure of proper supersets using the subset recurrence.
    cutoff = []
    for x in range(1 << r):
        if any(cutoff[x ^ (1 << i)][0] <= Q for i in bits(x)):
            assert x not in groups
            cutoff.append((0, 0))
        else:
            cutoff.append(groups.get(x, (Q + 1, Q + 1)))
    n = r + Q
    tables = [bytearray(1 << n) for _ in range(2)]
    delta = Counter()
    for word in range(1 << n):
        y, z = word & ((1 << r) - 1), word >> r
        for side in range(2):
            tables[side][word] = z.bit_count() >= cutoff[y][side]
        change = tables[1][word] - tables[0][word]
        if change:
            assert word.bit_count() == J
            delta[z.bit_count()] += change
    assert delta == {2: T, 1: -2 * T, 0: T}
    assert all(monotone(tab, n) for tab in tables)
    # Compare both pins at every other weight including one ignored bit.
    def pins(tab):
        out = Counter()
        for word in range(1 << (n + 1)):
            if tab[word & ((1 << n) - 1)]:
                for i in range(n + 1):
                    b = (word >> i) & 1
                    out[i, b, word.bit_count() - b] += 1
        return out
    assert pins(tables[0]) == pins(tables[1])
    print("Two ordered versions", len(groups), "rows,", 1 << (n + 1),
          "padded words, identical pins, signed change", sorted(delta.items()))


if __name__ == "__main__":
    packet()
    changes()
    for w in (5, 6, 7):
        first(w)
    ordered_trade()
