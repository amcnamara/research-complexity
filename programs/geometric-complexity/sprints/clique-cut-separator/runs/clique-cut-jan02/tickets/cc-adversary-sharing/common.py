"""One-sided response construction for all local bit strings, exactly."""
from itertools import product
from fractions import Fraction as F


def output(t):
    p, n, c = t
    u = p-n-c
    return u % 2, int(u < 0)


def distance(bits, t):
    return sum(z if b == 0 else 1-z for z, b in zip(bits, t))


def price(w, j, bits, u, v, t):
    a, b = output(t)
    B = w+1
    return (B*distance(bits[:2], t[:2])+(B-j)*distance(bits[2:], t[2:])
            - (u if not a else 1-u)-(w-j)*(v if not b else 1-v))


def local():
    triples = list(product([0, 1], repeat=3))
    checked = 0
    for w in (1, 2, 5, 137):
        for j in range(w):
            for z, t in product(triples, repeat=2):
                u, v = output(z)
                assert price(w, j, z, u, v, t) >= 0
                assert (int(output(t)[0] == u)*(1-F(distance(z, t), 2))
                        == int(z == t))
                checked += 1
    forced = 0
    for t in triples:
        for i, j in product(range(6), repeat=2):
            u, v = F(i, 5), F(j, 5)
            assert (price(5, 3, t, u, v, t) >= 0) == ((u, v) == output(t))
            forced += 1
    print("Transition charges and fractional probes", checked, forced)


def digits(w, p, n):
    code = (p-n) % (1 << w)
    triples = []
    for j in range(w):
        weight = 1 << j
        carry, residue = divmod(code % weight - p % weight + n % weight, weight)
        assert carry in (0, 1) and residue == 0
        triple = ((p >> j) & 1, (n >> j) & 1, carry)
        assert output(triple)[0] == (code >> j) & 1
        triples.append(triple)
    assert output(triples[-1])[1] == int(p < n)
    return code, triples


def scan(w):
    names = list(product(range(1 << w), repeat=2))
    data = {x: digits(w, *x) for x in names}
    tested = 0
    for x in names:
        if x[0] < x[1]:
            continue
        code, xrow = data[x]
        for y in names:
            b, yt = data[y]
            P = sum(price(w, j, z, *output(z), t)
                    for j, (z, t) in enumerate(zip(xrow, yt)))
            raw = sum((a^c).bit_count() for a, c in zip(x, y))
            low = (code^b).bit_count()
            assert P + low + int(y[0] < y[1]) == (w+1)*raw
            tested += 1
    return tested


def signed_probe():
    # A prescribed local product on the two neighboring encodings.
    # Its slope on the name index changes with the decoded output.
    positive = [(2, 1), (1, 0), (3, 2)]
    negative = [(3-p, 3-n) for p, n in positive]
    for names in (positive, negative):
        assert len(set(p-n for p, n in names)) == 1
    observed = []
    for names in (positive, negative):
        observed.append([digits(3, p+4, n)[1][1] for p, n in names])
    assert len(set(observed[0]+observed[1])) == 6
    marker = observed[0][0]
    assert [[int(t == marker) for t in row] for row in observed] == [[1,0,0],[0,0,0]]


if __name__ == "__main__":
    local()
    print("Full field comparisons", sum(scan(w) for w in range(1,5)))
    signed_probe()
