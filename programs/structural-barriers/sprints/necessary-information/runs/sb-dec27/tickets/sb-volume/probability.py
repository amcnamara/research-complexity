"""Reproduce the fixed patterns, prefix expansion and simultaneous rank tests."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def subsets(values, start=1):
    for size in range(start, len(values)+1):
        yield from combinations(values, size)


def parity(vector, row):
    return (vector & row).bit_count() % 2


def total(vectors):
    out = 0
    for v in vectors:
        out ^= v
    return out


def prob(w):
    return prod(1 - F(1, 2**s) for s in range(1, w+1))


def errors(w, sides):
    both = lower = F(0)
    b = len(sides)
    for family in subsets(sides, 2):
        cost = F(2**w, 2**len(set().union(*family)))
        both += 2*(1-F(1, 2**w))*cost
        if len(family) % 2:
            lower += cost*F(2**len(family), 2**b)
    return both, lower


def check(w, sides):
    """Count global matrices row by row, using direct enumeration on each prefix."""
    b = len(sides)
    n = len(set().union(*sides))
    rows = range(2**n)
    initial = tuple(tuple(sum(2**x for x in part) for part in subsets(side))
                    for side in sides)
    assert all(len(L) == 2**w-1 for L in initial)

    def descend(s, spaces):
        if s == 0:
            return 1
        count = passed = 0
        for row in rows:
            reduced = tuple(tuple(x for x in space if not parity(x, row))
                            for space in spaces)
            if all(len(L) == 2**(s-1)-1 for L in reduced):
                passed += 1
                count += descend(s-1, reduced)
        # Separately evaluate the character expansion under this prefix.
        even = odd = circuits = odd_min = C = F(0)
        for values in product(*((0, *L) for L in spaces)):
            if total(values):
                continue
            selected = tuple(filter(bool, values))
            r = len(selected)
            if not r:
                continue
            normalized = F(1, (2**s-1)**r)
            C += F(1, 2**(s*r))
            if r % 2:
                odd += normalized
            else:
                even += normalized
            if all(total(J) for J in subsets(selected[:-1])):
                circuits += F(1, 2**(s*r))
                if r % 2:
                    odd_min += normalized
        base = (1-F(1, 2**s))**b
        assert F(passed, len(rows)) == base*(1+even-odd)
        assert C <= circuits*(1+C)
        assert odd <= odd_min*(1+even)
        return count

    joint = F(descend(w, initial), 2**(n*w))
    baseline = prob(w)**b
    both, lower = errors(w, sides)
    assert abs(joint-baseline) <= both
    assert joint >= baseline-lower
    return joint


def main():
    complete = tuple(combinations(range(4), 2))
    # Direct independent count in column order, across all 256 transmissions.
    good = [0]*7
    for columns in product(range(4), repeat=4):
        good[0] += 1
        for i, (a, b) in enumerate(complete, 1):
            if not columns[a] or not columns[b] or columns[a] == columns[b]:
                break
            good[i] += 1
    assert good == [256, 96, 48, 24, 12, 6, 0]
    assert check(2, complete) == 0 < F(3, 8)**6
    assert check(2, complete[:2]) == F(3, 16)
    assert check(2, (complete[0], complete[-1])) == prob(2)**2
    print("K4 prefix counts", good, "product", prob(2)**6)
    for sides in [((0, 1, 2), (2, 3, 4)), ((0, 1, 2), (1, 2, 3), (0, 2, 3)),
                  ((0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 1, 4))]:
        print("width 3", sides, check(3, sides))
    # One column shared by all, private tails. Condition on a nonzero shared column.
    for w in (14, 24, 64):
        b = 4
        sides = tuple((0, *range(1+i*(w-1), 1+(i+1)*(w-1))) for i in range(b))
        joint = (1-F(1, 2**w))*prob(w-1)**b
        both, lower = errors(w, sides)
        assert 0 < joint-prob(w)**b <= both < prob(w)**b
        assert 0 < lower < both
    print("shared-column estimates at 3 widths passed")


if __name__ == "__main__":
    main()
