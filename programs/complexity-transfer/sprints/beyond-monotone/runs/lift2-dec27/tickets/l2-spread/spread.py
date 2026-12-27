"""Exact finite checks of list mass and physical rank selection."""
from collections import Counter
from fractions import Fraction
from itertools import product


def pooled():
    cases = hitbounds = tight = 0
    for R in range(2, 12):
        for good in range(1, 6):
            mass = Counter()
            for bits in product((0, 1), repeat=R-1):
                weight = (5-good)**sum(bits)*good**(R-1-sum(bits))
                D = [i+sum(bits[i:]) for i in range(R)]
                charges = [x for i, x in enumerate(D) if not i or not bits[i-1]]
                assert all(a <= b for a,b in zip(D, D[1:]))
                assert len(charges) == len(set(charges))
                for x in D:
                    mass[x] += weight
                cases += 1
            assert sum(mass.values()) == R * 5**(R-1)
            for b in range(1,R):
                hits = sum(c for _,c in mass.most_common(b))
                assert hits * good <= b * 5**R
                tight += int(hits * good == b * 5**R)
                hitbounds += 1
    print("coupled paths", cases, "optimal list bounds", hitbounds, "tight", tight)


def selector(size, thresholds):
    """Binary split tree with one shared NOT per level."""
    h = (size-1).bit_length()
    intervals = [(0, 2**h, True)]
    transcript = 0
    for _ in range(h):
        cut = [(l, (l+r)//2, r, flag) for l,r,flag in intervals]
        decision = any(flag and m < size and thresholds[m] for l,m,r,flag in cut)
        transcript = 2*transcript + decision
        negated = not decision
        intervals = [z for l,m,r,f in cut for z in
                     [(l,m,f and negated), (m,r,f and decision)]]
        assert sum(z[-1] for z in intervals) == 1
    return transcript, [z[-1] for z in intervals]


def join():
    count = 0
    for inputs in range(2, 19):
        for B in range(1, 14):
            for d,q in product(range(inputs),range(B)):
                t = [False]*(B+inputs-1)
                for i,j in product(range(B),range(inputs)):
                    t[i+j] |= q >= i and d >= j
                code, flags = selector(len(t), t)
                assert code == d+q
                root = [q >= i and any(flags[i+j] and d >= j for j in range(inputs))
                        for i in range(B)]
                assert root == [i == q for i in range(B)]
                count += 1
    print("combined selectors", count)


def savings():
    for width, saving, upper in [(4,16,1), (5,17,Fraction(3,4)), (7,17,1)]:
        slack = Fraction(16*width,2**saving)-Fraction(801,10**6)*upper
        print("width",width,"saving",saving,"upper",upper,"slack",slack)
        assert slack > 0


if __name__ == "__main__":
    pooled()
    join()
    savings()
