"""Integer interval checks, including repeated Boolean input digits."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod


def merge(a, b):
    return None if any(j in a and a[j] != v for j, v in b.items()) else a | b


def cubes(s, c, i, d):
    # All partial words on which bit i of x+c equals d, no overlap.
    # Higher bits of c have no effect. Prefix in the low i bits decides carry.
    limit = (1 << i)-(c % (1 << i))
    intervals = []
    if limit == 1 << i:
        intervals = [({}, 0)]
    else:
        prefix = {}
        for j in reversed(range(i)):
            y = limit >> j & 1
            intervals.append((prefix | {j: 1-y}, 1-y))
            prefix[j] = y
        intervals.append((prefix, 1))
    for a, carry in intervals:
        a = a | {i: d ^ carry ^ (c >> i & 1)}
        if not any(v for j, v in a.items() if j >= s):
            yield {j: v for j, v in a.items() if j < s}


def indicator(a, x):
    return all(x >> j & 1 == v for j, v in a.items())


def conditions(s, c, tests):
    out = [{}]
    for i, d in tests.items():
        out = [m for a in out for b in cubes(s, c, i, d)
               if (m := merge(a, b)) is not None]
    return out


def part(s, c, width, b, positive):
    # Positive or negative part before the b-bit fold after shifting by c.
    # Include virtual top bit, expand the nonnegative magnitude one term at a time.
    for current in (0, 1):
        previous = current if positive else 1-current
        fixed = {b-1: current}
        if b == width and not previous:
            continue
        if b < width:
            fixed[b] = previous
        if not current:
            for mask in conditions(s, c, fixed):
                yield 1, mask
        for j in range(b-1):
            for mask in conditions(s, c, fixed | {j: current}):
                yield 1 << j, mask


def weighted(s, p):
    # Evaluate odd-parity folds on 2A+2(-p)_+, 2B+1+2p_+.
    width = s+3
    for b in range(width, 0, -1):
        for sign in (False, True):
            l = list(part(s+1, 2*max(-p, 0), width, b, sign))
            r = list(part(s+1, 2*max(p, 0)+1, width, b, not sign))
            for (w, a), (u, z) in product(l, r):
                if not a.get(0, 0) and not z.get(0, 0):
                    yield w*u, {j-1: v for j, v in a.items() if j}, {
                        j-1: v for j, v in z.items() if j}


def grid():
    s = 4
    n = 1 << s
    cases = terms = 0
    for p in range(1-n, n-1):
        mat = [[0]*n for _ in range(n)]
        for w, a, b in weighted(s, p):
            terms += 1
            assert w > 0
            for i in range(n):
                if indicator(a, i):
                    for j in range(n):
                        if indicator(b, j):
                            mat[i][j] += w
        for i, j in product(range(n), repeat=2):
            assert mat[i][j] == (i-j-p)*(i-j-p-1)
            cases += 1
    print("translated adjacent-root checks", cases, "positive cube pairs", terms)


def repeated():
    # The two words reuse variables, including complemented occurrences.
    weights = [3, 6, -5, 8]
    s = 4
    slots = [[(i, int(a < 0)) for i, a in enumerate(weights) if abs(a) >> j & 1]
             for j in range(s)]
    c = sum(min(0, a) for a in weights)+sum(2**j for j, t in enumerate(slots) if len(t) == 2)
    assert all(len(t) <= 2 for t in slots)
    cases = 0
    for p in range(min(weights), sum(max(0, a) for a in weights)):
        # Extra bit accommodates the shifts after the offset.
        terms = list(weighted(s+1, p-c))
        for x in product(range(2), repeat=len(weights)):
            lit = lambda pair: x[pair[0]] ^ pair[1]
            a = sum((lit(t[0]) << j) for j, t in enumerate(slots) if t)
            b = sum(((1-lit(t[1])) << j) for j, t in enumerate(slots) if len(t) == 2)
            d = sum(i*j for i, j in zip(weights, x))
            assert d == a-b+c
            v = sum(w for w, u, v in terms if indicator(u, a) and indicator(v, b))
            assert v == (d-p)*(d-p-1)
            cases += 1
    print("repeated signed literals", cases)


def cone():
    # For [0,N], every nonzero q can be normalized by its sum over the grid.
    # Enumerate its slice vertices via vanishing pairs, plus the failed gap control.
    for n in range(2, 30):
        zeros = set()
        for i in range(n):
            for j in range(i+1, n+1):
                vals = [(x-i)*(x-j) for x in range(n+1)]
                for sign in (-1, 1):
                    if all(sign*x >= 0 for x in vals):
                        norm = [F(x, sum(vals)) for x in vals]
                        assert sum(norm) == 1 and min(norm) >= 0
                        zeros.add((i, j, sign))
        assert zeros == {(i, i+1, 1) for i in range(n)} | {(0, n, -1)}
    q = lambda z: 1+2*z*(z-2)
    assert min(q(2*x+3*y) for x, y in product(range(2), repeat=2)) > 0 > q(1)
    print("interval cones", 28, "missing-integer control passed")


def extreme():
    count = 0
    for n in range(2, 13):
        for degree in range(1, min(n, 6)+1):
            for z in combinations(range(n+1), degree):
                vals = [prod(x-i for i in z) for x in range(n+1)]
                if min(vals) < 0 < max(vals):
                    continue
                roots = set(z)
                factors = []
                while roots:
                    i = min(roots)
                    j = i
                    while j+1 in roots:
                        j += 1
                    roots -= set(range(i, j+1))
                    if (j-i+1) % 2:
                        assert i == 0 or j == n
                        if i == 0:
                            factors.append(list(range(n+1)))
                            i += 1
                        else:
                            factors.append(list(reversed(range(n+1))))
                            j -= 1
                    for p in range(i, j, 2):
                        factors.append([(x-p)*(x-p-1) for x in range(n+1)])
                assert list(map(prod, zip(*factors))) == list(map(abs, vals))
                count += 1
    print("extreme polynomials through degree six", count)


if __name__ == "__main__":
    grid()
    repeated()
    cone()
    extreme()
