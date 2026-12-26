"""Small checks for routing.md and mask compaction in entropy.md."""
from itertools import combinations, product
from math import comb, factorial


def parity_product(s, t):
    word = 0
    for j in range(t.bit_length()):
        if t >> j & 1:
            word ^= s << j
    return word


def coefficients(s, b, d, m, degree_count):
    # Coefficients of independent A_j bits in output position d+b.
    power, row = 1, 0
    for j in range(degree_count):
        for i in range(power.bit_length()):
            if power >> i & 1:
                row ^= 1 << (j*(d+m) + d+b-i)
        power = parity_product(power, s)
    return row


def window_check():
    families = 0
    for u, l, m in ((2, 2, 4), (2, 4, 3), (3, 4, 2), (4, 2, 3)):
        d = (l-1)*(u-1)
        for words in combinations(range(1 << u), l):
            # Enumerate every XOR of output rows, including the empty one.
            sums = {0}
            for s in words:
                for b in range(m):
                    row = coefficients(s, b, d, m, l)
                    sums |= {z ^ row for z in sums}
            assert len(sums) == 1 << (m*l)
            families += 1
    # A constant-coefficient output would identify equal low bits.
    assert coefficients(0, 0, 1, 2, 2) != coefficients(2, 0, 1, 2, 2)
    assert all((a ^ parity_product(c, 2)) % 2 == a % 2
               for a, c in product(range(4), repeat=2))
    return families


def directions(keys):
    order = list(enumerate(keys))
    swaps = []
    for end in range(len(keys)-1, 0, -1):
        for i in range(end):
            a, b = order[i:i+2]
            if (a[1], a[0]) > (b[1], b[0]):
                order[i], order[i+1] = b, a
                swaps.append(i)
    return [a[0] for a in order], swaps


def binary(n):
    return product(range(2), repeat=n)


def route_check():
    routings = masks = 0
    for n in range(1, 5):
        same = {(x, y): 0 for x in binary(n) for y in binary(n)}
        for keys in product(range(n), repeat=n):
            order, swaps = directions(keys)
            for x in binary(n):
                y = [x[i] for i in order]
                if len(set(keys)) == n:
                    same[x, tuple(y)] += 1
                for i in reversed(swaps):
                    y[i], y[i+1] = y[i+1], y[i]
                assert tuple(y) == x
                routings += 1
        for (x, y), count in same.items():
            if sum(x) == sum(y):
                assert count * comb(n, sum(x)) == factorial(n)
            else:
                assert count == 0
        for unavailable in combinations(range(2*n), n):
            keys = [int(i in unavailable) for i in range(2*n)]
            order, _ = directions(keys)
            assert order[:n] == [i for i, unavailable in enumerate(keys) if not unavailable]
            for x in binary(n):
                y = [0]*(2*n)
                for i, b in zip(order, x):
                    y[i] = b
                assert tuple(y[i] for i in order[:n]) == x
                masks += 1
    return routings, masks


def adaptive_check():
    # Fixed y selects a different second probe. Compare leaf accounting
    # with direct enumeration of the coupled and independent words.
    n, u = 3, 6
    controls = [s for s in binary(u) if sum(s) == u//2]
    order = {s: directions([2*s[2*i]+s[2*i+1] for i in range(n)])[0]
             for s in controls}
    cases = 0
    for x, y in product(binary(n), repeat=2):
        def hit(s):
            return tuple(x[i] for i in order[s]) == y

        def probe(s):
            return 2+y[1] if s[y[0]] else 4+y[2]

        def accepts(s):
            return bool(s[probe(s)])

        rows = {}
        for s in controls:
            rows.setdefault((s[y[0]], accepts(s)), []).append(s)
        uniform = sum(hit(s) for s in controls)
        expected = sum(accepts(s) for s in controls)*uniform
        joint = sum(hit(s) and accepts(s) for s in controls)*len(controls)
        independent_errors = 0
        for (bit, yes), leaf in rows.items():
            i = 2+y[1] if bit else 4+y[2]
            assert leaf == [s for s in controls if s[y[0]] == bit and s[i] == yes]
            if yes:
                independent_errors += len(controls)*sum(hit(s) for s in leaf)-len(leaf)*uniform
        assert joint-expected == independent_errors
        cases += 1
    return cases


if __name__ == "__main__":
    print("coefficient windows", window_check())
    print("routes and masks", *route_check())
    print("adaptive leaf identities", adaptive_check())
