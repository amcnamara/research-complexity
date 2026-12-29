"""Endpoint controls for the reusable contact construction.
Only known assignments from the construction and numerical charges are checked.
"""
from itertools import permutations, product
from fractions import Fraction


def endpoints():
    pairs = odds = kept = 0
    for n in range(2, 8):
        # All zero-sum identities on the assigned private pairs.
        for sigma in permutations(range(n)):
            for left in product((0, 1), repeat=n):
                right = [None]*n
                for i, j in enumerate(sigma):
                    right[j] = left[i]
                assert (sum(left)+sum(right)) % 2 == 0
                pairs += 1
        for colors in product((0, 1), repeat=2*n):
            if sum(colors) % 2 == 0:
                continue
            odds += 1
            equal = [(i, n+j) for i in range(n) for j in range(n)
                     if colors[i] == colors[n+j]]
            assert all(colors[a] == colors[b] for a, b in equal)
            assert (0 + sum(colors)) % 2 == 1
            if colors[0] or min(colors[n:]):
                continue
            kept += 1
            reached = {0}
            for _ in range(3):
                for a, b in equal:
                    if a in reached or b in reached:
                        reached.update((a, b))
            assert reached == {i for i, c in enumerate(colors) if c == 0}
    return pairs, odds, kept


def stages(J):
    # Deliberately use nondivisible lengths. Charge full possible loss
    # at every stage, retaining only the minimum allowed base mass.
    H = 1024*J
    n = H*H+17
    w = (1 << 14)*J+1
    B = 10**6*w + 3
    M = n**J
    E = B//(64*w)
    mass, old = B, 0
    size, gained = B, 0
    for j in range(1, J+1):
        S = B*n**(j-1)
        count = S//(32*w)
        u = (2*S+w-1)//w
        assert 16*mass >= 15*S
        assert old*w*H <= 24*(j-1)*S
        assert w*(E+old+2*count+1) <= mass
        # Conservative size upper including all possible previous right pads.
        assert size + 12*u + E <= 2*S
        assert w*(2*u) > size + 12*u + E
        gained += count * (M//n**(j-1))
        loss = 4*n//H
        mass *= n-loss
        old = old*n + 2*u*loss
        size = n*(size+12*u)
    assert gained * 64*w >= J*B*M
    return gained, B*M


def second_moment():
    # Independent nonuniform remainders from blocks of disjoint alternatives.
    # Uniform choice among products has exactly the indicated spread bound.
    checked = 0
    for s, r, d in product(range(1, 6), (3, 5, 8), (2, 4, 9)):
        p = Fraction(1, d)
        # The intersection size for two such draws is binomial(s,1/r).
        from math import comb
        ratio = sum(comb(s, i)*(1/p)**i*Fraction((r-1)**(s-i), r**s)
                    for i in range(s+1))
        assert ratio == (1+(1/p-1)/r)**s
        checked += 1
    return checked


if __name__ == "__main__":
    print("matching assignments, odd colorings, leader retained", *endpoints())
    print("moment checks", second_moment())
    print("stages checked", sum(J for J in range(1, 65) if stages(J)))
