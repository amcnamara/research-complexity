"""Exact checks of the face and mask counts used in the lower bound."""
from itertools import combinations, product
from math import comb


def det(rows):
    if not rows:
        return 1
    return sum((-1)**j * x * det([row[:j] + row[j+1:] for row in rows[1:]])
               for j, x in enumerate(rows[0]) if x)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def selector(n=5, p=3, bins=4):
    tests = 0
    for labels in combinations(range(n), p):
        pairs = tuple(combinations(labels, 2))
        for levels in product(range(bins), repeat=len(pairs)):
            for x in product((0, 1), repeat=n):
                total = sum(x[i] for i in labels)
                score = 2*bins*(2*total-sum(x))
                for (i, j), k in zip(pairs, levels, strict=True):
                    score -= (4*bins+2*k+1)*x[i]*x[j]
                assert score <= 2*bins
                assert (score == 2*bins) == (total == sum(x) == 1)
                tests += 1
    return tests


def chart(bins=4):
    # Three independent selector penalties and a homogeneous coordinate.
    # The chart checks the perturbation and boundary-sign counts in 4D.
    directions = []
    for i in range(3):
        for k in range(1, bins):
            h = len(directions)+1
            unperturbed = [2*bins+k] + [bins*int(j == i) for j in range(3)]
            directions.append([10**9*u+h**j for j, u in enumerate(unperturbed)])
    minors = 0
    for four in combinations(directions, 4):
        assert det(four) != 0
        minors += 1
    signs = set()
    for indices in product(range(bins), repeat=3):
        w = [2*bins]+[-(4*bins+2*j+1) for j in indices]
        values = [dot(w, g) for g in directions]
        bits = tuple(int(x > 0) for x in values)
        assert all(values) and bits not in signs
        assert bits == tuple(int(k > i) for i in indices for k in range(1, bins))
        signs.add(bits)
    cases = peak = 0
    for rows in combinations(directions, 3):
        normal = [(-1)**j * det([row[:j]+row[j+1:] for row in rows]) for j in range(4)]
        for s in [-1, 1]:
            face = [s*dot(normal, g) for g in directions]
            assert face.count(0) == 3
            hits = sum(all(value == 0 or (value > 0) == bit
                           for value, bit in zip(face, bits, strict=True)) for bits in signs)
            assert hits <= 2**3
            peak = max(peak, hits)
            cases += 1
    return minors, len(signs), cases, peak


def masks():
    tests = 0
    for n in range(24, 121):
        D, p = comb(n+1, 2), n//3
        d, h = comb(p, 2), D//128
        assert d*32 >= D
        # Check the weighted binomial estimate in integer arithmetic.
        for L in (3, 7, 257, 2**256):
            a = 5*D*L
            count = sum(comb(a, j) for j in range(h+1))
            assert count <= (3*5*256*L)**h
            # A bit length bounds the numerator log for the dyadic test.
            if L >= 2**256:
                assert (D-1+count.bit_length())*128 <= 256*(128*d-2*D)
            tests += 1
    return tests


if __name__ == "__main__":
    print("Selector scores", selector())
    print("Minors, cells, oriented boundary normals, largest overlap", chart())
    print("Mask estimates", masks())
