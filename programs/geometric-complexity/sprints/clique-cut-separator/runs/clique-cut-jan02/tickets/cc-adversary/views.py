"""Finite checks for the exact bit-view obstruction. Uses no external library."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial
from random import Random


def face_rank(r, size):
    # Full row rank of a minor modulo 1009 certifies the same lower bound over Q.
    edges = list(combinations(range(3*r), 2))
    d = len(edges)
    basis = {}
    for mask in combinations(range(3*r), r):
        if sum(i < size for i in mask) not in (1, 2):
            continue
        x = [int(i in mask and j in mask) for i, j in edges]
        for i in range(d):
            if not x[i]:
                continue
            if i in basis:
                c = x[i]
                x = [(a - c*b) % 1009 for a, b in zip(x, basis[i])]
            else:
                inv = pow(x[i], -1, 1009)
                basis[i] = [(a * inv) % 1009 for a in x]
                break
        if len(basis) == d - 1:
            return len(basis)
    raise AssertionError("missing minor")


def sign_sums(means):
    # One common uniform offset, so the number of positive signs is rounded.
    assert all(abs(x) <= 1 for x in means)
    prefix = [Q()]
    for m in means:
        prefix.append(prefix[-1] + (1+m)/2)
    changes = sorted({Q(), Q(1), *(-x % 1 for x in prefix)})
    actual = [Q() for _ in means]
    totals = {}
    for start, end in zip(changes, changes[1:]):
        prob = end - start
        counts = [int(x + start) for x in prefix]
        signs = [2*(b-a)-1 for a, b in zip(counts, counts[1:])]
        assert all(abs(x) == 1 for x in signs)
        actual = [a+prob*x for a, x in zip(actual, signs)]
        t = sum(signs)
        totals[t] = totals.get(t, Q()) + prob
    assert actual == means
    mu = sum(means)
    assert all(abs(t-mu) <= 2 for t in totals)
    return {t-mu: p for t, p in totals.items()}


def rounding(r, s):
    sizes = (comb(s, 2), s*(3*r-s), comb(3*r-s, 2))
    a, b, c = Q(r-2, r), Q(2-r, r*(r-1)), Q(2, r*(r-1))
    rng = Random(r+s)
    z = [[Q(rng.randrange(-2, 3), 8) for _ in range(n)] for n in sizes]
    z[0] = [x + (Q(1, 8)-sum(h*sum(v) for h, v in zip((a,b,c), z)))/(a*sizes[0])
            for x in z[0]]
    assert max(abs(x) for v in z for x in v) <= Q(1, 2)
    px = py = pz = Q()
    counted = 0
    for x, qx in sign_sums(z[0]).items():
        dx = -a*x/b
        for y, qy in sign_sums([v + dx/sizes[1] for v in z[1]]).items():
            dy = -b*y/c
            for w, qw in sign_sums([v + dy/sizes[2] for v in z[2]]).items():
                assert Q(1, 8) + a*x + b*(dx+y) + c*(dy+w) >= Q(1, 16)
                weight = qx*qy*qw
                px += x*weight
                py += (dx+y)*weight
                pz += (dy+w)*weight
                counted += 1
    assert px == py == pz == 0
    return counted


def physical():
    for sign, w, level in product((1, -1), (1, -1), (6, 12, 94)):
        size = 1 << level
        base = size * (1-sign)//2
        p, n = base + size*(sign+w)//2, base + size*(sign-w)//2
        assert set((p, n)) == {0, size} and p-n == w*size
    for r in (16, 32, 100):
        k = 3*r
        d = comb(k, 2)
        h = 6+64*d
        b = 128*d*d
        assert factorial(d).bit_length()+(d+1).bit_length()+h < b
        assert h < b and b+k+1 < d*d*k*(d-1)
        if r == 16:
            assert sum(comb(8*d, j) for j in range(d+1)) < (1 << (7*d))


if __name__ == "__main__":
    physical()
    print("Tight ranks", [face_rank(4, size) for size in range(4, 7)])
    print("Rounding leaves", sum(rounding(16, s) for s in (16, 21, 30)))
