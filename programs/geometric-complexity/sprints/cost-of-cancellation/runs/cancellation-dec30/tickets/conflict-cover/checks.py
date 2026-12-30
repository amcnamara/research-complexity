"""Small exact checks. Only a three-edge matching path and one-edge parity data."""

from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def bits(n):
    return product((0, 1), repeat=n)


def flats():
    # The two local graphs describe matchings of a three-edge path.
    stable = [s for s in bits(3) if s[1] == 0 or s[0] == s[2] == 0]
    target = [s + (0, 0, 0) for s in stable] + [(0, 0, 0) + s for s in stable]
    pivots = (0, 5)
    u = (1, 1, 0, -1, 0, 0)
    v = (0, 0, 1, 0, -1, 1)
    # Each piece is a parallelogram. Its base optima form a segment.
    base = (-18, 0, 0, 0, 0, -18)
    pieces = [[tuple(a * x + b * (x-y) + c * z
                     for x, y, z in zip(u, v, (0, 1, -1, 1, -1, 0)))
               for a, b in bits(2)] for c in (-1, 0, 1)]
    reps = [max(piece, key=lambda q: dot(base, q)) for piece in pieces]
    tested = loose = tied = moved = 0
    for pattern in bits(2):
        for err in (0, 1):
            L = 2 + err
            rows = []
            for i, pivot in enumerate((0, 2)):
                Z = tuple(int(j == pivot) * pattern[i] for j in range(3))
                residual = [s for s in stable if not s[pivot] and
                            tuple(x+y for x, y in zip(Z, s)) in stable]
                D = [int(any(s[j] for s in residual)) for j in range(3)]
                data = []
                for W in bits(3):
                    a = dot(W, Z)
                    c = F(L, L-a)
                    price = tuple(c*x*y for x, y in zip(W, D))
                    assert max(dot(price, s) for s in stable) <= 2
                    data.append((price, [(X, c*(L-a-dot(W, X))) for X in residual]))
                rows.append(data)
            for left, right in product(*rows):
                price = list(left[0] + right[0])
                for p, vec in zip(pivots, (u, v)):
                    price[p] = base[p] - dot(price, vec)
                assert dot(price, u) == dot(price, v) == -18
                assert all(-36 <= price[p] <= 0 for p in pivots)
                top = max(dot(price, x) for x in target)
                qtop = max(dot(price, q) for piece in pieces for q in piece)
                loose += top < 2
                moved += price != list(left[0]+right[0]) and any(
                    price[p] != base[p] for p in pivots)
                for piece, q in zip(pieces, reps):
                    scores = [dot(price, p) for p in piece]
                    assert dot(price, q) == max(scores)
                    assert scores.count(max(scores)) == 2
                    loss = qtop - dot(price, q)
                    if loss > err:
                        continue
                    tied += loss == 0
                    pad = L - top - loss
                    assert pad >= 0
                    for i, row in enumerate((left, right)):
                        for X, expected in row[1]:
                            x = (0,)*(3*i) + X + (0,)*(3-3*i)
                            slack = top + qtop - dot(price, x) - dot(price, q)
                            assert slack >= 0 and slack + pad == expected
                            tested += 1
    assert min(tested, loose, tied, moved) > 0
    return tested, loose, tied, moved


def table(p, a, b):
    return tuple(int(x ^ (y & a) ^ (z & b) == p) for x, y, z in bits(3))


def parity():
    # One edge, two cliques. The first endpoint reads both extra bit pairs.
    # In each table the first four entries correspond to x_1 = 0.
    # All local supports are one, and we test all raw payload subsets as well.
    def word(q):
        p, i, j, k, l = q
        return table(p, i ^ j, k ^ l), table(1-p, i ^ j, k ^ l)

    def read(w):
        t = w[0]
        return (1-t[0], 1-t[0], 1-t[2], 1-t[0], 1-t[1])

    def linear(w, q):
        s = lambda i, j: w[i][j] - w[i][j+4]
        p, i, j, k, l = q
        return ((1-2*p)*(s(0, 0)-s(1, 0)) +
                (1-2*i)*s(0, 0) + (1-2*j)*s(0, 2) +
                (1-2*k)*s(0, 0) + (1-2*l)*s(0, 1))

    columns = list(bits(5))
    menus = set(map(word, columns))
    assert len(menus) == 8
    verified = winners = local = losses = 0
    for w in menus:
        assert word(read(w)) == w
        assert [q for q in columns if linear(w, q) == 6] == [read(w)]
        full = [i for i in range(8) if w[0][i] + w[1][i] == 1]
        assert {i % 4 for i in full} == set(range(4))
        for q in columns:
            old = word(q)
            p, i, j, k, l = map(int.__ne__, read(w), q)
            counts = (2*p + i+j+k+l, 2*p + i+j+k+l)
            assert 6-linear(w, q) == sum(counts)
            losses += linear(w, q) < 6
            decoded = ((q[1] ^ q[2]) != (read(w)[1] ^ read(w)[2])) + (
                (q[3] ^ q[4]) != (read(w)[3] ^ read(w)[4]))
            surplus = i+j+k+l - decoded
            assert surplus >= 0
            shared = (counts[0] + surplus, counts[1] - surplus)
            assert sum(shared) == sum(counts)
            # Each tail bit discrepancy charges one half per endpoint.
            # Here the common scale is 8 and each tail flip costs 16.
            corrections = []
            for t in range(2):
                delta = tuple(x-y for x, y in zip(old[t], w[t]))
                for X in bits(8):
                    assert 8*counts[t] + dot(delta, X) >= 0
                    assert 8*shared[t] + dot(delta, X) >= 0
                    local += 1
                corrections.append([8*counts[t]+x for x in (0,)+delta])
            for a, b in product(range(9), repeat=2):
                conflicts = int(bool(a and b and a != b))
                hit = lambda row: (row[0][a-1] if a else 0) + (row[1][b-1] if b else 0)
                first = 1 + 325 * conflicts - hit(old)
                total = 1 + 325 * conflicts - hit(w) + 8*(6-linear(w, q))
                assert first >= 0
                assert total == first + corrections[0][a] + corrections[1][b]
                verified += 1
                winners += total == 0
    return verified, local, winners, losses


if __name__ == "__main__":
    print("flat entries, loose menus, tied pieces, moved menus:", flats())
    print("summed entries, local subsets, zeros, nonwinning codes:", parity())
