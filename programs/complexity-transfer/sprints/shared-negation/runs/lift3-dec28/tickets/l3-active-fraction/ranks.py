"""Finite additive checks on three vertices with overlapping pairs of groups.

Only the local incidence patterns and switched score increments are tested.
No global hard instance or graph premise is asserted for this small example.
"""

from collections import Counter
from random import Random


def dimension(patterns):
    # All lists contain zero. Enumerate their closure directly.
    assert 0 in patterns
    closed = {0}
    for p in patterns:
        closed |= {a ^ p for a in closed}
    return len(closed).bit_length()-1


def join(left, right):
    # Last bit on the left meets the first bit on the right.
    return {(x & 7) + 8*(y >> 1) for x in left for y in right if x >> 3 == y & 1}


def scores(mask):
    choices = (1, 8, 9, 6)
    x, y, z = [{0} | {v for i, v in enumerate(choices) if mask >> (4*j+i) & 1}
               for j in range(3)]
    singleton = sum(map(dimension, (x, y, z)))
    first = dimension(join(x, y)) + dimension(z)
    second = dimension(x) + dimension(join(y, z))
    # Include a repeated partition as well, to enforce dependence.
    return 3 + mask.bit_count(), singleton, first, second, first


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def scale(t, v):
    return tuple(t*a for a in v)


def checks():
    table = list(map(scores, range(1 << 12)))
    witness = {}
    edges = 0
    for a, base in enumerate(table):
        for i in range(12):
            if a >> i & 1:
                continue
            b = a | 1 << i
            delta = sub(table[b], base)
            assert delta[0] == 1 and min(delta) >= 0
            witness[delta] = (base, table[b])
            edges += 1
    V = tuple(map(sum, zip(*witness)))
    assert min(V) >= 1 and len(witness) > len(V)
    rng = Random(208)
    switches = 0

    def padded(a, counts):
        result = table[a]
        for v, (low, high) in witness.items():
            n = counts[v]
            assert 0 <= n <= 140
            result = add(result, add(scale(140-n, low), scale(n, high)))
        return result

    for a in range(len(table)):
        b = rng.randrange(len(table))
        c = Counter()
        z = a
        for i in range(12):
            if not (a^b) >> i & 1:
                continue
            y = z ^ (1 << i)
            v = sub(table[max(z, y)], table[min(z, y)])
            assert v in witness
            c[v] += 1 if y > z else -1
            z = y
        assert z == b and sum(map(abs, c.values())) <= 12
        for lag in (1, 7, 8, 20):
            p = rng.randrange(35, 85)
            q = {v: p+lag-c[v] for v in witness}
            assert all(p-12-lag <= j <= p+12+lag for j in q.values())
            first = padded(a, dict.fromkeys(witness, p))
            second = padded(b, q)
            third = padded(a, dict.fromkeys(witness, p+2*lag))
            assert sub(second, first) == scale(lag, V) == sub(third, second)
            switches += 1
    print("profiles, additions, distinct increments, compensated links",
          len(table), edges, len(witness), switches)


if __name__ == "__main__":
    checks()
