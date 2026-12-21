"""Exhaustive small generator checks, using integers as binary vectors."""
from collections import Counter
from itertools import product
from math import comb


def check(m, rows):
    code = [0]
    for v in rows:
        code += [w ^ v for w in code]
    if len(set(code)) < len(code):
        return 0
    full = (1 << m)-1
    if not all(x & y for x in code[1:] for y in code[1:]):
        return 0
    dual_distance = min((s.bit_count() for s in range(1, full+1)
                         if all((s & r).bit_count() % 2 == 0 for r in rows)),
                        default=m+1)
    for s in range(full+1):
        if s.bit_count() < dual_distance:
            counts = Counter(w & s for w in code)
            assert len(counts) == 1 << s.bit_count()
            assert len(set(counts.values())) == 1
    for s in code[1:]:
        assert {u for u in code if u & s == u} == {0, s}
        assert {u for u in code if u & s == 0} == {0}
    return dual_distance


if __name__ == '__main__':
    stats = Counter(check(6, rows) for rows in product(range(64), repeat=3))
    print("3 by 6", stats)
    # All nonzero columns of height 3 once, then a repeated column.
    assert check(7, (85, 102, 120)) == 3
    assert check(8, (213, 102, 120)) == 2
    for m in range(128, 2049):
        k = m//5
        ball = sum(comb(m, j) for j in range(m//64+1))
        assert ball**8 < 2**m
        assert (2**(k+m) + 2**(2*k)*3**m + ball*2**(2*m-k)) < 4**m
    print("1921 exact union bounds")
