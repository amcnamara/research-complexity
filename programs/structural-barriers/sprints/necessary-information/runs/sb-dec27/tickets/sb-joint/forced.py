"""The second family. Replays only the two explicit multisets in forced.md."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from templates import C, stars

A, B, D = list(range(7,15)), list(range(15,23)), list(range(23,32))
H, L = B[2:5], B[5:8]
O = A+B+D
cost = [F(29,6)]*5 + [F(29,12)]*2 + [4]*8 + [4,4] + [5]*3 + [3]*3 + [4]*9


def lift(part, bits):
    return set(part) | {D[i] for i in bits} | {A[i] for i in bits} | (
        {D[8]} if 1 in bits else set()) | ({B[0]} if 0 in bits else set())


def omission_classes(short):
    # (a,b,t) followed by multiplicity. a,b,t are the three independent bits.
    rows16 = 222 if short else 425
    for _ in range(rows16):
        yield 1, 1, 1, 0, 3
    index = 0
    for pattern, count in zip([(1,1,0), (1,0,1), (0,1,1), (0,0,0)],
                              (164,160,160,186) if short else (306,306,306,357)):
        for _ in range(count):
            j = 2 if index < (294 if short else 561) else 1
            yield *pattern, j+1, j
            index += 1


def absent(short):
    pointer = Counter()

    def cycle(options, n):
        assert 0 <= n <= len(options)
        key = tuple(options)
        v = {options[(pointer[key]+i) % len(options)] for i in range(n)}
        pointer[key] += n
        return v

    sz, sh = (4, 4) if short else (0, 0)
    for a, b, t, h, l in omission_classes(short):
        total = 16 if h == 0 else 15
        z = (total - 3*(a+b)-t-h-l)//2
        if sz and z == 2:
            sub = {6,7}
            sz -= 1
        else:
            sub = cycle(range(2,8), z)
        if sh and h == 2:
            pair = {H[1],H[2],L[2]}
            sh -= 1
        else:
            pair = cycle(H,h) | cycle(L,l)
        bits = sub | ({0} if a else set()) | ({1} if b else set())
        row = lift(pair | ({B[1]} if t else set()), bits)
        assert len(row) == total
        yield row
    assert sz == sh == 0


def block(short):
    k, length, m = (802,1696,32) if short else (1525,3225,61)
    full = [C | set(A)]*(8*m) + [C | set(B)]*(8*m)
    for i in D:
        full.extend([C | (set(D)-{i})]*m)
    empty = list(absent(short))
    special = lift({B[1],H[0],L[0],L[1]}, {2,3,4,5})
    rare = [t | special for t in stars] if short else []
    rows = full + empty + rare
    assert len(rows) == length and sum(cost) == 129
    assert all(sum(i in row for row in rows) == k for i in range(32))
    assert all(sum(cost[i] for i in row) == 61 for row in full+empty)
    assert all(sum(cost[i] for i in row) == F(123,2) for row in rare)
    assert min(map(len,rows)) == 15
    assert all(sum(i in row for row in full) == 8*m for i in O)
    assert all((A[j] in row) == (D[j] in row)
               for row in empty+rare for j in range(8))
    assert all((A[0] in row) == (B[0] in row) and
               (A[1] in row) == (D[8] in row) for row in empty+rare)
    signatures = Counter(tuple(i in row for row in rows) for i in range(32))
    print("width", k, "length", length, "group sizes", dict(Counter(signatures.values())))
    if not short:
        assert max(signatures.values()) == 7
        assert sum(v >= 6 for v in signatures.values()) == 1
    return rows


def main():
    block(True)
    block(False)
    # Every indicated length has one completion per row at the local bound.
    for j in (0,1,2,500):
        h, k = 1696+3225*j, 802+1525*j
        assert 129*k-61*h == 2 and k % 25 == 2
        assert (7*h+14)//15 <= k
        assert 11*(546+1037*j) < 7*(892+1700*j)
    # Covering the 11 full-tag rows forces the opposite type to spend heavily on C.
    for a, x in product(range(8),range(26)):
        if a+x == 15 and 25*a+8*x >= 175:
            assert x <= 11
    print("All full-tag and complementary incidences agree.")


if __name__ == "__main__":
    main()
