"""Replay with python3 -B. These are finite arithmetic and order controls."""
from itertools import product
from math import factorial

from fair_cuts import patches


def covers(x):
    return [x ^ (1 << k) for k in range(x.bit_length()) if x >> k & 1]


def scores(n, B):
    """All order preserving scores in [0,B+1] on the small cube."""
    table = []

    def visit(x):
        if x == 1 << n:
            yield tuple(table)
            return
        floor = max((table[z] for z in covers(x)), default=0)
        for t in range(floor, B + 2):
            table.append(t)
            yield from visit(x + 1)
            table.pop()
    yield from visit(0)


def counts(T, B):
    below = [[y for y in range(x + 1) if x & y == y] for x in range(len(T))]
    rank = []
    for x, t in enumerate(T):
        rank.append(max((rank[y] + ((T[y] & 1) > (t & 1))
                         for y in covers(x)), default=0))
    C = [[1] * len(T)]
    for i in range(1, B + 1):
        C.append([sum(C[i-1][y] for y in ys if T[y] == i) for ys in below])
    assert all(C[i][y] <= C[i][x] for x in range(len(T))
               for y in covers(x) for i in range(B + 1))
    assert (rank[-1] * 2 == B) == (C[B][-1] != 0)
    for x, t in enumerate(T):
        if 1 <= t <= B:
            assert C[t][x] >= C[t-1][x]
    return C, rank[-1]


def numerator(i, b, W):
    return i * b + (i % 2) * W


def dimensions(n, B):
    l = (B - 1).bit_length()
    m = (n + 1) * l
    G = 1 << (16 * B - 1).bit_length()
    return l, m, G, 4 ** m


def arithmetic(n, W):
    B = 2 * W
    _, _, G, M = dimensions(n, B)
    H = G * M
    total = saturated = strict = nonmono = 0
    for T in scores(n, B):
        total += 1
        C, d = counts(T, B)
        if d == W:
            saturated += 1
            continue
        nonmono += d > 0
        for b in range(1, W):
            floors = [H * numerator(i, b, W) // B for i in range(B + 1)]
            for x, t in enumerate(T):
                if t in (0, B + 1):
                    continue
                new = floors[t] + t + B * (C[t][x] - 1)
                old = floors[t-1] + t-1 + B * (C[t-1][x] - 1)
                ok = new - old + (0 if t & 1 else H)
                assert (W + b) * H < B * ok <= B * H
                strict += 1
    print("arithmetic n W tables saturated nonsaturated-with-falls interior",
          n, W, total, saturated, nonmono, strict)


def wiring(T, W, b):
    """Bit sets for every coin word. Rebuild predicates from paired time codes."""
    n, B = len(T).bit_length() - 1, 2 * W
    C, d = counts(T, B)
    assert d < W
    l, m, G, M = dimensions(n, B)
    H = G * M
    full, mask = (1 << H) - 1, (1 << M) - 1
    edges = [(1 << i, full // (1 + (1 << (1 << i))))
             for i in range(H.bit_length() - 1)]
    J = sum(1 << z for z in range(M) if any(
        z >> (2 * j) & 3 == 3 for j in range(m)))
    D = M - J.bit_count()
    assert D == 3 ** m

    def ge(r):
        return full ^ ((1 << max(0, min(r, H))) - 1)

    def contains(p, bits):
        return sum(bits << (M * P) for P in range(G) if p & P == p)

    def rail_word(times, pad):
        code = sum(v << (l * j) for j, v in enumerate((*times, pad)))
        return sum((1 + (code >> j & 1)) << (2*j) for j in range(m))

    def event(i, a, Q):
        if a < 0 or a > B:
            return full if a < 0 else 0
        shift = B - i
        if a == 0:
            return ge(M - D + shift)
        if a == B:
            return contains(G - 1, Q)
        L = (a * H + B - 1) // B + shift
        p, r = divmod(L - D, M)
        assert 1 <= p <= G - 3
        order = patches(p)
        u, v, w = (order.get(j, j) for j in (p, p + 1, p + 2))
        return (ge((p+3) * M) | contains(w, mask) | contains(u, Q)
                | contains(v, mask >> r << r))

    def check_input(x):
        pools = [[0] * b]
        for i in range(1, B):
            Q = J
            for times in product(range(i+1), repeat=n):
                def word(j):
                    return sum((0 < v <= j) << k for k, v in enumerate(times))
                if word(i) & x != word(i):
                    continue
                if all(T[word(j)] == j for j in range(1, i+1)):
                    for pad in range(B):
                        Q |= 1 << rail_word(times, pad)
            assert Q.bit_count() == M - D + B * C[i][x]
            cut = [event(i, k * B - numerator(i, b, W), Q)
                   for k in range(1, b + 1 + i % 2)]
            for bits in cut:
                assert all(not (((bits & low) << shift) & ~bits)
                           for shift, low in edges)
            assert sum(u.bit_count() for u in cut) == (
                H * numerator(i, b, W) // B + i + B * (C[i][x] - 1))
            pools.append(cut)
        pools.append([full] * b)
        rows = [[0] * (2*b + 1)]
        for i in range(1, B + 1):
            row = [0] * (2*b + 1)
            row[::2] = pools[i if i % 2 else i-1]
            row[1::2] = pools[i-1 if i % 2 else i]
            assert all(a & c == c for a, c in zip(row, row[1:]))
            assert all(a & c == a for a, c in zip(rows[-1], row))
            rows.append(row)
        rows.append([full] * (2*b + 1))
        answer = 0
        for cut in rows[T[x]]:
            answer ^= cut
        correct = (answer if T[x] & 1 else full ^ answer).bit_count()
        assert B * correct > H * (W + b)
        return rows

    rows = [check_input(x) for x in range(len(T))]
    for x in range(len(T)):
        for y in covers(x):
            for i in range(B + 2):
                assert all(a & c == a for a, c in zip(rows[y][i], rows[x][i]))
    print("wiring", T, "W b tape words per input", W, b, H)


if __name__ == "__main__":
    arithmetic(3, 2)
    arithmetic(3, 3)
    wiring((1, 2, 2, 3), 2, 1)
    wiring((1, 2), 3, 1)
    wiring((3, 4), 3, 1)
    wiring((5, 6), 3, 2)
    # Every adjacent pair is individually present, without a full chain.
    t = tuple(1 + (x & 7).bit_count() + 2 * (x >> 3) for x in range(16))
    c, d = counts(t, 6)
    assert d == 2 and c[6][-1] == 0
    assert all(any(t[y] == i and t[x] == i+1 for x in range(16) for y in covers(x))
               for i in range(1, 6))
    print("all five individual steps, no full chain", [v[-1] for v in c])
    # Saturated EVEN on five bits. Its last count cannot fit the endpoint.
    t = tuple(1 + x.bit_count() for x in range(32))
    c, d = counts(t, 6)
    assert d == 3 and c[6][-1] == factorial(5)
    print("saturated EVEN chains", c[6][-1])
