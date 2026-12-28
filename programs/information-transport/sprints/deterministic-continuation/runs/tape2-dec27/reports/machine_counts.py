"""Finite checks for counting machines in the late layout test."""
from itertools import combinations, product
from fractions import Fraction


def projections():
    # All two-bit linear projections on four bits. Each pair collides 64 times.
    maps = [tuple(((a & x).bit_count() % 2)*2 + (b & x).bit_count() % 2
                  for x in range(16)) for a, b in product(range(16), repeat=2)]
    for x, y in combinations(range(16), 2):
        assert sum(row[x] == row[y] for row in maps) == 64
    tightest = 4
    families = 0
    for words in combinations(range(16), 4):
        best = max(len({row[w] for w in words}) for row in maps)
        tightest = min(tightest, best)
        assert best * 2 > len(words)
        families += 1
    return families, tightest


def packing():
    # Exhaust word lengths and two-part addresses, including the final word.
    cases = 0
    for d in range(3, 9):
        side = 2**d
        for m in range(d, d*side+1):
            chunk_count = (m+d-1)//d
            slots = 1 << chunk_count.bit_length()
            rows = side**2//(2*slots)
            assert rows and rows*slots == side**2//2
            assert slots >= 1+chunk_count and slots < 2*(1+chunk_count)
            if 2*m <= side**2//2:
                # One pair of data cells per column in the reserved half.
                for endpoint in (0, 2*m-1):
                    row, column = divmod(rows*slots+endpoint, side)
                    assert side//2 <= row < side and 0 <= column < side
            assert divmod(rows*slots-1, side) == (side//2-1, side-1)
            assert rows*slots <= side**2//2
            cases += 1
    return cases


def margins():
    # Real exponent loss, in units of Z. Test each floor and ceiling direction.
    cases = 0
    for i in (1, 2, 11, 64, 8192):
        for a in (1, 5, 1 << 35):
            for z in (33, 1 << 20, 1 << 130):
                charge = 64*i*4**i
                extra = (64*charge+z-1)//z
                for cost, hits in ((132, 4096), (396, 16384)):
                    gap = Fraction(1, 24) - Fraction(1, 256)
                    assert cost*i*a*z+charge-gap*(hits*i*a+extra)*z <= -20*i*a*z
                    cases += 1
    return cases


if __name__ == "__main__":
    print("families, minimum best image", projections())
    print("address sizes", packing())
    print("sampling margins", margins())
