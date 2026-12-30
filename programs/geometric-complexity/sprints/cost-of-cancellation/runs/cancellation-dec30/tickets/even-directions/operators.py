"""Exact checks for the shifts and trit actions in alignment.md.

Represent a circulant by its first column. For the complement of the
fixed space, two columns give the same action iff they differ by a
constant. Use rational-free integer operations.
"""

from itertools import product
from math import gcd

H = 17


def col(k):
    return tuple(int(i == k % H) for i in range(H))


def lin(*terms):
    return tuple(sum(c*x[i] for c, x in terms) for i in range(H))


def add(a, b):
    return lin((1, a), (1, b))


def sub(a, b):
    return lin((1, a), (-1, b))


def mul(a, b):
    return tuple(sum(a[i]*b[j-i] for i in range(H)) for j in range(H))


def shifts():
    one, p, pinv = col(0), col(1), col(-1)
    c, d = sub(pinv, one), sub(p, one)
    assert mul(add(p, col(2)), c) == sub(one, col(2))
    assert mul(add(one, pinv), d) == sub(p, pinv)
    assert mul(d, c) == sub(add(one, one), add(p, pinv))
    used = {0, 1, 2, H-1}
    for j in range(3, 8):
        for k in (j, j+5):
            assert k not in used and gcd(H, k) == gcd(H, k-1) == 1
            used.add(k)
        a = lin(*((1, col(2-j+2*i)) for i in range(j-1)))
        b = lin(*(((-1)**i, col(1-j+i)) for i in range(2*j-1)))
        for pol in (a, b):
            assert all(pol[i] == pol[-i] for i in range(H))
            assert not any(pol[7:H-6])
        for sign in (1, -1):
            m = lin((sign, col(j)))
            r = lin((sign, one))
            # Identity (9) after clearing the denominator.
            assert mul(sub(r, b), add(p, m)) == mul(mul(a, d), sub(one, m))
    print(f"{len(used)} distinct shifts, ten signed polynomial identities")


def act(x, k):
    if k < 2:
        return 1, ((2*k+1-x[0] if x[0] in (k, k+1) else x[0]),) + x[1:]
    if k == 2:
        return (-1 if x[0] == 0 else 1), x
    return 1, tuple(x[(k-3-j) % len(x)] for j in range(len(x)))


def apply(x, ops):
    sign = 1
    for k in ops:
        c, x = act(x, k)
        sign *= c
    return sign, x


def action(d):
    words = list(product(range(3), repeat=d))
    for x in words:
        for k in range(5):
            assert apply(x, [k, k]) == (1, x)
        for i in range(d):
            roll = [4, 3]*i
            for k in range(3):
                op = roll+[k]+roll[::-1]
                c, y = act((x[i],), k)
                assert apply(x, op) == (c, x[:i]+y+x[i+1:])
    assert 18*d*(4*d+1)+2*d+1 <= 100*d*d
    print(f"d={d}, {len(words)} words, checked every conjugated local generator")


if __name__ == "__main__":
    shifts()
    for size in (3, 4, 5):
        action(size)
