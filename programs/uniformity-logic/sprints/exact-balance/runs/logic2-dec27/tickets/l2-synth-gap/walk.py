"""Exact finite controls for the seed, parity cancellation and tail bounds."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def shape(a, n):
    B = 1 << (4*a-1).bit_length()
    assert 2*n >= B*B
    M = 2*n//B
    H = M//B
    assert B*M == 2*n and H*B == M
    hbits = H.bit_length()-1
    assert 1 << hbits == H
    assert (B-1)*(H-1)+M <= 2*M
    assert 2*n+(a-1)*(2*M+hbits) <= 4*n
    return B, M, H


def windows(B, M, h, y):
    return sum(((y >> (j*h)) % (1 << M)) << (j*M) for j in range(B))


def folded(chunks, h):
    acc = 0
    for j, p in enumerate(chunks):
        acc ^= p << (j*h)
    return acc


def controls():
    checks = 0
    for a in range(1, 258):
        for d in range(1, 42):
            if 2**(d+1) >= (4*a)**2:
                B = 1 << (4*a-1).bit_length()
                if 2**(d+1) >= B*B:
                    shape(a, 2**d)
                    checks += 1
    # Small parameter checks of the window lemma in isolation.
    masks = 0
    for B, M in [(2, 2), (2, 4), (4, 4)]:
        H = M//B
        for mask in range(1, 2**(B*M)):
            chunks = [(mask >> (j*M)) % (1 << M) for j in range(B)]
            zeros = sum(folded(chunks, h) == 0 for h in range(H))
            assert zeros <= B-1
            if B*M <= 8:
                vals = [(-1)**((mask & windows(B, M, h, y)).bit_count())
                        for h in range(H) for y in range(2**(2*M))]
                assert sum(vals) == zeros*2**(2*M)
            masks += 1
    print("legal budgets, nonzero window masks", checks, masks)


def tight_roots():
    trials = 0
    for a in (1, 2, 3, 5, 8, 13, 25):
        B = 1 << (4*a-1).bit_length()
        H = 2*B
        M = H*B
        n = B*M//2
        assert shape(a, n) == (B, M, H)
        # Product of T + z^h for h = 0,...,B-2 in binary polynomial arithmetic.
        coeff = [1]
        for h in range(B-1):
            enlarged = [0]*(len(coeff)+1)
            for j, val in enumerate(coeff):
                enlarged[j] ^= val << h
                enlarged[j+1] ^= val
            coeff = enlarged
        assert len(coeff) == B and max(coeff).bit_length() <= M
        zeros = [h for h in range(H) if not folded(coeff, h)]
        assert zeros == list(range(B-1))
        delta = F(len(zeros), H)
        # The event that this parity is zero has an exact two-state chain.
        joint = F(1, 2)*((1+delta)/2)**(a-1)
        assert abs(joint-F(1, 2**a)) <= (a-1)*delta
        trials += 1
    print("stride bound attained at production parameters", trials)


def tiny_walk():
    # Two chunks of four bits and a two-stride increment. Project to
    # three bits that include the first two bits of the second chunk.
    step = Counter()
    for h, y in product(range(2), range(256)):
        z = windows(2, 4, h, y)
        step[(z & 1) | ((z >> 3) & 6)] += 1
    size = sum(step.values())
    bias = max(abs(sum(n*(-1)**((u & z).bit_count()) for z, n in step.items()))
               for u in range(1, 8))
    assert 0 < 2*bias <= size
    trials = 0
    for law in product((0, 1), repeat=8):
        p = F(sum(law), 8)
        dist = list(law)
        for a in range(1, 7):
            q = F(sum(dist), 8*size**(a-1))
            assert abs(q-p**a) <= F((a-1)*bias, size)
            dist = [law[i]*sum(count*dist[i ^ z] for z, count in step.items())
                    for i in range(8)]
            trials += 1
    print("small walk joint-event controls", trials)


def intervals():
    trials = 0
    for weights in product(range(3), repeat=8):
        z = sum(weights)
        if not z:
            continue
        expected = F(sum(w*s.bit_count() for s, w in enumerate(weights)), z)
        for b in range(1, 4):
            tail = F(sum(w for s, w in enumerate(weights) if s.bit_count() > b), z)
            assert (b+1)*tail <= expected
            for r in range(3):
                full = F(sum(w for s, w in enumerate(weights) if s >> r & 1), z)
                short = F(sum(w for s, w in enumerate(weights)
                              if s.bit_count() <= b and s >> r & 1), z)
                assert short <= full <= short+tail
                trials += 1
    print("tail intervals", trials)


if __name__ == "__main__":
    controls()
    tight_roots()
    tiny_walk()
    intervals()
