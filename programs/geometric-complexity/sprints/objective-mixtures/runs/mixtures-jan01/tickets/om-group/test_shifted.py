"""Exact small checks of the weighted fixing and row corrections in shifted.md."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def loss(i):
    return (i-1)*(i-2)//2


def bounds():
    for z in range(256, 4097):
        # Round the threshold up before evaluating the integer loss.
        assert 2048*loss((z+15)//16) >= z*z
    # H_2(1/16) < 1/2 by clearing the logarithm.
    assert 16**16 < 2**8 * 15**15
    assert Fraction(1, 256)+Fraction(1, 2) < Fraction(5, 9)
    assert 3**5 < 2**8
    assert Fraction(3, 135)+Fraction(8, 15) == Fraction(5, 9)


def incidence():
    # All subsets of the columns, including restrictions which bias the
    # word and alter conditional failure rates.
    v = 4
    words = list(product((0, 1), repeat=v))
    masks = [(pair, 0) for pair in combinations(range(v), 2)]
    masks += [((0, 1, 2), 0), ((1, 2, 3), 1)]
    errors = [sum(1 << j for j, w in enumerate(words)
                  if loss(c+sum(w[i] for i in a))) for a, c in masks]
    worst = [max(sum(bool(e & (1 << j)) for e in errors)
                 for j in range(len(words)) if keep & (1 << j))
             for keep in range(1, 1 << len(words))]
    for keep, cap in enumerate(worst, 1):
        num = keep.bit_count()
        failed = [(e & keep).bit_count() for e in errors]
        assert sum(failed) <= num * cap
        for t in (1, 2, 3):
            omitted = sum(2*t*t*z > num for z in failed)
            assert omitted <= 2*t*t*cap
            # Among any t^2 surviving tests the union loses at most half.
            eligible = sorted((z for z in failed if 2*t*t*z <= num), reverse=True)
            assert 2*sum(eligible[:t*t]) <= num
    return len(worst)


def correction():
    # Include both mode bits as ordinary variable positions after complement.
    v = 7
    masks = [(s, c, Fraction(1+len(s), 3+c))
             for z in range(1, v+1) for s in combinations(range(v), z)
             for c in range(4)]
    extra = sum(w*(len(s)-1) for s, c, w in masks if c == 0)
    assert 0 <= extra <= v*sum(w for s, c, w in masks)
    for x in product((0, 1), repeat=v):
        raw = expanded = 0
        for s, c, w in masks:
            j = sum(x[i] for i in s)
            raw += w*loss(c+j)
            val = (loss(c)+(c-1)*j if c else sum(1-x[i] for i in s))
            val += sum(x[i]*x[k] for i, k in combinations(s, 2))
            assert val >= 0
            expanded += w*val
        assert expanded == raw+extra
    return len(masks)*2**v


if __name__ == "__main__":
    bounds()
    print("integer thresholds 256 through 4096 and fixing costs checked")
    print("conditional failure restrictions", incidence())
    print("mask cells in weighted expansions", correction())
