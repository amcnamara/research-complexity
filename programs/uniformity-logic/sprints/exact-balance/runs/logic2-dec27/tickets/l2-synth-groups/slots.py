"""Checks of public residue masks and the common threshold substitution."""
from fractions import Fraction as F
from itertools import product


def rotate():
    # Two samples in each group. Cycle a width-two positive formula.
    # Count the difference between both completions for every group.
    cases = 0
    for J in range(2, 9):
        clause = [(1 << (2*g)) | (2 << (2*((g+1) % J))) for g in range(J)]
        space = 1 << (2*J)
        visits = [0]*J
        # Exhaust the unrotated formula, then average its cyclic translates.
        for word in range(space):
            if not any((word & t) == t for t in clause[:(J+1)//2]):
                for g in range(J):
                    if any(((word | (3 << (2*g))) & t) == t for t in clause[:(J+1)//2]):
                        visits[g] += 1
            else:
                for g in range(J):
                    if not any(((word & ~(3 << (2*g))) & t) == t for t in clause[:(J+1)//2]):
                        visits[g] += 1
        for pos in range(J):
            effect = sum(visits[(pos-i) % J] for i in range(J))
            assert effect <= 4*space
            cases += 1
    return cases


def masks():
    tests = 0
    for J in range(2, 11):
        n = 1 << J
        for t in range(n):
            counts = [[0]*J for _ in range(2)]
            # The length N itself is exceptional.
            for i in range(1, n):
                counts[(i & t).bit_count() % 2][(n+i) % J] += 1
            for sign in range(2):
                if not t and sign:
                    assert not sum(counts[sign])
                    continue
                assert sum(counts[sign]) >= n//2-1
                for b in (1, 2, 4):
                    rich = sum(x >= b+1 for x in counts[sign])
                    assert rich*((n+J-1)//J)+b*J >= n//2-1
                    if n >= 16*(b+1)*J:
                        assert 4*rich >= J
                    tests += 1
    return tests


def groups():
    cases = 0
    for J in range(2, 121):
        n = 1 << J
        for k in (1, 2, 4, 8):
            assert F(n+J-1, n*J) >= F((n+J-1)//J, n)
            p = F(1, 2**k)
            # Probability of no ordinary all-positive certificate.
            assert (1-p)**J <= 1/(J*p)
            # One ordinary reference from every group on a shared uniform word.
            assert F(1, 2)**J == F(1, n)
            cases += 1
    return cases


def substitute():
    count = 0
    for den in (12, 24, 48, 144, 288):
        for i, j in product(range(den+1), repeat=2):
            if 12*abs(i-j) > den:
                continue
            p, q = F(i, den), F(j, den)
            if p <= F(1, 3) or p >= F(2, 3):
                assert (q <= F(5, 12)) if p <= F(1, 3) else (q >= F(7, 12))
                assert F(1, 4*288)/(q-F(1, 2))**2 <= F(1, 8)
                count += 1
    lengths = set()
    for m in range(287, 4097):
        L = 2*m+287
        assert L <= 3*m and L not in lengths
        lengths.add(L)
    return count, len(lengths)


if __name__ == "__main__":
    print("cyclic positions and sign masks", rotate(), masks())
    print("separate schedules, powers and veto", groups())
    print("close promises and lengths", *substitute())
