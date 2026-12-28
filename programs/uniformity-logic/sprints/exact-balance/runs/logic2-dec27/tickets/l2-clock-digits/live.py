"""Reproduce the two boundary encodings, the lifts, and the two rank minors."""
from fractions import Fraction
from itertools import product
from math import comb

from rows import apply, one, transfer
from schedules import D, N, CARRIES, DIGITS

PAIR = (1, 2)
BLOCKS = (PAIR*2, (2, 1, 1, 2))


def reduced(word, out):
    # Incoming contracts the row up through the last 1, before the final 2.
    if not out:
        assert word[-1] == 2
        word = (2,)+word[:-1]
    cols = []
    for init in ((1, 0, 0, 0), (0, 1, 1, 1)):
        x, y, a, b = apply(init, word, D if out else N, out)
        assert a == b == y
        cols.append((x, y))
    return tuple(zip(*cols))


def family(bits):
    k = len(bits)
    return PAIR*k + sum((BLOCKS[b] for b in bits), ()) + PAIR*(9*k)


def encoding():
    assert [reduced(w, True) for w in (*BLOCKS, PAIR)] == [
        ((22, 117), (26, 139)), ((35, 100), (40, 115)), ((2, 9), (2, 11))]
    assert [reduced(w, False) for w in (*BLOCKS, PAIR)] == [
        ((9, 80), (10, 89)), ((3, 56), (4, 75)), ((1, 8), (1, 9))]
    for k in range(1, 9):
        for out in (False, True):
            values = set()
            for bits in product((0, 1), repeat=k):
                w = family(bits)
                base = PAIR*k if out else (PAIR*k)[:-1]
                x, y, a, b = apply((1,)*4, base, D if out else N, out)
                assert a == b == y and 1 <= min(x, y) <= max(x, y) <= 16**k
                for token in [BLOCKS[z] for z in bits]+[PAIR]*(9*k):
                    (a, b), (c, d) = reduced(token, out)
                    x, y = a*x+b*y, c*x+d*y
                answer = x+(3 if out else 9)*y
                assert one(w, out) == answer
                values.add(answer)
            assert len(values) == 2**k
    print("incoming and outgoing readouts injective through k=8")


def prefixes(x, w, nearest=True):
    offset = Fraction(1, 2) if nearest else 0
    return tuple((i*x + offset)//1 for i in range(w+1))


def check_array(rows, pairs):
    w = len(rows)
    assert len(pairs) == w-1
    carries = []
    for row in rows:
        assert len(row) == w+1
        assert all(v-u in DIGITS for u, v in zip(row, row[1:]))
    for u, v, (p, q) in zip(rows[:-1], rows[1:], pairs, strict=True):
        c = tuple(p*a-q*b for a, b in zip(u, v))
        assert all(a in CARRIES for a in c)
        carries.append(c)
    return carries


def lift(word, j, doubled=False):
    w = len(word)
    rows, pairs = [None]*w, [None]*(w-1)
    assert all(sorted(word[i:i+2]) == [1, 2][:len(word[i:i+2])]
               for i in range(0, w, 2))
    total = [0]
    for a in word:
        total.append(total[-1]+a)
    rows[j] = tuple(total)
    x = Fraction(3, 2)
    for i in reversed(range(j)):
        pairs[i] = N if x < 2 else D
        p, q = pairs[i]
        x = x*q/p
        rows[i] = prefixes(x, w)
    x = Fraction(3, 2)
    for i in range(j, w-1):
        if doubled and i == j:
            pairs[i] = D
            x = Fraction(3)
            rows[i+1] = tuple(2*t for t in total)
        else:
            pairs[i] = D if x < 3 else N
            p, q = pairs[i]
            x = x*p/q
            rows[i+1] = prefixes(x, w)
    check_array(rows, pairs)


def row_minor():
    for m in range(1, 6):
        src = [sum(((2, 1) if b else PAIR for b in bits), ())
               for bits in product((0, 1), repeat=2*m) if sum(bits) == m]
        assert len(src) == comb(2*m, m)
        dst = [tuple(2*x for x in u) for u in src]
        for i, u in enumerate(src):
            for j, v in enumerate(dst):
                assert transfer(u, v) == 4*(i == j)
            lift(u, m, True)
    for bits in product((0, 1), repeat=2):
        word = family(bits)
        for i in range(len(word)):
            lift(word, i)
            if i+1 < len(word):
                lift(word, i, True)
    for w in range(14, 35):
        lift((PAIR*w)[:w], 1)
    print("row minor through order 252, all placements checked for k=2")


def column(left, right, pairs):
    count = 0
    for x in DIGITS:
        for a, b, (p, q) in zip(left, right, pairs, strict=True):
            x, r = divmod(p*x + a-b, q)
            if r or x not in DIGITS:
                break
        else:
            count += 1
    return count


def column_minor():
    for w in range(2, 16):
        x = Fraction(1)
        rows, pairs = [prefixes(x, w, False)], []
        for _ in range(w-1):
            pair = D if x <= 3 else N
            pairs.append(pair)
            x = x*pair[0]/pair[1]
            rows.append(prefixes(x, w, False))
        carry = check_array(rows, pairs)
        free = [i for i, pair in enumerate(pairs) if pair == D][:-3]
        offsets = []
        for bits in product((0, 1), repeat=len(free)):
            change = [0]*(w-1)
            for i, bit in zip(free, bits):
                change[i] = bit
            assert all(a+b in CARRIES for arow, b in zip(carry, change) for a in arow)
            offsets.append(change)
        for j in range(w):
            left = [tuple(a[j]+d for a, d in zip(carry, t)) for t in offsets]
            right = [tuple(a[j+1]+d for a, d in zip(carry, t)) for t in offsets]
            for i, a in enumerate(left):
                for k, b in enumerate(right):
                    assert (column(a, b, pairs) != 0) == (i == k)
    print("every column at sides 2 through 15, last minor order", len(offsets))


if __name__ == "__main__":
    encoding()
    row_minor()
    column_minor()
