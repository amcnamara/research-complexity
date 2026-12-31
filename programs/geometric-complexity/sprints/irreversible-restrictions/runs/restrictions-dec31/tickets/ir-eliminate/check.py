"""Exact stress tests for the one-cone argument. No external packages."""
from itertools import product


def route(r, s, depth):
    # Return leaf index, leaf mass and the strict count among all splitters.
    # Zero siblings have both inputs and all three comparison gaps zero.
    index = count = 0
    for _ in range(depth):
        left = max(r - s, 0)
        right = left - (r - s)
        count += (r != s) + (left != s) + (right != r)
        assert (left == 0 or right == 0) and left + right <= r + s
        index = 2 * index + int(right > 0)
        v, w = (left, s) if left > 0 else (right, r)
        r, s = min(v, w), v - min(v, w)
    return index, r + s, count


def check_routes(depth):
    largest = 0
    for i in range(2**depth):
        x, y = 1, 2
        for j in range(depth):
            x, y = (x, 2 * x + y) if (i >> j) & 1 else (2 * x + y, x)
        leaf, mass, strict = route(x, y, depth)
        assert (leaf, mass) == (i, 3) and strict <= 3 * depth
        largest = max(largest, strict)
    assert route(0, 0, depth)[1:] == (0, 0)
    print(f"{2**depth} distinct leaf witnesses, worst splitter count {largest}")


def check_caps():
    count = 0
    for b in product(range(-2, 3), repeat=3):
        p = [max(i, 0) for i in b]
        for a in range(-8, 9):
            t = a + sum(p)
            d = max(t, 0)
            for bits in product((0, 1), repeat=3):
                penalties = [u - v * i for i, u, v in zip(b, p, bits)]
                assert max(0, t - sum(penalties)) == max(
                    0, d - sum(min(i, 2 * d) for i in penalties)
                )
                count += 1
    print(f"{count} fixed-word cap identities")


def select(flag, x, y):
    return (max(x, y), x, y)[flag]


def test_two(flags, u, a, b, pulse):
    # One retained bit, one removed bit. Common denominator 256 for
    # the two branch values. Minima use negation on both slots.
    pos, threshold, plus, minus, seed, *tail = flags
    p = select(pos, b, 0)
    t = a + p
    d = select(threshold, t, 0)
    cp = -select(plus, -p, -2 * d)
    cn = -select(minus, b - p, -2 * d)
    r = -select(seed, t - d, -p)
    s = d - t - r
    # Four leaves, three splitters with three comparisons each.
    pairs = [(r, s)]
    for j in range(3):
        r, s = pairs.pop(0)
        l, lmin, rmin = tail[3 * j:3 * j + 3]
        left = select(l, r - s, 0)
        right = left - (r - s)
        for z, w, op in ((left, s, lmin), (right, r, rmin)):
            v = -select(op, -z, -w)
            pairs.append((v, z - v))
    k0, k1, root = tail[9:]
    scale = 256
    i, j, k, l = [pulse * (x + y) for x, y in pairs]
    h0 = select(k0, u * scale + i - j, 0) - i - 3 * (i + j)
    h1 = select(k1, (u + cp - cn) * scale + k - l, 0) - k - 3 * (k + l)
    return select(root, h0, (d - cp) * scale + h1)


def check_two():
    # For the small pulse test we enumerate every choice in the two
    # cores and root against single and double simultaneous changes of
    # controllers. The independent zero-scale test covers ALL patterns.
    prices = [(0, 1, 0), (1, 3, 0), (-1, 3, 0), (1, -1, -1),
              (-2, -1, 2), (2, -1, -2), (-1, 1, 1)]
    prices += list(product(range(-2, 3), repeat=3))

    def agrees(flags, pulse):
        return all(test_two(flags, u, a, b, pulse) ==
                   256 * max(0, u, a, a + u + b) for u, a, b in prices)

    assert agrees([0] * 17, 1)
    static = pulses = 0
    for core in product(range(3), repeat=3):
        if not any(core):
            continue
        # At zero scale the entire pulse tree disappears for all fixes.
        for ctl in product(range(3), repeat=4):
            flags = list(ctl) + [0] * 10 + list(core)
            assert not agrees(flags, 0), flags
            static += 1
        for i in range(14):
            for j in range(i, 14):
                for a, b in product((1, 2), repeat=2):
                    if i == j and a != b:
                        continue
                    flags = [0] * 14 + list(core)
                    flags[i], flags[j] = a, b
                    assert not agrees(flags, 1), flags
                    pulses += 1
        assert not agrees([0] * 14 + list(core), 1)
        pulses += 1
    print(f"{static} zero-scale and {pulses} positive-scale fix patterns rejected")


if __name__ == "__main__":
    check_routes(12)
    check_caps()
    check_two()
