"""Generate small instances and check the certificate over the formal twin ring.

Positive indices are variables and negative indices are independent twins.
The final comparison uses ordinary polynomial coefficients, with no Boolean
reductions, substitutions or cancellations built into the monomial encoding.
"""
from collections import Counter
from itertools import count, product


def link(left, right, fresh):
    def cuts(entries, length):
        return [(x, *(next(fresh) for _ in range(length-1)), "0") for x in entries]

    a, b = cuts(left, len(right)), cuts(right, len(left))
    for ports, sign in ((a, -1), (b, 1)):
        for row in ports:
            for u, v in zip(row, row[1:]):
                if u != "1" and v != "0":
                    yield sign, (-u, v)
    for i, p in enumerate(a):
        for j, v in enumerate(b):
            slots = p[j:j+2] + v[i:i+2]
            support = sorted({x for x in slots if isinstance(x, int)})
            for bits in product(range(2), repeat=len(support)):
                table = dict(zip(support, bits)) | {"0": 0, "1": 1}
                l, r, s, t = (table[x] for x in slots)
                sign = l*(1-r) - s*(1-t)
                if sign:
                    yield sign, tuple(x if table[x] else -x for x in support)


def build(n):
    fresh = count(1)
    const = ["1"]*n
    old = const+["1"]
    for t in range(n*n):
        current = [next(fresh) for _ in range(2*n)]
        for sign, cube in link(old+const, current*2, fresh):
            yield sign << t, cube
        old = current
    for sign, cube in link(old, const, fresh):
        yield sign << (n*n), cube
    old = const+["1"]
    for _ in range(n):
        current = [next(fresh) for _ in range(2*n)]
        for _, cube in link(old*2, current+const, fresh):
            yield 0, cube
        old = current


def xor_lift(cube):
    for pins in product(range(2), repeat=len(cube)):
        out = []
        for v, x in zip(cube, pins):
            y = x ^ (v > 0)
            high = 2*abs(v)
            out.extend([high-1 if x else 1-high, high if y else -high])
        yield tuple(out)


def sides(coeff, cube):
    # Simultaneously record a multiple of (bar x + x - 1) with the
    # cancelling sign and process both children of the expansion.
    for j, x in enumerate(cube):
        if x < 0:
            rest = cube[:j]+cube[j+1:]
            yield -coeff, -x, rest
            yield from sides(coeff, rest)
            yield from sides(-coeff, rest+(-x,))
            break


def test(n):
    clauses = set()
    expr = Counter()
    raw = terms = corrections = degree = 0
    for coeff, cube in build(n):
        assert len(cube) <= 4 and len(cube) == len(set(map(abs, cube)))
        raw += 1
        for event in xor_lift(cube):
            clause = tuple(sorted(-x for x in event))
            clauses.add(clause)
            assert len(event) <= 8
            if not coeff:
                continue
            assert (1 << (abs(coeff).bit_length()-1)) == abs(coeff) <= 1 << (n*n)
            terms += 1
            degree = max(degree, len(event))
            expr[tuple(sorted(event))] += coeff
            charged = 1
            for c, x, mon in sides(coeff, event):
                assert abs(c) == abs(coeff) and len(mon)+1 <= len(event)
                expr[tuple(sorted(mon+(x,)))] += c
                expr[tuple(sorted(mon+(-x,)))] += c
                expr[tuple(sorted(mon))] -= c
                corrections += 1
                charged += 1
            assert charged == 1 << sum(v < 0 for v in event)
    assert {m: v for m, v in expr.items() if v} == {(): 1}
    variables = set(abs(v) for clause in clauses for v in clause)
    lengths = ([(2*n+1, 4*n)] + [(3*n, 4*n)]*(n*n-1) + [(2*n, n)]
               + [(2*n+2, 3*n)] + [(4*n, 3*n)]*(n-1))
    expected = 2*(2*n*(n*n+n) + sum(2*a*b-a-b for a, b in lengths))
    assert variables == set(range(1, expected+1))
    return expected, raw, len(clauses), degree, terms, corrections


if __name__ == "__main__":
    print("n, variables, raw occurrences, lifted clauses, degree, proof sources, side terms")
    for label in (1, 2, 3):
        print(label, *test(label))
    for n in range(128, 8193):
        q = n//32
        assert (4*n+1).bit_length() <= n
        assert 2*(1+n*q+(n+2)*(2*q+1)) <= n*n
        assert 2*q < n*n and 4**q < 3**q * (1 << q)
    print("exponent controls 128 through 8192")
