"""Exact integer checks for (40)–(44), using all pairs through eight bits."""
from fractions import Fraction
from itertools import product


def encode(word):
    n = len(word)
    z = [1] * (n + 1)
    for j in reversed(range(n)):
        z[j] = (1 << (n - j)) + (2 * word[j] - 1) * z[j + 1]
    return (z[0] - 1) // 2, z[1:]


def costs(n):
    m = 1 << n
    words = list(product(range(2), repeat=n))
    data = {x: encode(x) for x in words}
    assert sorted(i for i, _ in data.values()) == list(range(m))
    for x, y in product(words, repeat=2):
        i, z = data[x]
        j, w = data[y]
        h, q = sum(a != b for a, b in zip(x, y)), (i - j)**2
        assert m*m - q == i*(m-i) + j*(m-j) + (m-i)*(m-j) + i*j
        dist = loss = excess = 0
        for u, v, a, b in zip(x, y, z, w):
            assert 1 <= a < m and 1 <= b < m
            for sign in (0, 1):
                row = int(u == sign)
                col = int(v != sign)
                dist += (row*a) * (col*b)
                excess += (row*(a-1)) * (col*b) + row * (col*(b-1))
                loss += (row*(m-a)) * (col*b) + (row*m) * (col*(m-b))
        assert (dist, excess, loss) == (q, q-h, m*m*h-q)
        yield h, q


def square(n, p, d, t, cap):
    for e in (Fraction(1), Fraction(1, 4**(1 << ((n+2)//3)))):
        d0, d1 = d
        p0, p1 = p
        a, b = p0 - t*d0, p1 - t*d1
        assert min(a, b, d0-e, d1-e, cap-p0, cap-p1) >= 0
        outside = (d0-e)*(d1-e) + e*((d0-e)+(d1-e))
        assert outside == d0*d1 - e*e
        moved = a*p1 + t*d0*b + t*t*outside
        delta = t*t*e*e
        assert moved == p0*p1-delta
        common = delta / (2*cap)
        assert common > 0
        assert moved + common*((cap-p0)+(cap-p1)) + common**2 == (p0-common)*(p1-common)


if __name__ == "__main__":
    pairs = diagonal = transfers = 0
    for n in range(1, 9):
        positive = set()
        for h, q in costs(n):
            pairs += 1
            if h:
                positive.add((h, q))
            else:
                diagonal += 1
        if n <= 5:
            for (h, q), (k, r) in product(positive, repeat=2):
                square(n, (h, k), (q, r), Fraction(1, 4**n), n)
                square(n, (q, r), (h, k), Fraction(1), 4**n)
                transfers += 4
    print(dict(pairs=pairs, diagonal=diagonal, transfers=transfers))
