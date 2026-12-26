"""Replay the cover identity using exact masks and rational arithmetic."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, perm


@cache
def plain(c):
    """Generate signed cubes (positive mask, negative mask, sign) on c+1 by c."""
    def mask(r, holes):
        return sum(1 << (r*c+h) for h in holes)

    def hits(terms, row, holes):
        zero = mask(row, holes)
        return terms + [(p, n | zero, -w) for p, n, w in terms if not p & zero]

    def active(rows, holes):
        if len(holes) == 1:
            return [(sum(mask(r, holes) for r in rows), 0, 1)]
        mid = len(holes)//2
        L, R = holes[:mid], holes[mid:]
        result = []
        for choices in range(1 << len(rows)):
            left = [r for j, r in enumerate(rows) if choices >> j & 1]
            right = [r for r in rows if r not in left]
            if len(left) > len(L):
                child, side = left[:len(L)+1], L
            else:
                child, side = right[:len(R)+1], R
            terms = active(child, side)
            for r in rows:
                if r not in child:
                    terms = hits(terms, r, L if r in left else R)
            deny = sum(mask(r, L) for r in right)
            result += [(p, n | deny, w) for p, n, w in terms if not p & deny]
        return result

    # First empty row or all active.
    rows, holes = list(range(c+1)), list(range(c))
    terms = active(rows, holes) if c else []
    for i in rows:
        group = [(0, mask(i, holes), 1)]
        for r in range(i):
            group = hits(group, r, holes)
        terms += group
    empty, collision = 0, 0
    for p, n, w in terms:
        assert not (p & n) and abs(w) == 1
        if not p:
            assert any(n & mask(r, holes) == mask(r, holes) for r in rows)
            empty += 1
        else:
            assert any(sum(bool(p & mask(r, [h])) for r in rows) >= 2 for h in holes)
            collision += 1
    assert len(terms) <= 2**(6*(c+1))
    for board in range(1 << (c*(c+1))):
        assert sum(w for p, n, w in terms if board & p == p and not board & n) == 1
    print(f"cover holes={c} local boards={1 << (c*(c+1))} "
          f"empty terms={empty} collision terms={collision}")
    return tuple(terms)


@cache
def denominator(d, z, j):
    # Evaluate the signed subset expansion on a board with z empty ordinary holes.
    value = sum(F((-1)**k*comb(z, k)*factorial(j+k)*factorial(d-j-1),
                  factorial(j)*factorial(d+k)) for k in range(z+1))
    assert value == F(1, perm(d+z, j+1))
    return value


@cache
def correction(n, c, a, z, excess):
    d = n+c
    total = perm(a, c+1)*denominator(d, z, c)
    total += excess*sum(perm(a, j)*denominator(d, z, j) for j in range(c+1))
    return total == 1


@cache
def after_first(bits):
    # Realize the ordered pairs of pins in a marked line.
    first = bits & -bits
    return sum(bits >> j & 1 for j in range(first.bit_length(), bits.bit_length()))


def board_check(n, c):
    m = 2*n
    ordinary = (1 << (n-c))-1
    boards = classes = 0
    signs = set()
    for rows in combinations_with_replacement(range(1 << n), m):
        stripped = [r & ordinary for r in rows]
        cols = [sum(((r >> j) & 1) << i for i, r in enumerate(stripped))
                for j in range(n-c)]
        a = stripped.count(0)
        z = cols.count(0)
        excess = sum(map(after_first, cols))-sum(map(after_first, stripped))
        assert excess == n+c+z-a and correction(n, c, a, z, excess)
        signs.add((excess > 0)-(excess < 0))
        count = factorial(m)
        for r in set(rows):
            count //= factorial(rows.count(r))
        boards += count
        classes += 1
    assert boards == 2**(m*n)
    print(f"n={n} c={c} multisets={classes} boards={boards} correction signs={sorted(signs)}")


def expanded(n, c):
    """Check the fully composed sum directly on labeled boards."""
    m, s = 2*n, n-c
    for X in range(1 << (m*n)):
        A = [i for i in range(m) if not X & (((1 << s)-1) << (n*i))]
        z = sum(not any(X >> (n*i+j) & 1 for i in range(m)) for j in range(s))
        excess = sum(after_first(sum(((X >> (n*i+j)) & 1) << i for i in range(m)))
                     for j in range(s)) - sum(after_first((X >> (n*i)) & ((1 << s)-1))
                                            for i in range(m))
        cost = 0
        for j in range(c+1):
            # Multiplicities for ordered tuples, already evaluated on this input.
            count = sum(factorial(j) for _ in combinations(A, j))
            cost += excess*count*denominator(n+c, z, j)
        for rows in combinations(A, c+1):
            for i in rows:
                assert all(not (X >> (n*i+j) & 1) for j in range(s))
            board = sum(((X >> (n*i+s)) & ((1 << c)-1)) << (c*j)
                        for j, i in enumerate(rows))
            local = sum(w for pos, neg, w in plain(c)
                        if board & pos == pos and not board & neg)
            cost += local*factorial(c+1)*denominator(n+c, z, c)
        assert cost == 1
    print(f"n={n} c={c} labeled subset sums={1 << (m*n)}")


if __name__ == "__main__":
    for c in range(4):
        plain(c)
    for n in range(1, 5):
        for c in range(n+1):
            if n <= 2:
                expanded(n, c)
            board_check(n, c)
