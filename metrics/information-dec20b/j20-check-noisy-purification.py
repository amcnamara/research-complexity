"""Exact joint Pauli recursion and encoded half-Bell cut ranks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def parity_majority(weights, length):
    """Input weights indexed by (parity bit, majority bit)."""
    current = {(0, 0): 1}
    for _ in range(length):
        nxt = defaultdict(int)
        for (p, count), mass in current.items():
            for (a, b), weight in weights.items():
                nxt[p ^ a, count+b] += mass*weight
        current = nxt
    out = defaultdict(int)
    for (p, count), mass in current.items():
        out[p, int(2*count > length)] += mass
    return out


def logical(m, k):
    # Single-site (phase, bit). Inner outputs are (h, g).
    inner = parity_majority({(0, 0): 397, (1, 0): 1, (0, 1): 1, (1, 1): 1}, m)
    assert sum(inner.values()) == 400**m
    bias = sum((-1)**h * w for (h, g), w in inner.items())
    assert bias == 396**m
    assert inner[0, 0]*inner[1, 1] != inner[1, 0]*inner[0, 1]
    outer = parity_majority({(g, h): w for (h, g), w in inner.items()}, k)
    assert sum(outer.values()) == 400**(m*k)
    defect = 1 - F(outer[0, 0], 400**(m*k))
    assert 0 < defect <= F(k, 4**m) + F(100, 99)**(2*m)/k
    return defect


def rank(rows):
    basis = {}
    for vector in rows.values():
        while vector:
            i = min(vector)
            if i not in basis:
                basis[i] = vector
                break
            pivot = basis[i]
            new = {j: pivot[i]*vector.get(j, 0) - vector[i]*pivot.get(j, 0)
                   for j in vector.keys() | pivot.keys()}
            vector = {j: v for j, v in new.items() if v}
    return len(basis)


def cuts(m, k):
    # Encode the second half of a Bell pair. Include the reference on the left.
    terms = [(str(b)+''.join(str(c)*m for c in word), (-1)**(sum(word)*b))
             for b in (0, 1) for word in product((0, 1), repeat=k)]
    high = 0
    for cut in range(1, m*k+1):
        rows = defaultdict(dict)
        for x, a in terms:
            rows[x[:cut]][x[cut:]] = a
        r = rank(rows)
        assert r <= 4 and (cut % m != 1 or r <= 2)
        high = max(high, r*r)
    return high


if __name__ == "__main__":
    for m, k in product((3, 5, 7, 9, 15), (3, 5, 9, 31, 101)):
        v = logical(m, k)
        if (m, k) == (3, 3):
            print("logical error at 3 by 3", float(v))
    print("25 dependent Pauli recursions")
    for m, k in [(3, 3), (5, 5), (7, 7)]:
        print(m*k, "cuts, max operator rank", cuts(m, k))
