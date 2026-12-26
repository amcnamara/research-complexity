"""Exact small comb check for the reciprocal obstruction. Standard library only."""

from functools import cache
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

delta = Q(1, 2**24)
h, n = 5, 21
assert h == n.bit_length() and n - 1 == 4*h
primes = [2, 3, 5, 7, 11]
t = Q(1, 13)


def entry(i, x, left, right, signed):
    """delta*H on the used slices. Unused third slices are identically zero."""
    if not signed:
        # All sites strictly within the ceiling. Adjacent terms share an index.
        return delta * Q(1 + (i*7 + x*11 + left*5 + right*13
                              + left*right*17 + x*left*3 + x*right*9) % 53, 64)
    j, k = divmod(i, h)
    fac = (-2*t, 2, 2, 2)[j] if k == 0 else 1
    if j == 3:
        fac *= primes[k]**x
    if i:
        fac *= (-1)**left if k else 2*left
    if i+1 < n-1:
        fac *= (-1)**right if k+1 < h else 2*(1-right)
    return Q(fac)


def series(a, xs, mask, signed):
    """Contract the single-parameter restriction, then take the power modulo u^(h+1)."""
    # Boundary indices are fair, using redundant copies at the two free ends.
    state = [[Q(1)] + [Q(0)]*h for _ in range(2)]
    for k, x in enumerate(xs):
        nxt = [[Q(0)]*(h+1) for _ in range(2)]
        for lft, rgt in product(range(2), repeat=2):
            y = entry(a+k, x, lft, rgt, signed) if mask >> k & 1 else Q(0)
            for j in range(k+1):
                nxt[rgt][j] += state[lft][j]/2
                nxt[rgt][j+1] += y*state[lft][j]/2
        state = nxt
    z = [(u+v)/2 for u, v in zip(*state)]
    assert z[0] == 1
    # 2 Z F' = -Z' F, F(0)=1 for F=Z^(-1/2).
    f = [Q(1)]
    for j in range(1, h+1):
        f.append(-sum((2*j-i)*z[i]*f[j-i] for i in range(1, j+1))/(2*j))
    return sum(f)


@cache
def piece(a, xs, signed):
    # Inclusion-exclusion imposes positive degree on every vertex of this interval.
    return sum((-1)**(len(xs)-mask.bit_count()) * series(a, xs, mask, signed)
               for mask in range(1 << len(xs)))


def multiplier(word, signed):
    xs = (0,)*(3*h) + word
    f = [Q(1)]
    for b in range(1, len(xs)+1):
        extra = sum(piece(a, xs[a:b], signed)*f[max(a-1, 0)]
                    for a in range(max(0, b-h), b))
        f.append(f[-1]+extra)
    return f[-1]


def check_rank(a):
    # Row independence by exact elimination over the rationals.
    pos = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(pos, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[pos], a[pivot] = a[pivot], a[pos]
        for i in range(pos+1, len(a)):
            ratio = a[i][j]/a[pos][j]
            a[i] = [x-ratio*y for x, y in zip(a[i], a[pos])]
        pos += 1
        if pos == len(a):
            break
    assert pos == len(a)


def assignments(indices):
    return [tuple(int(i in chosen) for i in range(h))
            for j in range(len(indices)+1) for chosen in combinations(indices, j)]


def main():
    for signed in (True, False):
        b = {x: multiplier(x, signed) for x in product(range(2), repeat=h)}
        if signed:
            assert all(v == -(1+t*prod(p**i for p, i in zip(primes, x))) for x, v in b.items())
        else:
            assert all(Q(99, 100) < v < 1 for v in b.values())
        count = 0
        for j in range(1, h//2+1):
            for left in combinations(range(h), j):
                right = tuple(i for i in range(h) if i not in left)
                for d in (1, 2):
                    check_rank([[b[tuple(u+v for u, v in zip(x, y))]**(-d)
                                 for y in assignments(right)] for x in assignments(left)])
                    count += 1
        print("specialization" if signed else "legal", len(b), "values,", count, "full ranks")


if __name__ == "__main__":
    main()
