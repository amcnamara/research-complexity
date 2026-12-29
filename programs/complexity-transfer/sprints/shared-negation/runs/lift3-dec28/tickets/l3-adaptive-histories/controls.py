"""Small exact controls for the claims on cofactor proofs and leaf menus."""
from itertools import product


def reset(mask, h):
    # Same exterior thresholds and NOTs for every choice of old demands.
    prefix = [True]
    for value in mask:
        prefix.append(prefix[-1] and value)
    z = []
    for i in reversed(range(h)):
        term = any(prefix[j] and all(z[h - 1 - b] or j >> b & 1
                                     for b in range(i + 1, h))
                   for j in range(1, 1 << h) if j >> i & 1)
        z.append(not term)
    a = sum(prefix) - 1
    assert all(z[h - 1 - b] != (a >> b & 1) for b in range(h))
    return z[-1]


def addressed(d=3, m=3, t=2, h=3):
    inputs = list(product(range(m), repeat=d))
    all_edges = (1 << (d * m)) - 1
    required = {x: sum(1 << (i * m + e) for i, e in enumerate(x)) for x in inputs}

    def high(supplied, left, right):
        return (supplied | left) == all_edges and (supplied | right) == all_edges

    # Each e is a shared AND of the two ports on each of t different leaves.
    for row in product(range(1, 4), repeat=t):
        assert all((port & 1) and (port & 2) for port in row) == (sum(row) == 3 * t)
    for mask in product((False, True), repeat=(1 << h) - 1):
        reset(mask, h)
    chain = [reset([i < a for i in range((1 << h) - 1)], h) for a in range(1 << h)]
    assert all(bit == (a % 2 == 0) for a, bit in enumerate(chain))
    odd = even = disjoint = trials = 0
    for x, y in product(inputs, repeat=2):
        a, b = required[x], required[y]
        px, py = all_edges ^ a, all_edges ^ b
        assert high(a, px, px) and high(b, py, py)
        assert high(a, py, py) == (x == y)
        distance = sum(i != j for i, j in zip(x, y, strict=True))
        assert (px ^ py).bit_count() == 2 * distance
        # Mixed left/right one-valued ports are exactly px and py.
        # Unpinned differing endpoints are doubled, so also offer zero.
        changed = px ^ py
        pin_left, pin_right = a & changed, b & changed
        assert pin_left | pin_right == changed and not pin_left & pin_right
        center = px & py
        common = px.bit_count() % 2
        assert common == py.bit_count() % 2
        # Check the surviving information coefficients after selecting
        # the common equation and one endpoint on every differing edge.
        survivors = all_edges ^ pin_left ^ pin_right
        assert not changed & survivors
        odd_sum = common ^ ((px & survivors).bit_count() % 2)
        assert odd_sum == distance % 2
        assert (center.bit_count() % 2 == common) == (not odd_sum)
        odd += odd_sum
        even += 1 - odd_sum
        disjoint += distance == d
        cost = t * (d + distance)
        for supplied in range(all_edges + 1):
            outcome = high(supplied, px, py)
            assert outcome == ((a | b) & supplied == a | b)
            assert not outcome or supplied.bit_count() * t >= cost
            trials += 1
        assert high(a | b, px, py) and (a | b).bit_count() * t == cost
        assert high(a, px, py) == (distance == 0)
        assert ((all_edges ^ px).bit_count() + (all_edges ^ py).bit_count()) * 2 * t == 4 * d * t
        for enabled, output in product(chain, (False, True)):
            for supplied in (a, b, a | b):
                b1 = not (enabled and high(supplied, px, py))
                b2 = not b1
                assert ((output and b1) or (output and b2)) == output
                assert b2 == (enabled and ((distance == 0) or supplied == a | b))
    assert odd and even and disjoint
    print("addressed words, odd pairs, even pairs, disjoint, supply trials, switches",
          len(inputs), odd, even, disjoint, trials, len(chain) - 1)


def splice():
    # Wires 0..3 are raw. Each OR takes one of its true children.
    # The last AND reuses the first OR both directly and through another gate.
    children = {4: (0, 1), 5: (2, 3), 6: (4, 5), 7: (4, 6), 8: (6, 7)}
    records = {}
    for x, y in product((0, 1), (2, 3)):
        proof = {**children, 4: (x,), 5: (y,)}
        used = sorted({x, y, *proof})
        for colors in product((False, True), repeat=len(used)):
            blue = dict(zip(used, colors, strict=True))
            cuts = [(blue[j], j) for i in proof for j in proof[i] if blue[i] != blue[j]]
            record = blue[8], frozenset(cuts)
            records.setdefault(record, []).append((blue, x, y, len(cuts)))
    total = both = repeated = hybrid = 0
    for (_, crossing), group in records.items():
        for left, right in product(group, repeat=2):
            values = {i: left[0].get(i) is False or right[0].get(i) is True
                      for i in range(4)}
            for i, (a, b) in children.items():
                values[i] = values[a] or values[b] if i <= 5 else values[a] and values[b]
            assert values[8]
            total += 1
            both += len({c for c, _ in crossing}) == 2
            repeated += left[3] > len(crossing) or right[3] > len(crossing)
            hybrid += (left[1] != right[1] and left[2] != right[2]
                       and values[left[1]] and not values[left[2]]
                       and not values[right[1]] and values[right[2]])
    assert both and repeated and hybrid
    print("merged pairs, bidirectional, repeated, new mixed support",
          total, both, repeated, hybrid)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    addressed()
    splice()
