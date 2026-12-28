"""Finite identities and controls for ties.md, timer.md and prefix.md."""

from itertools import permutations, product
from math import comb


def sign_and_cuts():
    edges = skips = pairs = 0
    for s in range(2, 19):
        mass = 0
        for z, _, x, col in product(range(s), repeat=4):
            nxt = (x + 1) % s
            right = (col + 1) % s
            assert (z == x) == ((z + 1) % s == nxt)
            if z == x:
                assert (col < nxt) - (col < x) == (x == col) - (nxt == 0)
                assert (right > x) - (col > x) == (x == col) - (right == 0)
                mass += col == 0
            pairs += 1
        assert mass == s * s
        for i, j, b in product(range(s), repeat=3):
            if j == (i + 1) % s:
                assert (j <= b) == (i < b) + (j == 0)
                edges += 1
            if i < b < j:
                assert (j <= b) != (i < b) + (j == 0)
                skips += 1
    return pairs, edges, skips


def hidden_cycles():
    tests = 0
    for n in range(2, 8):
        for v in permutations(range(n)):
            # Membership in a component avoiding zero is invariant.
            current = 0
            inside = {current}
            for _ in range(n):
                current = v[current]
                inside.add(current)
            outside = set(range(n)) - inside
            if not outside:
                continue
            assert all((x in outside) == (v[x] in outside) for x in range(n))
            # Summing the vertical sign over their tied classes gives zero.
            # Each of the distinct X anchors forces one zero horizontally.
            assert sum(v[x] == 0 for x in outside) == 0 < len(outside)
            tests += 1
    return tests


def exchanged_targets():
    total = 0
    for size in range(4, 25):
        for a in range(1, size):
            for b in range(a + 1, size):
                whole = tuple((i + 1) % size for i in range(size))
                split = list(whole)
                split[a-1], split[b-1] = whole[b-1], whole[a-1]
                # The same-row comparison fails at the mismatched joins.
                for first in (a-1, b-1):
                    assert whole[first] != split[first]
                    assert whole[first] == split[(a+b-2)-first]
                    total += 1
    return total


def recenter():
    total = 0
    for length in range(2, 6):
        for digits in product((1, 3, 6), repeat=length):
            limit = 6 * length
            modulus = 2 * limit + 1
            for offset in range(modulus):
                starts = [(offset + sum(digits[:i])) % modulus
                          for i in range(length)]
                for i, j in product(range(length), repeat=2):
                    diff = (starts[j] - starts[i]) % modulus
                    assert (0 < diff <= limit) == (i < j)
                    total += 1
    return total


def price():
    total = 0
    for stop in range(2, 23):
        for clip in range(1, stop + 1):
            for pos, left, signal in product(range(stop + 1), (0, 1), (0, 1)):
                relay = signal and pos == (0 if left else stop)
                inc = (1 - 2 * left) if signal and not relay else 0
                old = min(pos, clip)
                new = min(pos + inc, clip)
                if left:
                    old = clip - old
                if left ^ relay:
                    new = clip - new
                assert new - old + (clip + 1) * relay <= signal
                total += 1
    return total


def bands():
    total = small = 0
    for b in range(2, 513):
        for m in range((b - 2) // 2 + 1):
            H = 1 << (b - 2*m - 2)
            if m * (b+2) > 4 ** (m+1):
                assert 2 ** m < b + 2
                small += 1
            else:
                assert H * m * (b+2) <= 1 << b
            total += 1
    return total, small


def duplicate_bound():
    # Upper bound for the number of cylinders fixing at most a 1/16 fraction.
    for h in (128, 256, 512, 1024):
        assert sum(comb(h, t) * 2**t for t in range(h//16+1)) < 2 ** (h//2)


if __name__ == "__main__":
    print("pairs, immediate edges, skipped anchors", *sign_and_cuts())
    print("permutations with a separate cycle", hidden_cycles())
    print("exchanged joins", exchanged_targets())
    print("translated ordered pairs", recenter())
    print("clipped moves", price())
    print("frame parameters and exceptional tests", *bands())
    duplicate_bound()
    print("four cylinder bounds passed")
