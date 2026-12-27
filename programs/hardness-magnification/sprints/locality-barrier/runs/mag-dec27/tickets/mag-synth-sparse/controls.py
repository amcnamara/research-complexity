"""Finite controls for the decision transfer. No external data or packages."""

from collections import deque
from itertools import product


def check_blocks():
    # The labels need only separate positives. Test every map and every set.
    def passes(x, ys, f):
        return all(any(f[x] == f[y] and not (x ^ y) & bit for y in ys)
                   for bit in (1, 2))

    total = injective = false = 0
    for subset in range(16):
        ys = {x for x in range(4) if (subset >> x) & 1}
        for f in product(range(4), repeat=4):
            total += 1
            observed = {x for x in range(4) if passes(x, ys, f)}
            assert ys <= observed
            if len({f[y] for y in ys}) == len(ys):
                assert observed == ys
                injective += 1
            elif observed != ys:
                false += 1
    assert passes(1, {0, 3}, [0] * 4)
    print("maps × sets", total, "injective on positives", injective,
          "false positives for other maps", false)


def parity(x):
    return x.bit_count() % 2


def detector():
    # Three perfect matchings of two separate 4-vertex components.
    pairs = [p << r for pair in ((3, 12), (5, 10), (9, 6))
             for r in (0, 4) for p in pair]
    sample = [1, 16]
    words = range(256)

    def near(x):
        return tuple(parity(x & m) for m in pairs)

    kernel = {x for x in words if not any(near(x))}
    assert kernel == {0, 15, 240, 255}
    ys = {a ^ b ^ c for a, b, c in product((0, 15), (0, 240), (0, 1))}
    assert len({near(x) for x in ys}) < len(ys)

    def identifier(x):
        z = near(x) + tuple(parity(x & m) for m in sample)
        return z[0] ^ z[3] ^ z[6], z[12] ^ z[8], z[13] ^ z[2]

    assert len({identifier(x) for x in ys}) == len(ys)
    checks = [{(identifier(y), y & m) for y in ys} for m in (7, 56, 192)]
    accepted = {x for x in words
                if all((identifier(x), x & m) in ok
                       for m, ok in zip((7, 56, 192), checks))}
    assert accepted == ys
    print("detector kernel", sorted(kernel), "inputs", len(words),
          "accepted", len(accepted), "negatives sharing a label", len(words) - len(ys))


def masks():
    # Power mask in GF(16) = F2[X]/(X^4 + X + 1). Count with multiplicity.
    def multiply(u, v):
        r = 0
        for _ in range(4):
            if v & 1:
                r ^= u
            v >>= 1
            u <<= 1
            if u & 16:
                u ^= 19
        return r

    all_masks = []
    for a, b in product(range(16), repeat=2):
        power, mask = 1, 0
        for j in range(8):
            mask |= parity(b & power) << j
            power = multiply(power, a)
        all_masks.append(mask)
    n = len(all_masks)
    supports = range(1, 256)
    count = {s: sum(1 - 2 * parity(s & m) for m in all_masks)
             for s in supports}
    assert max(map(abs, count.values())) * 16 <= n * 7
    disjoint = 0
    for s, t in product(supports, repeat=2):
        if s & t:
            continue
        disjoint += 1
        hit = sum(not parity(s & m) and not parity(t & m) for m in all_masks)
        assert 4 * hit == n + count[s] + count[t] + count[s ^ t]
        assert 16 * hit <= 4 * n + 7 * n
    print("mask choices", n, "supports", len(count), "ordered disjoint pairs", disjoint)


def trees():
    # Explicit level capacities including the shortened final expansion.
    for b in range(2, 33):
        for z in range(2, 129):
            depths = deque([0])
            gates = pins = 0
            while len(depths) < z:
                depth = depths.popleft()
                degree = min(b, z - len(depths))
                depths.extend([depth + 1] * degree)
                gates += 1
                pins += degree
            assert gates == (z + b - 3) // (b - 1)
            assert pins == z + gates - 1
            assert b ** (max(depths) - 1) < z <= b ** max(depths)
    print("tree sizes checked", 31 * 127)


if __name__ == "__main__":
    check_blocks()
    detector()
    masks()
    trees()
