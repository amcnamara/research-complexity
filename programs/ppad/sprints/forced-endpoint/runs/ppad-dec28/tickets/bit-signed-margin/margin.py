"""Exact controls for amplification, hidden populations and boundary data."""

from collections import Counter
from itertools import product
from fractions import Fraction as F


def powers():
    # Explicit word tuples include discard. Compare with the exact powers.
    tests = 0
    for table in product((None, 0, 1), repeat=4):
        for r in (1, 2, 3, 4):
            count = Counter()
            for word in product(table, repeat=r):
                if word[0] is not None and len(set(word)) == 1:
                    count[word[0]] += 1
            assert [count[z] for z in (0, 1)] == [table.count(z)**r for z in (0, 1)]
    for a, b in product(range(25), repeat=2):
        if a == b:
            continue
        p = (a+b+abs(a-b)-1)//abs(a-b)
        assert (a+b) <= p*abs(a-b)
        assert 3*min(a, b)**p <= max(a, b)**p
        for t in (3, 4, 5, 12):
            c = 1 << t
            A, B = a**(p*t), b**(p*t)
            assert max(A, B) >= c*min(A, B)
            one, zero = 2*c*A+1, 2*c*B+2
            assert (one > zero) == (a > b)
            assert (one+zero)*(c-4) <= c*abs(one-zero)
            tests += 1
    print("Tuple counts on 81 tables and amplified comparisons", tests)


def boundary():
    # Two fillings for each seam. Include both bottom dispositions.
    cases = 0
    for blocks in range(1, 21):
        W, H = 5, 4*blocks+3
        for bit in (0, 1):
            seams = []
            for filled in (False, True):
                labels = {(W-1, 0): 0, (W, 0): 1}
                if bit:
                    labels[W, 1] = 0
                for i in range(1, blocks+1):
                    yc = 4*i
                    labels[W, yc] = 1
                    labels[W, yc-1] = labels[W, yc+1] = 0
                    if filled:
                        for dx in (-1, 1):
                            for dy in (-1, 0, 1):
                                labels[W+dx, yc+dy] = 0
                seam = tuple(labels.get((W, y), 2) for y in range(H+1))
                seams.append(seam)
                down = [(a == 1 and b == 0)-(a == 0 and b == 1)
                        for a, b in zip(seam, seam[1:])]
                assert sum(down) == bit and sum(map(abs, down)) == 2*blocks+bit
                votes = Counter()
                for x, y in product(range(2*W), range(H)):
                    a, b, c, d = [labels.get(v, 2) for v in
                                  ((x,y), (x+1,y), (x+1,y+1), (x,y+1))]
                    for u, v, w in ((a,b,c), (a,c,d)):
                        if len({u, v, w}) == 3:
                            votes[(x >= W) ^ ((v-u) % 3 == 2)] += 1
                assert votes[1]-votes[0] == 2*bit-1
                assert votes[0]+votes[1] == (1 if filled else 4*blocks+1)
                cases += 1
            assert seams[0] == seams[1]
    print("Same seam, different full populations on", cases, "boards")


def margins():
    # Rare single selected word. Duplication C=8 gives at least 1/2 margin.
    for n in (1, 4, 20, 100):
        C = 8
        H = 72*(C << n)
        for z in (0, 1):
            d = (2*z-1)*C
            total = 2*C+3
            assert F(abs(2*d-1), total) >= F(1, 2)
            assert F(total, 4*H*H) < F(1, 4**n)
    # Literal agreement bounds the population. Unanimous signed voting need not.
    for a, b in product(range(20), repeat=2):
        for lp, lm, rp, rm in ((a+1, a, 0, 0), (0, 0, b+1, b)):
            assert abs(rp+lm-lp-rm) == 1
        # Left negative, right positive; signed votes all one.
        lp, lm, rp, rm = 0, a, a+1, 0
        assert lp-lm+rp-rm == 1 and lp+rm == 0
    # Uniform fixed-width guess with a neutral coin gives an exact PP test.
    for one, zero in product(range(20), repeat=2):
        total = one+zero
        padded = 1 << total.bit_length()
        yes = 2*one + padded-total
        assert yes-padded == one-zero
    for L in range(2, 9):
        for M in (4*L, 4*L+1, 256, 512):
            assert F(2*M+3, 16*72*M) >= F(1, 576)
            for err in range(M//(4*L)+1):
                assert 2*L*(2*err+2) < 2*M+3
    print("Rare-event, literal-half, signed unanimity, padding and dense controls passed")


if __name__ == "__main__":
    powers()
    boundary()
    margins()
