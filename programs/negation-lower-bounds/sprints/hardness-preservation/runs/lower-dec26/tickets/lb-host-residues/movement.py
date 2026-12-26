"""Exact checks of the two moments and an exchange with no one-bit replacement."""

from collections import Counter
from itertools import permutations, product
from math import perm


def add(x, a, mod):
    return tuple((i + j) % q for i, j, q in zip(x, a, mod, strict=True))


def experiment(rows, mod, r, stats):
    """Test every order and fair assignment on a fixed short matrix."""
    m = len(rows[0])
    columns = tuple(zip(*rows, strict=True))
    zero = (0,) * len(mod)
    events = Counter()
    weighted = Counter()
    max_values = 0
    for order in permutations(range(m), r):
        reverse = Counter()
        for bits in product((0, 1), repeat=r):
            z, outcomes, forced = zero, {zero}, 0
            outside = set(range(m))
            blocked = {i for i in outside if columns[i] != zero}
            for i, bit in zip(order, bits):
                a = columns[i]
                if bit:
                    forced += i in blocked
                    z = add(z, a, mod)
                outcomes |= {add(y, a, mod) for y in outcomes}
                outside.remove(i)
                new = {j for j in outside if add(z, columns[j], mod) not in outcomes}
                assert new <= blocked
                blocked = new
            reverse[z] += 2**forced
            for t in range(1, len(blocked) + 1):
                events[t] += 1
                weighted[t] += 2**(r-forced)
            stats['ordered samples'] += 1
            stats['nonzero increments'] += forced > 0
        assert all(w <= 2**r for w in reverse.values())
        assert sum(reverse.values()) <= len(reverse) * 2**r
        max_values = max(max_values, len(reverse))
        stats['fibers'] += len(reverse)
    denominator = perm(m, r) * 2**r
    for t in range(1, m + 1):
        # Check the forward moment and squared tail with delta=t/m.
        num, den = 4*m-t, 4*m
        assert weighted[t] * den**r <= denominator * 2**r * num**r
        assert events[t]**2 * den**r <= denominator**2 * max_values * num**r
        stats['paired inequalities'] += 1


def overlapping():
    # R = 0,1,2. Initially 0 and v=3 are on. Require weight two and
    # both counts equal to one. Neither fresh column matches v.
    rows = ((1, 1, 1, 1), (0, 1, 0, 1), (0, 0, 1, 1))
    def obs(z):
        return tuple(sum(row[i] for i in z) for row in rows)
    x = {0, 3}
    winners = [set(i for i, b in enumerate(bits) if b)
               for bits in product((0, 1), repeat=3)]
    matches = [t for t in winners if obs(t) == obs(x)]
    assert matches == [{1, 2}]
    assert all(obs({0, i}) != obs(x) for i in (1, 2))
    # Pin one more bit that belongs to every count. Zero its column,
    # restore its original value, and check exact (integer) agreement.
    for old in (0, 1):
        for free in (0, 1):
            for z in matches:
                obs_z = tuple(a + free for a in obs(z))
                copied = tuple(a - free + old for a in obs_z)
                assert copied == tuple(a + old for a in obs(x))
    return matches[0]


def main():
    stats = Counter()
    for c in product(range(3), repeat=5):
        experiment((c,), (3,), 3, stats)
    experiment(((1,)*7, (0,1,2,3,4,5,6)), (11,7), 4, stats)
    experiment(((1,)*7, (0,1,0,1,1,0,0), (0,0,1,1,1,1,0)), (11,11,11), 4, stats)
    experiment(((0,1,1,0,1,1,1), (0,0,1,0,1,2,2)), (2,3), 4, stats)
    print('two simultaneous counts require replacement by', sorted(overlapping()))
    print('246 systems', dict(stats))


if __name__ == '__main__':
    main()
