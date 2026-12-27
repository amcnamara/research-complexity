"""Exhaust the shared-coin example and stress the information estimates."""
from collections import Counter
from itertools import product
from math import log, log2, isclose


def dot(x, y):
    return (x & y).bit_count() % 2


def hidden(m):
    n = 1 << m
    inspected = 0
    for u, y in product(range(n), repeat=2):
        wanted = dot(u, y)
        records = set()
        seen = Counter()
        for r, s, t in product(range(n), range(n), range(2)):
            a = u ^ r
            b = y ^ s
            l = dot(u, s) ^ t
            d = dot(r, y) ^ dot(r, s) ^ t
            records.add((a, b, l))
            for noise in (0, 1):
                inspected += 1
                z = d ^ noise
                assert dot(a, b) ^ l ^ z == wanted ^ noise
                assert (r ^ a, s ^ b) == (u, y)
                # Conditional on the specified datum and output bit,
                # the first three entries occur once for each joint record.
                seen[a, b, l, z] += 1
        assert len(records) == 2*n*n
        assert len(seen) == 4*n*n and max(seen.values()) == 1
    return inspected


def h2(p):
    return sum(-a * log2(a) for a in (p, 1-p) if a)


def estimates():
    tests = 0
    for m in (2, 3, 5, 11, 100, 500):
        n = 1 << m
        for chance in (0, 1/n, 1/10000, 1/4, 1):
            # Average over informative and erased records. This also
            # tests information much smaller than one bit.
            for threshold in (1.5, 2, m, 1.5*m):
                high = chance if m > threshold else 0
                assert (threshold-1/log(2))*high <= chance*m
                tests += 1
            # Exact divergence to the conditionally independent law
            # for an arbitrary Bernoulli event, including chance one.
            true = (1+chance)/2
            for ref in (1/8, 0.49, 0.5, 0.51, 3/4):
                delta = max(0, 2*ref - 1)
                div = -h2(true) - true*log2(ref) - (1-true)*log2(1-ref)
                for tau in (0.5, (true+0.5)/2, true):
                    assert div+1e-13 >= 1-h2(tau)-(2*tau-1)*delta/log(2)
                    if tau == true and ref == 0.5:
                        assert isclose(div, 1-h2(true), abs_tol=1e-13)
                    tests += 1
    return tests


def orientation():
    # The mixed grouping (x1,y2) vs (y1,x2) does not make
    # L_X L_Y a rank-one weight. Here X and Y each require
    # equality of their own two bits. Each allowed pair has parity zero.
    def density(a, b):
        x1, y2 = a
        y1, x2 = b
        return 4*int(x1 == x2 and y1 == y2)
    choices = list(product(range(2), repeat=2))
    matrix = [[density(a, b) for b in choices] for a in choices]
    assert all(row.count(4) == 1 for row in matrix)
    assert len(set(map(tuple, matrix))) == 4
    assert sum(density(a, b)*(-1)**(a[0]*b[0]+a[1]*b[1])
               for a, b in product(choices, repeat=2)) == 16


if __name__ == "__main__":
    orientation()
    print("shared-coin and noise tuples", sum(hidden(m) for m in range(1, 5)))
    print("tail and binary event checks", estimates())
