"""Exact finite checks, independent of the earlier signed-law argument."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial, prod


def all_masks():
    # Every system of asserted subsets of active indices at three levels.
    # There are 12 incidence slots. Neither success nor monotonicity is assumed.
    sets = range(1, 8)
    slots = [(A, i) for A in sets for i in (1, 2, 4) if i & A]
    assert len(slots) == 12
    probs = {A: F(6, 11*A.bit_count()*comb(3, A.bit_count())) for A in sets}
    assert sum(probs.values()) == 1
    chains = [(x, x | y, 7) for x, y, _ in permutations((1, 2, 4))]
    tight = all_single = 0
    for word in range(1 << len(slots)):
        fired = [0]*8
        for b, (A, i) in enumerate(slots):
            if word >> b & 1:
                fired[A] |= i
        single = [A for A in sets if fired[A].bit_count() == 1]
        keep = [A for A in single
                if all(fired[B] & fired[A] for B in sets if A & B == A)]
        p = sum((probs[A] for A in keep), F(0))
        assert p <= F(6, 11)
        tight += p == F(6, 11)
        all_single += len(single) == 7
        count = 0
        for chain in chains:
            before = hits = 0
            for A in chain:
                hits += int(A in keep and fired[A] == A ^ before)
                before = A
            assert hits <= 1
            count += hits
        assert p == F(count, 11)
    assert all_single and tight
    print("Output systems", 2**len(slots), "tight", tight,
          "always unique without protection", all_single)


def exclusions():
    # Conditional probability of no required fair-edge conflict in (5).
    count = 0
    for N in range(1, 31):
        for s in range(N+1):
            for d in range(N+1):
                actual = sum(F(comb(d, j)*comb(N-d, s-j), comb(N, s)*2**j)
                             for j in range(min(s, d)+1))
                assert actual <= F(2*N-s, 2*N)**d
                count += 1
    print("Sample exclusion bounds", count)

    # A uniform order gives fair directions on disjoint pairs.
    for q in range(1, 5):
        counts = [0]*(1 << q)
        for p in permutations(range(2*q)):
            code = sum((p[2*i] < p[2*i+1]) << i for i in range(q))
            counts[code] += 1
        assert counts == [factorial(2*q)//(1 << q)]*(1 << q)


def exposure():
    # Exact avoidance calculation for (7), including a fresh failed literal
    # witness for a negative test. Agreement must hold for ALL subinsertions.
    m = 6
    full = (1 << m)-1
    count = 0
    for must_win in range(full+1):
        for must_lose in range(full+1):
            if must_win & must_lose:
                continue
            old = must_lose == 0
            sensitive = must_win if old else (must_lose & -must_lose)
            for subset in range(full+1):
                if subset & sensitive:
                    continue
                moved = subset
                while True:
                    now = not bool(moved & must_win) and (moved & must_lose == must_lose)
                    assert now == old
                    count += 1
                    if moved == 0:
                        break
                    moved = (moved-1) & subset
    print("All subinsertions avoiding designated names", count)
    # If selection sees the future subset, even a single chosen opponent
    # may be promoted with certainty. Fixed-beforehand odds are 1/m.
    moves = list(combinations(range(m), 1))
    assert sum(0 in move for move in moves) == 1
    assert all(move[0] in move for move in moves)


def interpolation():
    # Magnitudes of the derivative coefficients in (12).
    for d in range(1, 33):
        total = 0
        for i in range(1, d+1):
            mag = F(d*d, i*i)*prod(F(j*j, abs(j*j-i*i))
                                     for j in range(1, d+1) if i != j)
            assert mag == F(2*d*d*factorial(d)**2,
                            i*i*factorial(d-i)*factorial(d+i))
            total += mag
        assert total <= 4*d*d
    print("Derivative inequalities through degree 32")


if __name__ == "__main__":
    all_masks()
    exclusions()
    exposure()
    interpolation()
