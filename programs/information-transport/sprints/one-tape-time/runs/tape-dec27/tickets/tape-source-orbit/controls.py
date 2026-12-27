"""Finite incidence, address and integer checks. No language membership tests."""
from fractions import Fraction
from itertools import combinations, product
from math import isqrt


def periods():
    # Correct row and lane geometry, but n=16 is outside the threshold window.
    n, u, a = 16, 6, 3
    rows, cell = (1 << n) // n, 1 << u
    period = cell << a
    count = rows // period
    words = []
    for j in range(u, u+a):
        address = tuple(i ^ ((i >> j) & 1) for i in range(rows))
        assert all(address[address[i]] == i for i in range(rows))
        words.append(address)
    catalogue = {tuple(x[k*period:(k+1)*period] for k in range(count)) for x in words}
    assert len(catalogue) == 3
    for x, y in combinations(words, 2):
        # Only lane zero can disagree. Check every successive discrepancy
        # at a change of period, which suffices for every shorter interval.
        diff = [i for i in range(rows) if x[i] != y[i]]
        assert {i // period for i in diff} == set(range(count))
        assert all(i % period >= cell and x[i] ^ y[i] == 1 for i in diff)
        assert all((j-i)*n > cell*n for i, j in zip(diff, diff[1:])
                   if i // period != j // period)
        # Every ordered pair is handled by its two complementary masks.
        parts = [[z[i:i+period] for z in (x, y)] for i in range(0, rows, period)]
        choices = list(product(*parts))
        assert len(set(choices)) == 2**count
        both = 0
        for left, right in zip(choices, reversed(choices)):
            assert all((l, r) == (v, w) or (l, r) == (w, v)
                       for l, r, (v, w) in zip(left, right, parts))
            both += left not in catalogue and right not in catalogue
        assert both >= 2**count - 2*len(catalogue)
    # All one-bit shifts from a three-bit tag. Full replies on an interval
    # are fixed by its positions and the shifts in two consecutive cells.
    sizes = set()
    for z in range(2**a):
        w = (z+1) % (2**a)
        replies = {((b & z).bit_count() % 2, (b & w).bit_count() % 2) for b in range(2**a)}
        sizes.add(len(replies))
    assert sizes == {2, 4}
    print("3 shear pairs, 256 masks per pair, 2 or 4 possible shifts on adjacent cells")


def incidence():
    for assignment in product(range(4), repeat=4):
        # Each parent has any subset of the two possible branches.
        active = sum(bool(x) for x in assignment)
        together = sum(bool(x & y) for i, x in enumerate(assignment)
                       for j, y in enumerate(assignment) if i != j)
        assert 2*active <= 4+together
    for late, accepted in product((0, 1), range(8)):
        f = accepted.bit_count()
        c = 0 if late else f*(f-1)
        g = f if late else 0
        assert 6*f <= 6 + 3*c + 4*g
    print("256 overlaps and 16 early or late schedule patterns")

    # Incidence-only equality example. It makes no realization claim.
    parents = [set() for _ in range(3)]
    for i in range(3):
        parents[i].update((2*i, 2*i+1))
    for k, (i, j) in enumerate(combinations(range(3), 2)):
        pair = {6+2*k, 7+2*k}
        parents[i].update(pair)
        parents[j].update(pair)
    assert [len(z) for z in parents] == [6, 6, 6]
    for x, y in combinations(parents, 2):
        first, second = sorted(x & y)
        assert Fraction(len(x & y), 12) == Fraction(1, 6)
        for event in ({first}, {second}):
            fresh = sum(a in event and b in event for a, b in product(range(12), repeat=2))
            assert Fraction(fresh, 144) == Fraction(1, 12)**2
    print("abstract two-sided cover, 1/12 per event and 1/144 on two independent draws")


def budgets():
    checks = 0
    for n in (128, 256, 512, 1024, 2048, 4096):
        N = 1 << n
        M = N // n
        low, high = (1 << 21)*n**3, isqrt(N//n)
        for S in (low, isqrt(low*high), high):
            assert low <= S <= high and 64*n*S <= N
            r = S // (64*n*n)
            f, g = S.bit_length()-1, r.bit_length()-1
            K = g*r
            R = 1 << (K-1).bit_length()
            H = (2*f+6)*S+f+2
            D = 2*R
            assert 38*n*n*r + 11*n*n <= S
            assert M % (8*D) == 0 and M//(8*D) >= H+2
            limit = M//(8*(H+2))
            top = 1 << (limit.bit_length()-1)
            assert top >= D and 16*(H+2)*n*top > N
            checks += 1
    print(checks, "window checks up to floor(sqrt(N/n))")


if __name__ == "__main__":
    periods()
    incidence()
    budgets()
