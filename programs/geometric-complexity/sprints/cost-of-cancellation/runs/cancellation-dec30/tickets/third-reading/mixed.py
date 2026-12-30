"""One common four-price matrix in each kernel on the box control."""
from fractions import Fraction as Q
from itertools import combinations, product


def gates(x):
    # Pair terms are free. Every other max contributes one physical row.
    d = len(x[0])
    shift = sum(max(0, a+b) for i, j in combinations(range(len(x)), 2)
                for a, b in zip(x[i], x[j]))
    s = [sum(col) for col in zip(*x)]
    forward = [max(shift+v, shift) for v in s]
    reverse = [max(shift-v, shift) for v in s]
    total = sum(forward)-d*shift
    other = sum(reverse)+sum(s)-d*shift
    again = max(total, other)               # tied with dependent response
    strict = max(1+again, total)           # strict, carrying the same response
    assert strict-1 == total == other == sum(max(v, 0) for v in s)
    return [shift, *forward, *reverse, again, strict]


def mixed(x):
    out = [0]*(2*len(x[0])+3)
    for mask in product((0, 1), repeat=len(x)):
        values = gates([v if bit else [0]*len(v) for v, bit in zip(x, mask)])
        sign = (-1)**(len(x)-sum(mask))
        out = [a+sign*b for a, b in zip(out, values)]
    return out


def probe(fn, p, block, cell, step):
    def read(h):
        x = [row.copy() for row in p]
        x[block][cell] += h
        return fn(x)
    return [(2*z-a-b)/step for z, a, b in zip(read(0), read(step), read(-step))]


def check(r, d=5):
    p = [[1]*d for _ in range(r-1)] + [[1-r]*d]
    zero = [[0]*d for _ in range(r)]
    count = 0
    for h, j in product(range(r), range(d)):
        unit = [-int(k == j) for k in range(d)]
        expected = [0, *unit, *unit, -1, -1]
        for t in (Q(1, 4), Q(1, 17)):
            assert probe(gates, p, h, j, t) == expected
            assert probe(mixed, p, h, j, t) == expected
            assert not any(probe(mixed, zero, h, j, t))
            count += 1
    print(r, "blocks,", count, "common columns, rank", d, "and rank 0 at the anchor")


if __name__ == "__main__":
    for r in (3, 4, 5):
        check(r)
