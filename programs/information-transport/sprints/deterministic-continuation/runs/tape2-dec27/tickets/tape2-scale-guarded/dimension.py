"""Check the elementary Hilbert-function bound in rank.md on every 4-bit family."""
from fractions import Fraction
from math import comb


def lower(degree, size):
    if size == 0:
        return Fraction(0)
    b = size.bit_length()-1
    left = sum(comb(b, j) for j in range(degree+1))
    right = sum(comb(b+1, j) for j in range(degree+1))
    return left + (right-left)*Fraction(size-2**b, 2**b)


def check(width):
    checks = 0
    for degree in range(width+1):
        masks = [a for a in range(1 << width) if a.bit_count() <= degree]
        rows = [sum(1 << j for j, a in enumerate(masks) if x & a == a)
                for x in range(1 << width)]
        bounds = [lower(degree, m) for m in range(len(rows)+1)]
        def visit(index, size, basis):
            nonlocal checks
            if index == len(rows):
                assert len(basis) >= bounds[size]
                checks += 1
                return
            visit(index+1, size, basis)
            vector = rows[index]
            while vector:
                pivot = vector.bit_length()-1
                if pivot not in basis:
                    visit(index+1, size+1, {**basis, pivot: vector})
                    return
                vector ^= basis[pivot]
            visit(index+1, size+1, basis)
        visit(0, 0, {})
        for dim in range(width+1):
            subcube = [x for x in range(2**dim) if x.bit_count() <= degree]
            assert bounds[2**dim] == len(subcube)
    assert checks == (width+1) * 2**(2**width)
    print('family-degree comparisons', checks)


if __name__ == '__main__':
    check(4)
