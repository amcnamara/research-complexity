"""Check the permutation, stable partition and exact prefix test in pairs.md."""
from itertools import product


def evaluate(poly, x, f, mod):
    def multiply(a, b):
        p = 0
        while b:
            if b & 1:
                p ^= a
            a <<= 1
            if a >> f:
                a ^= mod
            b >>= 1
        return p

    value, power = 0, 1
    while poly:
        value ^= multiply(power, poly & ((1 << f) - 1))
        power = multiply(power, x)
        poly >>= f
    return value


def coordinate(f, j, high, column):
    # Polynomial bases of sizes 2, 4 and 16.
    mods = {1: 3, 2: 7, 4: 19}
    value = evaluate(high, column >> j, f, mods[f])
    return evaluate(value, column % (1 << j), j, mods[j])


def transpose(q, t):
    """Produce the actual order by adjacent exchanges. Integers track payloads
    for validation only. No comparison looks at an integer payload."""
    width = 2 * q * t
    payload = list(range(width))
    charged = 0
    r = t
    while r > 1:
        m = 2 * q * r
        for first in range(0, width, m):
            flags = [int(x % r >= r // 2) for x in range(m)]
            for _ in range(m):
                changed = False
                for i in range(m - 1):
                    if flags[i] > flags[i+1]:
                        flags[i], flags[i+1] = 0, 1
                        x = first + i
                        payload[x], payload[x+1] = payload[x+1], payload[x]
                        changed = True
                charged += 2 * m
                if not changed:
                    break
            assert flags == [0] * (m // 2) + [1] * (m // 2)
        r //= 2
    assert charged <= 4 * width ** 2
    assert payload == [row*t + col for col in range(t) for row in range(2*q)]
    return payload, charged


def checks(f, j, blocks):
    q = 1 << j
    t = q << f
    h = q * t
    order, charged = transpose(q, t)
    tests = []
    carries = []
    for u in range(blocks - 1):
        rho = (u ^ (u + 1)).bit_length()
        carries.append(rho)
        for col in range(t):
            diff = coordinate(f, j, ((1 << rho) - 1) << j, col)
            for row in range(q):
                a = order[2 * q * col + (row ^ diff)] + h * u
                b = order[2 * q * col + q + row] + h * u
                assert a % t == b % t == col
                assert coordinate(f, j, a // t, col) == coordinate(f, j, b // t, col)
                tests.append((a, b))
    assert sorted(y for _, y in tests) == list(range(h, h * blocks))
    assert sorted(x for x, _ in tests) == list(range(h * (blocks - 1)))
    assert tests[-1][1] == h * blocks - 1
    assert all(carries.count(length) == blocks >> length for length in set(carries))
    print("Widths, windows, comparisons, longest carry, two-way partition charge:",
          f, j, blocks, len(tests), max(carries), charged)
    return tests[:-1]


def tiny():
    # Build the candidate set by direct projection, without pairwise tests.
    labels = [(col, coordinate(1, 1, row, col)) for row in range(4) for col in range(4)]
    support = set()
    for seed in product(range(2), repeat=8):
        word = tuple(seed[2*c + z] for c, z in labels)
        support.add(word)
        support.add((*word[:-1], 1 - word[-1]))
    tests = checks(1, 1, 2)
    other = [*tests[:-1], (15, next(i for i in range(8) if labels[i] == labels[15]))]
    mismatch = false_pass = 0
    for word in product(range(2), repeat=16):
        assert (word in support) == all(word[x] == word[y] for x, y in tests)
        wrong = all(word[x] == word[y] for x, y in other)
        mismatch += wrong != (word in support)
        false_pass += wrong and word not in support
    assert false_pass and mismatch > false_pass
    print("Exact positives, wrong omission errors, false passes:", len(support), mismatch, false_pass)


if __name__ == "__main__":
    tiny()
    checks(4, 2, 1024)
    checks(4, 4, 8)
