"""Finite checks of the unary obstruction, exact widths and table costs."""
from itertools import product
from random import Random


def ports(s, p):
    assert p[0] == p[s[0]] == 0 and s[0]
    # Directly use the two endpoint equalities, including both at loops.
    x = range(len(s))
    incoming = {v for v in x if s[p[v]] == v}
    outgoing = {v for v in x if p[s[v]] == v}
    q = len(incoming - outgoing)
    answers = (incoming ^ outgoing) - {0}
    assert len(answers) == 2 * q - 1
    return q, frozenset(v >= len(s) // 2 for v in answers)


def maps(m):
    n = 1 << m
    columns = [(0,) * n, (1,) * n]
    columns.extend(tuple(b ^ (x >> i & 1) for x in range(n))
                   for i in range(m) for b in (0, 1))
    for fs in product(columns, repeat=m):
        yield tuple(sum(z << j for j, z in enumerate(bits)) for bits in zip(*fs))


def min_widths(limit):
    result = {"any": {}, "blue": {}, "red": {1: 1, 2: 3}}
    for d in range(limit):
        result["any"][1 << d] = d + 1
        for b in range(d - 1):
            result["any"][(1 << d) - (1 << b)] = 2 * d - b
    result["blue"] = {q: m + 1 for q, m in result["any"].items()}
    return result


def exhaust(m):
    tables = list(maps(m))
    ps = [p for p in tables if p[0] == 0]
    assert len(set(tables)) == (2 * m + 2) ** m
    sets = {side: set() for side in min_widths(m)}
    valid = 0
    for s, p in product(tables, ps):
        if s[0] and p[s[0]] == 0:
            valid += 1
            q, colours = ports(s, p)
            sets["any"].add(q)
            if len(colours) == 1:
                sets["red" if True in colours else "blue"].add(q)
    for side, bounds in min_widths(m).items():
        assert sets[side] == {q for q, bound in bounds.items() if bound <= m}
    print("unary width", m, "valid pairs", valid, "sink counts", sets)


def check_constructions(max_width):
    verified = 0
    for side, sizes in min_widths(max_width).items():
        for q, m in sizes.items():
            if m > max_width:
                continue
            if side == "red" and q == 2:
                def pair(t):
                    return 5 | (t >> 2 << 1), (t & 2) << 1
            elif q & (q - 1) == 0:
                # S sets the low bit, P clears it. Force an extra zero for blue.
                def pair(t):
                    base = t & (2 * q - 2)
                    return base | 1, base
            else:
                a, b = q.bit_length(), (q & -q).bit_length() - 1
                h = a - b
                mask = (1 << h) - 1

                def pair(t):
                    z = (t >> (2 * h) & ((1 << b) - 1)) << (2 * h)
                    x, y = t >> h & mask, t & mask
                    return z | (1 << h) | x, z | (y << h)
            s, p = zip(*(pair(t) for t in range(1 << m)))
            r, colours = ports(s, p)
            assert r == q and (side == "any" or colours == {side == "red"})
            verified += 1
    print("minimum-width examples", verified, "up to width", max_width)


def synthesize(k, table):
    """Evaluate every gate as a bitset over all possible k-bit inputs."""
    assert k >= 2
    p = (k // 2).bit_length() - 1
    rows, cols = 1 << (k - p), 1 << p
    count = 2  # two constants
    one = (1 << (1 << k)) - 1

    def indicators(indices):
        nonlocal count
        masks = [one]
        for i in indices:
            x = sum(1 << j for j in range(1 << k) if j >> i & 1)
            count += 1 + 2 * len(masks)
            masks = [m & lit for m in masks for lit in (one ^ x, x)]
        return masks

    a = indicators(reversed(range(p, k)))
    b = indicators(reversed(range(p)))
    lookup = [0]
    for j in range(1, 1 << cols):
        low = j & -j
        lookup.append(lookup[j ^ low] | b[low.bit_length() - 1])
        count += 1
    result = 0
    for i, mask in enumerate(a):
        result |= mask & lookup[table >> (i * cols) & ((1 << cols) - 1)]
        count += 2
    assert result == table
    assert count == k + 4 * rows + 2 * cols + (1 << cols) - 3


if __name__ == "__main__":
    for width in range(1, 4):
        exhaust(width)
    check_constructions(10)
    rng = Random(20261228)
    for k in range(2, 13):
        cases = (range(1 << (1 << k)) if k <= 3
                 else [0, (1 << (1 << k)) - 1] + [rng.getrandbits(1 << k) for _ in range(14)])
        for table in cases:
            synthesize(k, table)
    print("all tables at arities 2 and 3, then 16 tables each at arities 4 to 12")
