"""Finite checks for the box indexed by a register stage."""
from fractions import Fraction as F
from itertools import combinations, product


def readings(data, payload, registers, current, mask, step):
    # Step None is G/2. Other values specify a payload index.
    terms = {i: 1 for i in data if mask >> i & 1}
    terms.update({i: -(1 << j) for j, i in enumerate(registers[current])})
    values = {}
    for i, a in terms.items():
        values[i, i] = F(a * a + (a if step is not None else 0), 2)
        if step is not None:
            values[tuple(sorted((i, payload[step])))] = -a
    for i, j in combinations(sorted(terms), 2):
        values[i, j] = terms[i] * terms[j]
    return values


def check():
    data = range(4)
    payload = (4, 5)
    registers = ((6, 7, 8), (9, 10, 11))
    n = 12
    bound = 4 * n * n
    masks = list(range(1 << len(data)))
    common = set(data) | set(payload)
    all_pairs = {(i, j) for i in range(n) for j in range(i, n)}
    d = len(data)
    scale = F(1, 4 * bound * len(all_pairs))
    guards = []
    count = 0
    for h, bits in enumerate(registers):
        active = common | set(bits)
        box = {(i, j): (-bound, bound) for i, j in all_pairs if i in active and j in active}
        lo = bits[0]
        for i in data:
            box[i, lo] = (-1, 0)
        box[lo, bits[1]] = (2, 2)
        guards.append(box)
        for mask, step in product(masks, (0, 1, None)):
            w = readings(data, payload, registers, h, mask, step)
            assert all(p in box for p in w)
            assert all(a <= w.get(p, 0) <= b for p, (a, b) in box.items())
            count += 1

    def point(path):
        z = {}
        for mask, bits in zip(path, registers):
            for i in data:
                z[i, bits[0]] = 2 * (mask >> i & 1) - 1
            z[bits[:2]] = F(mask.bit_count() - 1, 2)
        return z

    def low(box, z):
        return sum(min(a * z[p], b * z[p]) for p, (a, b) in box.items() if p in z)

    def toggle(h, path, x, y):
        assert not path[h] & x
        bits = {i for i in data if x >> i & 1} | {payload[y]}
        for j in range(h):
            value = (path[j] & x).bit_count()
            bits.update(b for t, b in enumerate(registers[j]) if value >> t & 1)
        u = registers[h][0]
        return {tuple(sorted((i, u))) for i in bits | {u}}

    moves = 0
    for h in range(2):
        for a, b in combinations(masks, 2):
            # Use a common prefix and arbitrary different suffixes where available.
            left, right = ((a, 1), (b, 9)) if h == 0 else ((13, a), (13, b))
            z, t = point(left), point(right)
            for path, pt in ((left, z), (right, t)):
                for j, (mask, box) in enumerate(zip(path, guards)):
                    assert low(box, pt) == -1
                    for step in (0, 1, None):
                        w = readings(data, payload, registers, j, mask, step)
                        assert sum(w.get(p, 0) * v for p, v in pt.items()) == -1
            mid = {p: (v + t[p]) * F(1, 2) for p, v in z.items()}
            assert low(guards[h], mid) == -1 + F((a ^ b).bit_count(), 2)
            for x, y in product(masks, range(2)):
                if x & b:
                    continue
                diff = toggle(h, right, x, y)
                w = readings(data, payload, registers, h, b, y)
                assert sum(w.get(p, 0) for p in diff) == 1
                for direction in (scale, -scale):
                    v = mid.copy()
                    for p in diff:
                        v[p] = v.get(p, 0) + direction
                    assert all(low(box, v) >= -1 for box in guards)
                    moves += 1
    return count, moves


if __name__ == "__main__":
    print("Checked elementary prices and feasible midpoint moves", check())
