"""Exact checks of the local tables in host.md. No optimization or cover search."""
from itertools import product

BITS = (0, 1)


def check_rows():
    total = 0
    for n in (4, 6, 8):
        for t in range(1, n - 1):
            m = n - t
            K = 3
            R = 2 * (m * m + 1) * K
            W = 2 * m * K
            for selector in BITS:
                # Order the within-row slots by increasing neighbor index.
                other_selectors = t - selector
                r = R // 2 if selector else K
                for cross in (0, -1, -W):
                    v = [(-R if selector else cross)] * other_selectors
                    v += [(cross if selector else 2*K)] * (n - 1 - other_selectors)
                    q = v[:]
                    q[0] += r
                    q[-1] += r
                    assert max(map(abs, q + v)) <= R
                    assert sum(q) - sum(v) == 2*r
                    # For a fixed row, the largest loss from erasing it
                    # occurs with each outside bit on iff its price is positive.
                    for row in product(BITS, repeat=n-1):
                        breaks = sum(a ^ b for a, b in zip(row, row[1:]))
                        if not breaks:
                            continue
                        loss = sum(a*c for a, c in zip(row, q))
                        for a, price in zip(row, v):
                            b = int(price > 0)
                            loss += price * (b - (a ^ b))
                        bound = R//2 if selector else R - (4*m-2)*K
                        assert breaks*R - loss >= bound > 0
                        total += 1
                    for price, a, b in product(set(v), BITS, BITS):
                        assert price * (a + b - (a ^ b)) == 2 * price * a * b
    return total


def false_tie():
    # Six rows. The first three are selectors. The third is constant one.
    # The first can take reward at neighbor 2 and disagree at neighbor 3.
    R = 20
    first = [1, 0, 0, 0, 0]
    mates = [0, 1, 0, 0, 0]
    pairs = [-R, -R, -1, -3, -5]
    coupled = sum(v*(a+b-(a^b)) for a, b, v in zip(first, mates, pairs))
    penalty = R * sum(a ^ b for a, b in zip(first, first[1:]))
    unsplit = R + R*first[0] + coupled - penalty
    split = R + R//2*(first[0]+first[-1]) + coupled - penalty
    assert unsplit == R and split == R//2
    return unsplit, split


if __name__ == "__main__":
    print("broken-row cases", check_rows())
    print("unsplit, split", false_tie())
