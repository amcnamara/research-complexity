"""Exact fixed-winner mixture checks. No optimization or linear system routines."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb

M = 4
LABELS = range(12)
POSITIONS = range(M)
MASKS = tuple(combinations(LABELS, 4))
PAIRS = tuple(combinations(LABELS, 2))
ORDERS = tuple(permutations(POSITIONS))


def trade(i, j, a, b):
    """The alternating difference on a box with one fixed fourth label."""
    out = Counter()
    for bits in product(range(2), repeat=3):
        u, v, w = bits
        key = ((i, 3)[u], (j, 7)[v], (a, 9)[w], b)
        out[key] += (-1) ** (u + v + w)
    return {key: value for key, value in out.items() if value}


def sign(mask):
    # Segment with direction e_{t v_1} - e_{t v_5}, numbering labels from 1.
    return int(0 in mask) - int(4 in mask)


def check_null(w):
    assert sum(w.values()) == 0
    for i in LABELS:
        assert sum(v for key, v in w.items() if i in key) == 0
    for i, j in PAIRS:
        assert sum(v for key, v in w.items() if i in key and j in key) == 0
    for val in (1, -1):
        assert sum(v for key, v in w.items() if sign(key) == val) == 0


def main():
    # Use unnormalized mixtures. The interior base has mass four per mask.
    # One such row and the perturbed rows have the same total mass and loss.
    delta = 4 * comb(10, 3)
    assert min(sum(4 for a in MASKS if sign(a) == side) for side in (1, -1)) == delta
    anchor = (0, 5, 9, 11)
    anchored = set()
    seen = set()
    fibres = set()
    n = 0
    for orders in product(ORDERS, repeat=2):
        raw = Counter()
        w = Counter()
        for i, j in permutations(POSITIONS, 2):
            mask = (i, 4 + j, 8 + int(orders[0][i] < orders[0][j]),
                    10 + int(orders[1][i] < orders[1][j]))
            raw[mask] += 1
            w.update(trade(*mask))
        w = {key: x for key, x in w.items() if x}
        check_null(w)
        fibres.add(tuple(sorted(w.items())))
        assert min(4 + w.get(key, 0) for key in MASKS) > 0
        for side in (1, -1):
            assert sum(x for key, x in raw.items() if sign(key) == side) == 3
        # In the second segment dictionary the normalized selection is constant.
        # On target slots the selected coefficient at the nearby row is 4+w.
        # Reusing it at the base gives alternative correction -w/delta.
        # On endpoint slots the selected and the alternative corrections are one.
        for key in MASKS:
            near = 4 + w.get(key, 0)
            low = raw[key] - w.get(key, 0)
            alternate_scaled = 4 - near
            assert raw[key] == low - alternate_scaled
        for side in (1, -1):
            avg = sum(x for key, x in raw.items() if sign(key) == side)
            nearby_avg = sum(4 + w.get(key, 0) for key in MASKS if sign(key) == side)
            endpoint_low = avg - (nearby_avg - delta)
            assert avg - 3 == endpoint_low - 3 == 0
        keep = all(order[0] < order[1] for order in orders)
        assert (anchor in raw) == keep
        zeros = set()
        for bank, order in enumerate(orders):
            for x in product(range(2), repeat=M):
                word = x + tuple(1 - z for z in x) + (
                    int(bank == 0), 0, int(bank == 1), 0)
                loss = 0
                for key in raw:
                    h = sum(word[i] for i in key)
                    loss += (h - 1) * (h - 2) // 2
                inv = sum(order[i] < order[j] and not x[i] and x[j]
                          for i, j in permutations(POSITIONS, 2))
                assert loss == 2 * inv
                if keep:
                    # Extra mass at the anchor leaves all prefix contacts.
                    h0 = sum(word[i] for i in anchor)
                    anchored_loss = loss + 1000 * ((h0 - 1) * (h0 - 2) // 2)
                    assert (anchored_loss == 0) == (inv == 0)
                if not loss:
                    zeros.add((bank, x))
                n += 1
        assert len(zeros) == 2 * (M + 1)
        seen.add(frozenset(zeros))
        if keep:
            anchored.add(frozenset(zeros))
    assert len(anchored) == (len(ORDERS) // 2) ** 2
    assert len(seen) == len(ORDERS) ** 2
    print(f"{len(seen)} orders ({len(anchored)} anchored), {n} words by order, {len(fibres)} distinct "
          f"equal-row perturbations, base subtraction {delta}/{4*len(MASKS)}")


if __name__ == "__main__":
    main()
