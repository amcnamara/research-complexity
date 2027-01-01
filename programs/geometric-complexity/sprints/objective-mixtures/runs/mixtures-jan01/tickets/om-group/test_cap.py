"""Two-block comparison events, clipping and rare selectors, with integers."""

from fractions import Fraction as F
from itertools import permutations, product
from math import comb

Q = 3
ALL = (1 << Q) - 1
ROWS = list(product(range(Q), repeat=2))
COLUMNS = list(product(range(1 << Q), repeat=2))


def split(scores, thresh):
    labels = {}
    for row in ROWS:
        a = scores[row]
        for col in COLUMNS:
            b = thresh[col]
            if a <= b:
                continue
            k = (a ^ b).bit_length()-1
            prefix = a >> (k+1)
            assert b >> (k+1) == prefix
            left, right = labels.setdefault((k, prefix), (set(), set()))
            left.add(row)
            right.add(col)
    for row in ROWS:
        for col in COLUMNS:
            assert sum(row in x and col in y for x, y in labels.values()) == (
                scores[row] > thresh[col])
    return labels.values()


def check(scores, thresh):
    # Direct probabilities have denominator Q^2 * 4^(2Q-2), with one
    # factor three for each available column bit left out.
    rects = list(split(scores, thresh))
    base = Q**2*4**(2*Q-2)
    disjoint = 0
    hit = [0, 0]
    for row in ROWS:
        for y in COLUMNS:
            if any(y[j] >> row[j] & 1 for j in range(2)):
                continue
            mass = 3**(2*Q-2-y[0].bit_count()-y[1].bit_count())
            disjoint += mass*(scores[row] > thresh[y])
            for j in range(2):
                other = list(y)
                other[j] |= 1 << row[j]
                hit[j] += mass*(scores[row] > thresh[tuple(other)])

    for j in range(2):
        p = drop = 0
        inverse = F(0)
        for x, y in rects:
            for s, r in product(range(1, ALL+1), repeat=2):
                # s is the other selector. Multiplying by this power
                # puts every elementary sample on the same denominator.
                bits = r.bit_count()+s.bit_count()
                mult = F(2**bits, 4)
                freq = [sum(a[j] == i and (s >> a[1-j]) & 1 for a in x)
                        if r >> i & 1 else 0 for i in range(Q)]
                total = sum(freq)
                off = [z[j] for z in y if not s & z[1-j]]
                b = sum(not r & z for z in off)
                for i, f in enumerate(freq):
                    if f*b == 0:
                        continue
                    c = sum((r & z) == (1 << i) for z in off)
                    p += mult*f*b
                    inverse += mult*total*b/r.bit_count()
                    drop += mult*f*max(b-c, 0)
                    if c < b:
                        assert F((total-f)*(b-c)**2, 8*b) <= F(
                            (total-f)*(b-c)**2, 4*(b+c))
        assert p == disjoint and inverse <= p
        assert drop >= disjoint-hit[j]
    return len(rects), F(disjoint, base), F(sum(hit), 2*base)


def clipping():
    # Two overlapping products with very different scales.
    cap = lambda v: min(v, 1)
    count = 0
    for a, b in product((F(0), F(1, 9), F(3, 5), F(1), F(10**20)), repeat=2):
        cuts = sorted({0, cap(a), cap(b), 1})
        z = sum((right-left)*((a >= right)+(b >= right))
                for left, right in zip(cuts, cuts[1:]))
        assert cap(a+b) <= z == cap(a)+cap(b) <= min(2, a+b)
        count += 1
    return count


if __name__ == "__main__":
    count = n = 0
    laws = set()
    for perm in permutations(range(Q)):
        for t in range(10):
            scores = {a: 2*(Q*perm[a[0]] + (a[0]+a[1]+t) % Q)+1 for a in ROWS}
            thresh = {y: 2*((t+y[0]+(t+1)*y[1]+(y[0] ^ y[1])) % (Q**2+1))
                      for y in COLUMNS}
            k, p, s = check(scores, thresh)
            laws.add((p, s))
            n += k
            count += 1
    print("comparisons, rectangles, distinct laws", count, n, len(laws))
    print("clipping pairs", clipping())
    assert 11*16**2 < 4*27**2  # e < 11/4 < (27/16)^2
    for q in range(128, 513):
        # Direct count compared with 3^{-r} Markov after fourth powers.
        low = sum(comb(q-1, r-1) for r in range(1, q+1) if 4*r < q)
        assert (2*low)**4 * 3**(3*q) <= (2**(q-1) * 2**q)**4
    print("rare selector bounds 128 through 512")
