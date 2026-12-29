"""Finite checks of the common truth list and an adverse affine cover.
Only synthetic background records and binary vectors are used.
"""
from itertools import permutations
from math import perm


def mod(f, g):
    while f.bit_length() >= g.bit_length():
        f ^= g << (f.bit_length()-g.bit_length())
    return f


def modulus(t):
    for f in range(1 << t, 2 << t):
        if all(mod(f, g) for g in range(2, 1 << (1+t//2))):
            return f
    raise AssertionError("missing irreducible")


def mul(x, y, f):
    v = 0
    while y:
        if y & 1:
            v ^= x
        y >>= 1
        x <<= 1
    return mod(v, f)


def params(k, M, w):
    D = 7*(2*k-3)
    h = (8*M-1).bit_length()
    L = h if w == 1 else (1 << w)*h
    q = 1 << (8*M*D*w**L-1).bit_length()
    assert (2**w-1)**L*(8*M) <= (2**w)**L
    return D, h, L, q


def truth_vectors(k, M):
    """Reorder the linear sums over the second component for the full test."""
    D, h, L, q = params(k, M, 1)
    t = q.bit_length()-1
    f = modulus(t)
    assert q*q <= 6**(2*k)
    for x in range(q):
        powers = [1]
        for _ in range(D-1):
            powers.append(mul(x, powers[-1], f))
        rows = [sum(((v >> b) & 1) << i for i, v in enumerate(powers)) for b in range(t)]
        # Doubling in each basis direction yields dot products in binary order.
        words = [0]
        for row in rows:
            words = words + [z ^ row for z in words]
        for y in (0, 1, q//2, q-1):
            assert words[y] == sum(((v & y).bit_count() & 1) << i
                                   for i, v in enumerate(powers))
        yield from words


def record_order(k, index):
    orders = list(permutations((1, 2, 3)))
    out = []
    for _ in range(2*k):
        index, digit = divmod(index, 6)
        out.append(orders[digit])
    assert index == 0
    return out


def print_background(k, n, index, z):
    width = (k+n).bit_length()
    for j, names in enumerate(record_order(k, index)):
        slot = 0 if j < 3 else (z >> (7*(j-3))) & 127
        yield ("11" + "".join(format(n+i, f"0{width}b") for i in names)
               + "0" + format(slot, "07b")[::-1])


def check_record(k, n, index, z):
    width = (k+n).bit_length()
    orders = list(permutations((1, 2, 3)))
    recovered = word = 0
    for j, row in enumerate(print_background(k, n, index, z)):
        assert len(row) == 10+3*width and row[:2] == "11" and row[-8] == "0"
        names = tuple(int(row[2+h*width:2+(h+1)*width], 2)-n for h in range(3))
        recovered += orders.index(names) * 6**j
        if j < 3:
            assert row[-8:] == "00000000"
        else:
            word |= int(row[-7:][::-1], 2) << (7*(j-3))
    assert (recovered, word) == (index, z)


def basis(xs):
    pivots = {}
    for v in xs:
        while v:
            j = v.bit_length()-1
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return pivots


def affine_attack(group, width, rank):
    origin = group[0]
    span = basis(z ^ origin for z in group)
    assert len(span) <= len(group)-1 <= width-rank
    for z in group:
        v = z ^ origin
        while v:
            v ^= span[v.bit_length()-1]
        assert v == 0


def run():
    k, M = 4, 2
    D, h, L, q = params(k, M, 1)
    masks = ((1, 2, 4, 8), (3, 6, 12, 24), (5, 10, 20, 40), (1, 2, 3))
    ranks = [len(basis(row)) for row in masks]
    assert ranks == [h, h, h, 2]
    hits = [0]*len(masks)
    joint = zero = size = 0
    target = []
    for index, z in enumerate(truth_vectors(k, M)):
        if index < 200 or index % 8191 == 0 or index == q*q-1:
            check_record(k, 3, index, z)
        if index < 2*(7*k+1):
            target.append(z << 21)  # include the initial three successor tables
        hit0 = (z & 15) == 0
        hit1 = (z & 31) in (0, 31)
        hit2 = (z & 63) in (0, 21, 42, 63)
        hit3 = (z & 3) == 0
        if index % 257 == 0:
            assert [hit0, hit1, hit2, hit3] == [
                all((z & m).bit_count() % 2 == 0 for m in eq) for eq in masks]
        hits[0] += hit0
        hits[1] += hit1
        hits[2] += hit2
        hits[3] += hit3
        joint += hit0 or hit1
        zero += z == 0
        size += 1
    assert size == q*q
    for r, count in zip(ranks, hits):
        assert abs(count-size//(1 << r)) <= q*(D-1)
    assert all(4*M*t <= size for t in hits[:3]) and 4*joint <= size
    assert 0 < zero < size and zero >= q
    # Arbitrary padded truth vectors, including repeats and lower arities.
    g = 7*k+1
    for group in (target[:g], target[g:], [0]*g, [1 << i for i in range(g)]):
        affine_attack(group, 14*k, 7*k)
    for j in range(3, 100):
        Z = sum(perm(j, a) for a in range(4))
        F = 1+2*j+8*perm(j, 2)+128*perm(j, 3)
        assert 128*Z <= F*(1+12/j)
    for w in (1, 2, 3, 7):
        for bound in (1, 2, 17, 64):
            params(400, bound, w)
    print("D, h, q, list length", D, h, q, size)
    print("ranks, hits, first two combined", ranks, hits, joint)
    print("all zero truth hits", zero, "four affine covers checked at size", g)


if __name__ == "__main__":
    run()
