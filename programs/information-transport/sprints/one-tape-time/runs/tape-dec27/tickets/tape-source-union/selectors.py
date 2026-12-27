"""Exact finite checks for counts.md."""

from fractions import Fraction as F
from math import prod


def round_up(x):
    assert 0 < x <= 1
    q = F(1)
    while q / 2 >= x:
        q /= 2
    return q


def check(n):
    a = n // 4
    nodes = [0, 1] + [16*i*i for i in range(1, a+1)]
    scale = prod(-x for x in nodes[1:])
    w = {x: F(scale, prod(x-y for y in nodes if y != x)) for x in nodes}
    q = {x: round_up(w[x]/2) if w[x] > 0 else F(1, 64*n) for x in nodes[1:]}
    cursor = F(0)
    for size in sorted(q.values(), reverse=True):
        assert (cursor/size).denominator == 1
        cursor += size
    assert 2*sum(nodes) < n**3
    assert cursor < F(1, 3)
    q[0] = 1-cursor
    other = {x: q[x]-w[x]/2 for x in nodes}
    assert min(other.values()) >= 0 and sum(other.values()) == 1
    assert (other[1]-q[1])/2 > F(1, 4)
    assert 1-other[0] == cursor+F(1, 2)
    for j in range(a+1):
        assert sum((q[x]-other[x])*x**j for x in nodes) == 0
    assert F(max(nodes), n**3)**(a+1) < F(1, 2**n)
    print(n, 2*sum(nodes), float(cursor), float(1-other[0]))


if __name__ == "__main__":
    for length in (64, 128, 256):
        check(length)
