"""Finite controls for the two separate cut witnesses and the positive law."""

from itertools import product
from math import comb


def cells():
    n = 0
    for m in range(1, 81):
        r = range((32*m+8)//9, 40*m//9+1)
        for x, y in product(r, repeat=2):
            for a in range(max(0, x+y-8*m), min(x, y)+1):
                b, c, e = x-a, y-a, 8*m-x-y+a
                s = max(min(a, e), min(b, c))
                assert 9*s >= 10*m
                assert 63*((s-m+6)//7) >= m
                n += 1
    print('balanced cell counts', n)


def active():
    # Compare any pair of distinct active stars in a joint partition cell.
    # Every departure from equality disables the second arm.
    n = 0
    for a, b in product(range(8), repeat=2):
        for cut in range(3):
            if (a >> cut & 1) or not (b >> cut & 1):
                continue
            for s, t in product(range(8), repeat=2):
                for other in range(3):
                    if (s >> other & 1) or not (t >> other & 1):
                        continue
                    for left, right, x, y in product(range(2), repeat=4):
                        answer = False
                        for p in (0, 1):
                            u = 1-p
                            first = (a, b)[x] if p else 0
                            second = (s, t)[y] if p else 0
                            ok = (first >> cut & 1) == (second >> other & 1)
                            answer |= (u <= left and p <= right and ok)
                        assert answer == bool(left or right and x == y)
                        n += 1
    print('active terminal configurations', n)


def hit():
    # Off-diagonal entries agree. On the diagonal the allowed outputs are
    # (0,0), (1,0) and (1,1). A sends its row, B sends its column.
    n = count = 0
    for diag in product(range(3), repeat=4):
        hits = [i for i in range(4) if diag[i] == 1]
        for common in range(1 << 12):
            rows = [int(v >= 1) << i for i, v in enumerate(diag)]
            cols = [int(v == 2) << i for i, v in enumerate(diag)]
            bits = common
            for i, j in product(range(4), repeat=2):
                if i != j:
                    rows[i] |= (bits & 1) << j
                    cols[j] |= (bits & 1) << i
                    bits >>= 1
            assert len({(rows[i], cols[i]) for i in hits}) == len(hits)
            n += 1
            count += len(hits)
    print('agreement matrices and hits', n, count)


def conflicts():
    # Candidate conflict graphs are cycles. Retain isolated selected paths.
    # Closed neighborhoods of every third designated candidate are disjoint.
    n = 0
    for k in range(1, 6):
        d = 3*k
        counts = [0]*(k+1)
        for mask in range(1 << d):
            on = {i for i in range(d) if mask >> i & 1}
            keep = {i for i in on if (i-1) % d not in on and (i+1) % d not in on}
            counts[sum(i % 3 == 0 for i in keep)] += 1
            n += 1
        assert counts == [comb(k, i)*7**(k-i) for i in range(k+1)]
    print('isolated subset draws', n)


def remove():
    # A finite set system with no four-member cover, in each direction.
    # This checks the removal argument on abstract exception sets only.
    for order in (range(64), reversed(range(64))):
        bad = [set(range(12)), set(range(8, 20))]
        bad.extend([{i} for i in order])
        remain = set(range(64))
        rounds = 0
        while True:
            chosen = next((s for s in bad if len(s & remain)*8 >= len(remain)), None)
            if not chosen:
                break
            remain -= chosen
            rounds += 1
        assert remain and all(len(s & remain)*8 < len(remain) for s in bad)
        assert rounds == 2 and len(remain) == 44


if __name__ == '__main__':
    cells()
    active()
    hit()
    conflicts()
    remove()
