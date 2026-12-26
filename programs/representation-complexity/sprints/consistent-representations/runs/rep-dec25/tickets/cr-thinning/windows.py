"""Exact mask and success-map checks. Use python3.13 -B windows.py."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cr-noise"))
from shells import I, J, O, apply, plus, times, toy


def compose(*maps):
    result = I
    for op in maps:
        x, y = apply(op, result[::2])
        z, w = apply(op, result[1::2])
        result = (x, z, y, w)
    return result


def outcomes(r):
    # Enumerate all masks for each clean explanation. A mark is denoted by 2.
    maps = {}
    for i, op in enumerate(toy()):
        bits = tuple(map(int, format(i, "06b")))
        for mask in product((0, 1), repeat=6):
            word = tuple(b if keep else 2 for b, keep in zip(bits, mask))
            coeff = r**sum(mask) * (1-r)**(6-sum(mask))
            maps[word] = plus(maps.get(word, O), times(coeff, op))
    return maps


def check(r):
    maps = outcomes(r)
    assert len(maps) == 3**6
    any_frame = O
    visible = O
    one_missing = O
    for key, op in maps.items():
        any_frame = plus(any_frame, op)
        if 2 not in key:
            visible = plus(visible, op)
        if key.count(2) == 1:
            one_missing = plus(one_missing, op)
    assert any_frame == J
    assert visible == times(r**6, J)
    assert one_missing == times(6*r**5*(1-r), J)
    separator = maps[(0,)*6]
    hit = compose(separator, visible, visible, separator)
    sigma = r**24/4
    assert hit == times(sigma, J)
    # A trial with one missing interior bit has two possible locations
    # at frame level. Neither contributes to the complete-window test.
    missing = times(2, compose(separator, one_missing, visible, separator))
    assert missing == times(12*r**23*(1-r)/4, J)
    fail = plus(J, times(-1, hit))
    clean = toy()
    count = 0
    for i, j in product(range(64), repeat=2):
        left, right = (maps[tuple(map(int, format(x, "06b")))] for x in (i, j))
        prob = sum(apply(compose(clean[i], clean[j]), (F(1, 2), F(1, 2))))
        assert compose(separator, left, right, separator) == times(sigma*prob, J)
        count += 1
    # Composite binomial map identities before revealing any specific failures.
    n = 7
    total = [O]*(n+1)
    for flags in product((0, 1), repeat=n):
        j = sum(flags)
        total[j] = plus(total[j], compose(*[(fail, hit)[b] for b in flags]))
    assert total == [times(comb(n, j)*sigma**j*(1-sigma)**(n-j), J) for j in range(n+1)]
    return count


if __name__ == "__main__":
    rates = (F(0), F(1, 100), F(1, 4), F(2, 3), F(1))
    print("visible two-frame interiors", sum(check(r) for r in rates))
    print("binomial map checks and single missing bit controls", len(rates))
