"""Small exact controls for the projection bounds in resets.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random

from layer import layer


def shatter():
    count = 0
    for m in range(1, 5):
        words = range(1 << m)
        masks = [[word & mask for word in words] for mask in words]
        for family in range(1, 1 << (1 << m)):
            chosen = [x for x in words if family >> x & 1]
            shattered = sum(len({projection[x] for x in chosen}) == 1 << mask.bit_count()
                            for mask, projection in enumerate(masks))
            assert shattered >= len(chosen)
            count += 1
    return count


def odd():
    # Two bounded-degree graphs, not claims about the graph in the premise.
    cases = correction = 0
    rng = Random(327)
    for n, edges in [(4, list(combinations(range(4), 2))),
                     (6, list(product(range(3), range(3, 6))))]:
        l = len(edges)
        pairs = list(combinations(range(l), 2))
        tau = F(1, 256*l)
        for subset in product(range(2), repeat=n):
            if sum(subset) % 2 == 0:
                continue
            across = [subset[i] ^ subset[j] for i, j in edges]
            coef = [x-2 for x in across] + [
                2*len(set(edges[i]) & set(edges[j])) for i, j in pairs]
            norm = sum(map(abs, coef))
            assert 2*tau*norm <= F(1, 2)
            for bits in product(range(2), repeat=l):
                deg = [sum(bit for bit, edge in zip(bits, edges) if v in edge)
                       for v in range(n)]
                cross = sum(bit*hit for bit, hit in zip(bits, across))
                q = cross-1+sum((1-d)**2 for d in deg)
                vector = list(bits)+[bits[i]*bits[j] for i, j in pairs]
                assert q == n-1+sum(a*y for a, y in zip(coef, vector)) >= 0
                cases += 1
                if set(deg) != {1}:
                    continue
                error = [tau*rng.randint(-10, 10)/10 for _ in vector]
                paid = F(1, 2)-2*tau*norm
                approx = q+norm*tau
                for c, e in zip(coef, error):
                    approx += c*e
                    val = max(c, 0)*(tau-e)+max(-c, 0)*(tau+e)
                    assert val >= 0
                    paid += val
                assert approx+paid == cross-F(1, 2)
                correction += 1
    return cases, correction


def lrs():
    # Signed middle-layer interpolation as in LRS Theorem 5.3.
    checks = 0
    for a in range(5, 46, 2):
        weights = []
        for j in range(a+1):
            w = F(1)
            for i in range(a+1):
                if i != j:
                    w *= (F(a, 2)-i)/(j-i)
            weights.append(w)
            assert (w*2**a/comb(a, j))**2 <= a**3
            checks += 1
        table = [((j-F(a, 2))**2-F(1, 8))/(a*a) for j in range(a+1)]
        assert 0 < min(table) and max(table) <= 1
        assert sum(w*v for w, v in zip(weights, table)) == -F(1, 8*a*a)
        assert sum(comb(a, j)*v for j, v in enumerate(table))/2**a == F(2*a-1, 8*a*a)
    return checks


def round_pairs():
    count = 0
    for i, j in product(range(33), repeat=2):
        a, b = F(i, 32), F(j, 32)
        x, y = int(i > 16), int(j > 16)
        for z in (max(0, a+b-1), min(a, b)):
            assert abs(z-x*y) <= abs(a-x)+abs(b-y)
            count += 1
    return count


if __name__ == '__main__':
    print("Linear layer probes", sum(layer(r, b, dense=True)
          for r in (121, 127, 299, 512, 1001, 10007)
          for b in (0, (r**4-1).bit_length(), r)))
    print("Small shattered families", shatter())
    print("Quadratic signs and matching corrections", odd())
    print("Middle-layer coefficients", lrs())
    print("Pair rounding endpoints", round_pairs())
