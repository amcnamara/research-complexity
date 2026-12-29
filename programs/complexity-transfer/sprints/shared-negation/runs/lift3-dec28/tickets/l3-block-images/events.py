"""Fixed toy check of the displayed pivot and list witnesses, after contraction.

Integers encode transformed row supports. No input, span oracle or random search.
"""
from collections import Counter
from itertools import product
from panels import dot, saturated

b, r, s, k, g, d = 2, 2, 2, 4, 5, 9
B = b + 2
Q = B + s
J = 3 * Q
P = J + k
starts = [P, P+r, P+2*r, P+2*r+B]
p = P + 2*r + 2*B
F, A = p, p+1
L = A+B
Z = L+1+g
end = Z+r
eta = end+g  # padded observed range ends before the tags
tau = eta+k
tally = Counter()


def bit(i):
    return 1 << i


def segment(start, stop):
    return bit(stop)-bit(start)


def units(start, stop):
    return [bit(i) for i in range(start, stop)]


def periodic(start, stop):
    return [sum(bit(i) for i in range(start+h, stop, d)) for h in range(d)]


lists = [units(J, P+k), periodic(P, p), units(p-k, A+k),
         periodic(A, Z), periodic(L, eta)]
assert all(len(e) <= d for e in lists)
assert all(not (any(x & bit(F) for x in e) and any(x & bit(L) for x in e))
           for e in lists)


def check_prefix(cols, surplus):
    # cols are the specific reduced pivots in the proof, in chronological order.
    l = len(cols)
    v = l+surplus
    assert all(x & segment(0, i+1) == bit(i) for i, x in enumerate(cols))
    tally["prefixes"] += 1
    if not surplus:
        return
    if l < P:
        phase = 0
    elif l <= p:
        phase = 1 if v <= p else 2
    elif l < L:
        phase = 3
    else:
        phase = 4
    tally["list"+str(phase)] += 1
    for i in range(l, v):
        # Cancel only the unit pivots prescribed for the periodic part.
        x, = [w for w in lists[phase] if w & bit(i)]
        if phase in (1, 3, 4):
            for j in range(l):
                if x & bit(j):
                    assert cols[j] & (bit(v)-1) == bit(j)
                    x ^= cols[j]
        assert x & (bit(v)-1) == bit(i)
    if l in (p, L) and surplus == 1:
        target = 2 if l == p else 4
        assert phase == target
        assert all(not (col & bit(l)) for col in cols)
        tally["old" if l == p else "exit"] += 1


def test(x, y, choice):
    # With two outside indices per factor, the two channels are the rows
    # of x or columns of y, possibly permuted from their outside type order.
    cols = []
    switches = []
    starts_for_q = [Q+2*i for i in range(Q)]
    for i, a in enumerate(starts_for_q):
        cols.append(bit(i) | bit(a))
        check_prefix(cols, 0)
    for i, a in enumerate(starts_for_q):
        for h in range(2):
            pick = (x[h] >> i & 1) if i < B else (i-B == h)
            slot = J + h + 2*(i >= B)
            cols.append(bit(a+h) | (bit(a+1) if h == 0 else 0)
                        | (bit(slot) if pick else 0))
            check_prefix(cols, 0)
    surplus = 0
    extra = []
    for h, first in enumerate(starts):
        width = r if h < 2 else B
        on = bit(J+h) | segment(first, first+width)
        off = bit(J+h) | bit(eta+h)
        col = on if choice >> h & 1 else off
        switches.append(col)
        cols.append(col)
        check_prefix(cols, surplus)
        if choice == 31:
            extra.append(on ^ off)
            surplus += 1
            check_prefix(cols, surplus)
    for h, first in enumerate(starts):
        for j in range(r if h < 2 else B):
            out = (bit(Z+j) if j == h else 0) if h < 2 else (bit(A+j) if y[h-2] >> j & 1 else 0)
            cols.append(bit(first+j) | out)
            check_prefix(cols, surplus)
    assert len(cols) == p
    surplus += 1  # tau
    check_prefix(cols, surplus)
    if extra:
        # Equal ON/OFF coefficients, then all P in that chain, gives a
        # zero-name, zero-tau image with a nonzero tag outside the union.
        for h, first in enumerate(starts):
            image = extra[h]
            for pos in range(first, first+(r if h < 2 else B)):
                image ^= cols[pos]
            assert not image & (bit(A)-1)
            assert image & segment(eta, tau) == bit(eta+h)
            tally["strict omissions"] += 1

    primaries = []
    for i, a in enumerate(starts_for_q):
        w = cols[i] ^ cols[a] ^ cols[a+1]
        for h, first in enumerate(starts):
            if w & bit(J+h):
                w ^= switches[h]
                if choice >> h & 1:
                    for pos in range(first, first+(r if h < 2 else B)):
                        w ^= cols[pos]
        assert w & (bit(A)-1) == bit(i)
        if i < B:
            expected = sum(bit(Z+h) for h in range(2) if choice >> h & 1 and x[h] >> i & 1)
        else:
            expected = y[i-B] << A if choice >> (i-B+2) & 1 else 0
        assert w & segment(A, end) == expected
        primaries.append(w)
    cols.append(bit(F))
    check_prefix(cols, surplus)
    for i in range(B):
        cols.append(primaries[i] ^ bit(i) ^ bit(A+i))
        check_prefix(cols, surplus)
    if choice in (15, 31):
        for j in range(s):
            w = primaries[B+j]
            for i in range(B):
                if y[j] >> i & 1:
                    w ^= cols[A+i]
            assert w == bit(B+j) | sum(dot(x[h], y[j]) << (Z+h) for h in range(r))
            tally["exit bits"] += r
    for j in range(L, end):
        cols.append(bit(j))
        check_prefix(cols, surplus)


if __name__ == "__main__":
    for i, j, S in product(range(r), range(s), range(1 << b)):
        x, y = saturated(r, b, s, i, j, S)
        for choice in [*range(16), 31]:
            test(x, y, choice)
    for i, j, t in product(range(r), range(s), range(b)):
        test([bit(t)*int(h == i) for h in range(r)],
             [bit(t)*int(h == j) for h in range(s)], 15)
    assert all(tally["list"+str(h)] for h in range(5))
    print(sorted(tally.items()))
