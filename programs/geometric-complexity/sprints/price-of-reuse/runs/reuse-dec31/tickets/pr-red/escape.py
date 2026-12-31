"""Cubic coded switch replay, using only integer display coordinates."""
from itertools import combinations, product

from faces import count_face


def pair(p, q):
    return (p, q) if p <= q else (q, p)


def linear(*terms):
    result = {}
    for weight, vector in terms:
        for key, value in vector.items():
            result[key] = result.get(key, 0) + weight * value
    return {key: value for key, value in result.items() if value}


def coefficients(q, y):
    d, e, f = y
    result = {}
    for s, t in product(range(q), repeat=2):
        result[s, q + t] = 1 - int(s == d and t < e)
        result[q + s, 2 * q + t] = -int(s == e and t < f)
        result[s, 2 * q + t] = -int(t == f and s < d) - int(s != d and t > f)
    return result


def controls(q, x):
    # Data banks [0,3q), three copies of the code [3q,12q), end [12q,15q).
    features = {i * q + digit for i, digit in enumerate(x)}
    marker = {15 * q}
    repeated = {3 * q + i + 3 * q * copy for i in features for copy in range(3)}
    start = features | marker | repeated
    end = {12 * q + i for i in features}
    probe = marker | (set(range(3 * q, 12 * q)) - repeated)
    return start, end, probe


def crosses(q):
    words = list(product(range(q), repeat=3))
    N = len(words)
    T = 4 * N * N * 8
    data = [controls(q, w) for w in words]
    assert len({frozenset(mask) for row in data for mask in row[:2]}) == 2 * N
    rows = []
    for w, (_, _, B) in zip(words, data):
        coefs = coefficients(q, w)
        # Evaluate all selected start prices on this column.
        row = []
        for i, (A, end, _) in enumerate(data):
            features = [words[i][j] + j * q for j in range(3)]
            v = sum(coefs[pair(a, b)] for a, b in combinations(features, 2))
            assert v in (0, 1)
            h = len(A & B)
            assert (v == h == 1) if words[i] == w else (h >= 4)
            assert not end & B and min(end) >= 12 * q
            # Translated point at F1, another payload, and G.
            assert T * v + (h - 1) * (h - 2) // 2 - 1 >= 0
            assert T * v + h * (h - 1) // 2 >= 0
            assert 2 * T * v + (h - 1) ** 2 - 1 >= 0
            row.append(v)
        rows.append(row)
    for i, j in combinations(range(N), 2):
        x, y = rows[j][i], rows[i][j]
        assert x * y == 0
        # Old losses up to 7 on each off-diagonal and zero on the diagonal.
        assert (T * x + 7) * (T * y + 7) * N * N <= T * T
    return N * N


def ambient(n):
    width = n.bit_length()
    k = n - width
    d, m = 2 * (k // 6), k // 3
    q = (d - 1) // 15
    assert q >= 2 and 15 * q + 1 <= d and d + m + (k // (3 * d.bit_length())) * d.bit_length() <= k
    count_face(n)

    def word(bits):
        digits = {k + j for j in range(width) if len(bits) >> j & 1}
        on = bits | digits
        return {(i, j): 1 for i in on for j in on if i <= j}

    def check_face(vector):
        # Multiply the symmetric displacement by the count equation.
        sums = [0] * n
        def weight(j):
            return 1 if j < k else -(1 << (j - k))
        for (i, j), value in vector.items():
            sums[i] += weight(j) * value
            if i != j:
                sums[j] += weight(i) * value
        assert not any(sums)

    def read(mask, z, payload):
        # Direct linearization of F_j or G at an ambient displacement.
        c = {i: 1 for i in mask}
        c.update({d + m + j: -(1 << j) for j in range(d.bit_length())})
        l = sum(a * z.get((i, i), 0) for i, a in c.items())
        sq = sum(a * b * z.get(pair(i, j), 0) for i, a in c.items() for j, b in c.items())
        if payload is None:
            return sq
        ly = sum(a * z.get(pair(i, d + payload), 0) for i, a in c.items())
        assert (sq + l) % 2 == 0
        return (sq + l) // 2 - ly

    pair_lifts = {}
    for i, j in coefficients(q, (0, 0, 0)):
        lift = linear((1, word({i, j})), (-1, word({i})), (-1, word({j})))
        check_face(lift)
        assert {p: v for p, v in lift.items() if p[1] < k} == {(i, j): 1}
        pair_lifts[i, j] = lift

    c0 = word({d, d + m})
    check_face(c0)
    for y in product(range(q), repeat=3):
        v = linear(*[(17 * coef, pair_lifts[p]) for p, coef in coefficients(q, y).items()])
        start, end, B = controls(q, y)
        marked = word(B | {d, d + m})
        translated = linear((1, v), (1, marked), (-1, c0))
        check_face(v)
        check_face(translated)
        assert linear((1, c0), (1, translated)) == linear((1, v), (1, marked))
        assert read(start, c0, 0) == read(end, c0, 0) == read(end, marked, 0) == 1
        assert read(start, marked, 0) == 0
        assert read(start, v, 0) == 17 and read(start, translated, 0) == 16
        for j in (0, 1, None):
            assert read(end, translated, j) == read(end, v, j) == 0
            assert read(start, translated, j) >= 0
    return len(pair_lifts), q ** 3


if __name__ == "__main__":
    print("Completed pair directions and positive columns", ambient(188))
    print("Crosses", [(q, crosses(q)) for q in (2, 3, 5, 10)])
