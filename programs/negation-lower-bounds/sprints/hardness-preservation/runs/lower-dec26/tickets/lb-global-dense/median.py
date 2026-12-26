"""Check median ties, multiplicities, a nonzero cap and the conditioning pitfall."""
from fractions import Fraction
from itertools import combinations, permutations, product
from statistics import median_low


def subsets(xs):
    for n in range(1, len(xs) + 1):
        yield from combinations(xs, n)


def check(xs, ys, left, right):
    # A repeated word need not have the same mass as a distinct one.
    p = lambda x: (x & left).bit_count()
    q = lambda x: (right & ~x).bit_count()
    j = right.bit_count()
    Y = min(map(int.bit_count, xs))
    Z = max(map(int.bit_count, ys))
    a, b = median_low(map(p, xs)), median_low(map(q, ys))
    low_p = [x for x in xs if p(x) <= a]
    low_q = [y for y in ys if q(y) <= b]
    assert 2*len(low_p) >= len(xs) and 2*len(low_q) >= len(ys)
    assert 2*sum(p(x) >= a for x in xs) >= len(xs)
    assert 2*sum(q(y) >= b for y in ys) >= len(ys)
    # The promise masses on the full spaces are at most one, so
    # using mass one here gives the largest two restricted moments.
    U = Fraction(sum(map(p, low_q)), len(ys))
    V = Fraction(sum(map(q, low_p)), len(xs))
    assert U <= Z-j+b and V <= j-Y+a
    if 2*a <= U and 2*b <= V:
        assert U+V <= 2*(Z-Y)
        return True
    return False


def families():
    n = combined = 0
    for xs in subsets(range(8)):
        allowed = [y for y in range(8) if all(x & ~y for x in xs)]
        for ys in subsets(allowed):
            for i, repeat in product(range(8), range(2)):
                combined += check(xs + xs[:repeat], ys + ys[-1:]*repeat, i, 7^i)
                n += 1
    # Both medians are one, the low-half caps are two, equality holds
    # after combining. The unique positive one on the left is a witness.
    assert check([0b00011100], [0b01101110], 0b11110000, 0b00001111)
    return n, combined


def conditioning():
    for h in range(2, 6):
        r = 2*h - 1
        shore = list(combinations(range(r), h))
        plants = sum(0 in a and 0 in b for a, b in product(shore, repeat=2))
        mass = Fraction(plants, len(shore)**2)
        assert mass == Fraction(h, r)**2 > Fraction(1, 4)
        missing = total = 0
        for perm in permutations(range(r)):
            missing += perm[0] == 0
            total += 1
        rejection = Fraction(missing, total)
        assert rejection == Fraction(1, r)
        assert 1 - (1 - rejection) == Fraction(1, r)


if __name__ == "__main__":
    print("tables and combined cases:", families())
    conditioning()
    print("conditioning checks through h=5 passed")
