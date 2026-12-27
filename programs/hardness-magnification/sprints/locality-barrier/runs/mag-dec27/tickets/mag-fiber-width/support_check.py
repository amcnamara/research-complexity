"""Reproduce finite controls for supports.md and upper.md, standard library."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial
from random import Random


def unary():
    # Three variable words of two bits. For a prescribed transcript,
    # some paths read a second variable only after the first answer.
    words = list(product(range(4), repeat=3))
    tests = 0
    for transcript, target in product(range(2), range(4)):
        classes = [set(range(4)) for _ in range(3)]
        for v in range(4):
            # The common bit changes which variable is first on each path.
            i = transcript
            if v % 2 == 1 or (v >> 1) != (target & 1):
                classes[i].discard(v)
            j = 2-transcript
            if (v >> 1) == 1 or (v % 2) != (target >> 1):
                classes[j].discard(v)
        box = set(product(*classes))
        for x in words:
            common = sum(a.bit_count() for a in x) % 2
            i, j = common, 2-common
            touch1 = {i}
            touch2 = {j}
            if x[i] % 2:
                touch1.add((i+1) % 3)
            if x[j] >> 1:
                touch2.add((j+1) % 3)
            actual = (x[i] >> 1) + 2*(x[j] % 2)
            good = len(touch1) == len(touch2) == 1
            assert (common == transcript and actual == target and good) == (
                common == transcript and x in box)
            tests += 1
    print(f"{tests} transcript and label comparisons")


def closure():
    # Uniform single-bit words give a small independent check of the
    # rank/conditioning step alone, outside the list size assumptions.
    rng = Random(343)
    m = 11
    checked = 0
    for _ in range(64):
        rows = [rng.randrange(1, 1 << m) for _ in range(2)]
        witness = rng.randrange(1 << m)
        left = (1 << m)-1
        while True:
            a, b = [r & left for r in rows]
            small = [v for v in (a, b, a ^ b) if 0 < v.bit_count() <= 4]
            if not small:
                break
            left ^= small[0]
        assert left.bit_count() >= m-8
        points = [x for x in range(1 << m) if not ((x ^ witness) & ~left)
                  and all(((x ^ witness) & r).bit_count() % 2 == 0 for r in rows)]
        remaining = [j for j in range(m) if (left >> j) & 1]
        for i, j in combinations(remaining, 2):
            planted = [x for x in points if not (((x >> i) ^ (x >> j)) & 1)]
            assert len(planted)*2 == len(points)
            for k in remaining:
                assert 2*sum((x >> k) & 1 for x in planted) == len(planted)
            checked += 1
    print(f"{checked} choices of surviving pair with uniform one-word marginals")


def projections():
    kernels = 0
    for b in range(2, 9):
        q = 1 << b
        for h in range(1, q):
            j = h.bit_length()-1
            # Keep the identically zero pivot bit for convenience.
            assert {z for z in range(q) if (z ^ (((z >> j) & 1)*h)) == 0} == {0, h}
            kernels += 1
        for z in (1, q-1):
            hits = [int(z == h)+int(z == k) for h, k in combinations(range(1, q), 2)]
            assert max(hits) == 1 and F(sum(hits), len(hits)) == F(2, q-1)
    for w in range(3, 257):
        m = 1 << w
        P = comb(m, 2)
        t = 4*w
        assert (2*P+1)**t <= 1 << (8*w*w)
        assert (1 << (3*w)) <= factorial(t)
        assert F(P*2, m*m-1) < 1
    print(f"{kernels} kernels, image and tail checks through w=256")


def ledger(k):
    w = 1 << k
    d = 3*k
    n, G = 2*w+d, 128*w
    s = n*n
    L = (s-1).bit_length()
    B = 1 << (L*L-1).bit_length()
    R = G*((s*(L+16)+G*B-1)//(G*B))
    ell = L-(L**5-1).bit_length()
    assert ell > 0
    A = (B+ell-1)//ell
    U = (2*w+G.bit_length()-1+k-1)//k
    assert (s+d+1).bit_length() <= L+1
    assert 1+5*s+(s+1)*(L+1) < R*B <= (1 << d)
    cost = U*(1 << (k+1)) + U*2*G + 3*R//4*(A+1) + A*(1 << ell) + 2*B+5*R+d+n+3
    ratio = F(cost, s)
    print(f"log2(w)={k}, upper cost / n² = {float(ratio):.6f}")
    return cost < s


if __name__ == "__main__":
    unary()
    closure()
    projections()
    assert not ledger(64)
    assert ledger(2048)
    assert ledger(8192)
