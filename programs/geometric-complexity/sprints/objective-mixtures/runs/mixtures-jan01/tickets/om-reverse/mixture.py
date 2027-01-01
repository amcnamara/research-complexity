"""Finite arithmetic for the fixed direct layout. The zero word is always a winner."""

from itertools import combinations
from math import comb


def test(r):
    labels = range(3 * r)
    masks = list(combinations(labels, r))
    rows = 0
    for a in masks:
        pairs = list(combinations(a, 2))
        genuine = {}
        # Coordinates s, t and v_i. Every omitted bit is invisible.
        for x in range(1 << (2 + len(labels))):
            s, t = x & 1, (x >> 1) & 1
            v = x >> 2
            hit = [v >> i & 1 for i in labels]
            tv = sum(t * hit[i] for i in a)
            sv = sum(s * hit[i] for i in a)
            vv = sum(hit[i] * hit[j] for i, j in pairs)
            loss = t - s * t - tv + sv + vv
            j = sum(hit[i] for i in a)
            h = s + 1 - t + j
            assert loss == (h - 1) * (h - 2) // 2 >= 0
            if (s, t) != (0, 1):
                assert loss == comb(j, 2) + (s - t) * j
            if x == 0:
                assert loss == 0
            if x in (0, 2):
                genuine[t] = loss
            rows += 1

        # At both impostors every pair coordinate is zero.
        for other in ("t", 0):
            y = {"s": 1, other: 1}
            assert y["s"] + y[other] - y.get(("s", other), 0) > 1
            fake = y.get("t", 0) - y.get(("s", "t"), 0)
            fake += sum(y.get(("s", i), 0) - y.get(("t", i), 0) for i in a)
            fake += sum(y.get(pair, 0) for pair in pairs)
            word = genuine[int(other == "t")]
            for endpoint in (0, 1):
                # Q = [0, e_(t,v_0) - e_(t,v_1)]
                sign = int(0 in a) - int(1 in a)
                deficit = int(sign == 1) - endpoint * sign
                assert fake + deficit == word + deficit >= 0

    # Two specified masks, common filler. Work at twice the mixture scale.
    u, v = ((0, *range(2, r + 1)), (1, *range(2, r + 1)))
    assert u in masks and v in masks
    signs = [int(0 in a) - int(1 in a) for a in (u, v)]
    assert signs == [1, -1] and sum(signs) == 0
    for endpoint in (0, 1):
        pure_sum = sum(int(d == 1) - endpoint * d for d in signs)
        assert pure_sum == 1  # twice Delta, both mixed deficits zero
    return rows


if __name__ == "__main__":
    for size in (1, 2, 3):
        print(f"r={size}: {test(size)} direct entries, duplicate columns and tie OK")
