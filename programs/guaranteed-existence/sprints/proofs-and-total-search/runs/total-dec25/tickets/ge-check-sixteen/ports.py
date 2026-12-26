"""Compare the shrinking arm's local moment law with reverse exposure.
For the optional link use full retained injections. Slot indices start at 0.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product


@cache
def fall(x, t):
    out = 1
    for j in range(t):
        out *= x-j
    return out


@cache
def cell(num, total, pos, neg):
    return F(fall(num, pos)*fall(total-num, neg), fall(total, pos+neg))


def reverse(n):
    # Fill the right ports first, then activate leftover rows with a formal
    # population delta. Record the two first left ports and first right port.
    counts = Counter()
    for rows in permutations(range(2*n), n):
        counts[tuple(rows.index(i) if i in rows else -1 for i in (0, 1))+(rows[0],)] += 1
    law = Counter()
    for (l, h, r), count in counts.items():
        for x, y in product((0, 1), repeat=2):
            if (l >= 0 and not x) or (h >= 0 and not y):
                continue
            pos = x+y-int(l >= 0)-int(h >= 0)
            law[x, y, l, h, r] += (F(count, fall(2*n, n))
                                     * cell(F(1, 2**n), n, pos, 2-x-y))
    return law


def direct(n):
    H = n+F(1, 2**n)
    axes = [range(-1, n), range(-1, n), range(-1, 2*n)]
    law = Counter()
    for x, y in product((0, 1), repeat=2):
        on = {i for i, b in enumerate((x, y)) if b}
        off = {0, 1}-on
        moments = {}
        for l, h, r in product(*axes):
            edges = {(a, b) for a, b in [(0, l), (1, h), (r, 0)] if min(a, b) >= 0}
            left = {i for i, _ in edges}
            right = {j for _, j in edges}
            v = F(0)
            if not off & left and len(edges) == len(left) == len(right):
                v = cell(H, 2*n, len(left | on), len(off))/fall(H, len(edges))
            moments[l, h, r] = v
        # Initially -1 means no prescribed edge. Subtract the disjoint
        # positive outcomes to make -1 mean unmatched in that coordinate.
        for i, axis in enumerate(axes):
            for key in moments:
                if key[i] == -1:
                    moments[key] -= sum(moments[key[:i]+(j,)+key[i+1:]]
                                        for j in axis if j >= 0)
        for key, value in moments.items():
            law[(x, y)+key] += value
    return law


def doubled(n):
    # At the preceding link the two right ports have the same activity
    # name as the first left port in the terminal link. Condition it to 1.
    c = n+F(1, 2**(n-1))
    total = n+c
    m = 3*n

    def prob(rows):
        return cell(c, 2*n, sum(i < 2*n for i in rows), 0)/fall(total, len(rows))

    both = {(a, b): prob((a, b)) for a, b in permutations(range(m), 2)}
    assert all(v >= 0 for v in both.values())
    for i in range(m):
        assert sum(both[i, j] for j in range(m) if j != i) == prob((i,))
        assert sum(both[j, i] for j in range(m) if j != i) == prob((i,))
    assert sum(both.values()) == 1
    return both


def terminal(n):
    law = direct(n)
    assert law == reverse(n) and sum(law.values()) == 1
    prev = doubled(n)
    delta = F(1, 2**n)
    panel = Counter()
    variation = cost = 0
    joint = 0
    for (x, y, l, h, r), w in law.items():
        if not w:
            continue
        assert r >= 0
        miss = (x and l == -1) or (y and h == -1)
        if not miss:
            assert w >= 0
        if x:
            joint += len(prev)
        else:
            joint += 1
        # Independent preceding left layer, conditional on x. Its
        # positive row kernel (or two inactive ports) has norm one.
        variation += abs(w)
        if miss:
            cost += abs(w)
        panel[x, int(l > 0), int(r > 0)] += w
    assert variation <= 1+3*delta and cost <= 3*delta
    assert panel[1, 0, 1] == delta/(2*n)
    assert panel[1, 0, 0] == F(1, 2*n)
    print("terminal", n, "joint records", joint, "variation", variation,
          "defect variation", cost, "mismatch", panel[1, 0, 1])
    return panel


def optional(n):
    size = fall(n+1, n)
    panel = Counter()
    for rows in permutations(range(n+1), n):
        for mask in range(1 << n):
            k = mask.bit_count()
            v = (-1)**(n-k)*F(n+1, n+1-k)/size
            left = int(any(i == 0 and mask >> j & 1 for j, i in enumerate(rows) if j))
            active = mask & 1
            right = int(active and rows[0] != 0)
            panel[active, left, right] += v
    assert sum(panel.values()) == 1
    assert all(not w for (x, l, r), w in panel.items() if (1-l) != x*(1-r))
    assert sum(w for (x, l, r), w in panel.items() if not x) == -F(1, n)
    print("optional", n, "variation", sum(map(abs, panel.values())), "mismatch zero")
    return panel


if __name__ == "__main__":
    for scale in (3, 4, 5):
        terminal(scale)
        optional(scale)
