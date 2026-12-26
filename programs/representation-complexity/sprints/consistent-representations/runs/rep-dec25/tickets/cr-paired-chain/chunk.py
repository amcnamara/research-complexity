"""Exact path coefficients of the four-variable identity. No floating point."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

# At a site encode the state as the high bit and its coordinate as the low bit.
def bilinear(x, y):
    total = 0
    for i, (s, t) in enumerate(zip(x, y)):
        a, b = divmod(s, 2)
        c, d = divmod(t, 2)
        total += a*c + b*d + a*d
        if i:
            total += (x[i-1] >> 1)*c
    return total % 2


def records(k, length, reset=False, adjacency=True):
    groups = defaultdict(list)
    for word in product(range(4), repeat=k):
        previous, pins, sign = [0]*length, [], 1
        for j in range(0, k, length+1):
            chunk = word[j:j+length]
            if j+length < k:
                pins.append(word[j+length])
            if adjacency:
                sign *= (-1)**bilinear(previous, chunk)
            else:
                sign *= (-1)**sum(bilinear([x], [y]) for x, y in zip(previous, chunk))
            for i, x in enumerate(chunk):
                previous[i] ^= x
        # The square root of the link product is (sqrt 2)^e.
        e = 0 if reset else sum(x >= 2 and y >= 2 for x, y in zip(word, word[1:]))
        groups[tuple(pins)+tuple(previous)].append((word, sign, e))
    return groups


def coefficients(k, length, adjacency=True):
    # Index every raw mixed monomial by its unordered pair at every site.
    # Compare both coefficients in the basis 1, sqrt(2).
    groups = records(k, length, adjacency=adjacency)
    terms = defaultdict(int)
    pairs = diagonal = 0
    for paths in groups.values():
        for word, sign, e in paths:
            for other, t, f in paths:
                if word == other:
                    assert sign*t == 1 and e == f
                    diagonal += 1
                    continue
                pairs += 1
                key = tuple((x, y) if x <= y else (y, x) for x, y in zip(word, other))
                power = e+f
                terms[key, power % 2] += sign*t*2**(power//2)
    assert diagonal == 4**k
    return len(groups), pairs, sum(value != 0 for value in terms.values())


def evaluate(groups, data, reset):
    norm = irrational = 0
    for paths in groups.values():
        coordinate = [0, 0]
        for w, sign, e in paths:
            coordinate[e % 2] += sign*2**(e//2)*prod(data[i][x] for i, x in enumerate(w))
        a, b = coordinate
        norm += a*a + 2*b*b
        irrational += 2*a*b
    p, q = 1, 0
    for i, (a, b, c, d) in enumerate(data):
        p, q = (p+q)*(a*a+b*b), (p+(1 if reset else 2)*q)*(c*c+d*d)
    assert not irrational and norm == p+q


def replay():
    total = 0
    for k, b in ((1, 1), (3, 1), (4, 2), (5, 2), (6, 2), (7, 2), (7, 3)):
        size, pairs, bad = coefficients(k, b)
        assert not bad
        total += pairs
        print(k, b, "outputs", size, "mixed pairs", pairs)
    assert coefficients(5, 2, adjacency=False)[2] > 0
    values = 0
    for reset in (False, True):
        groups = records(5, 2, reset)
        for strengths in product((-1, 0, 1), repeat=5):
            z = [F(2)**(1+32*j) for j in strengths]
            data = [(a, -3*a, 1/a, 3/a) for a in z]
            evaluate(groups, data, reset)
            values += 1
    print("ordered mixed pairs", total, "rational scale tests", values)


if __name__ == "__main__":
    replay()
