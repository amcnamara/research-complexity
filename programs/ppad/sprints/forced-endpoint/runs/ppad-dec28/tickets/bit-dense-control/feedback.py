"""Finite tests of local dependence and direct products, restricted to tiny tables."""
from itertools import combinations, product
from collections import Counter
from cycles import BITS, at, row, raw


def all_rows():
    for d in range(3):
        for names in combinations(BITS, d):
            for table in product(BITS, repeat=2**d):
                yield names, table


def flips():
    # Change the accessed cell of S_0. Count violations of equality of the
    # returned bit P_0(S(S(u))) by presence of each possible dependency.
    counts = Counter()
    diff = Counter()
    for s0, s1, p0 in product(all_rows(), repeat=3):
        s = (s0, s1)
        direct = 0 in p0[0]
        via = any(0 in s[j][0] for j in p0[0])
        for u in product(BITS, repeat=2):
            v = (at(s0, u), at(s1, u))
            w = (1-v[0], v[1])
            flipped = all(w[j] == u[j] for j in s0[0])
            left = at(p0, (at(s0, v), at(s1, v)))
            right = at(p0, (at(s0, w) ^ flipped, at(s1, w)))
            counts[direct, via] += 1
            diff[direct, via] += left != right
            if not (via or direct):
                assert left == right
                assert (left == v[0]) != (right == w[0])
    assert set(counts) == set(product(BITS, repeat=2))
    assert not diff[0, 0] and diff[0, 1] and diff[1, 0]
    print('Two-bit return flips (all, off both dependencies, direct only changed, via only changed):',
          sum(counts.values()), counts[0, 0], diff[1, 0], diff[0, 1])


def small_product(x, a, b, broken=False):
    # The two-bit path 00 -> 01, then to 10 just for x=1.
    # An independent one-bit background with a loop at 0, plus one guard.
    s = [row([1], lambda t: x*t), row([1], lambda t: 1-t),
         row([2], lambda u: a*u), row([2, 3], lambda u, z: u*(1-z)*(not broken))]
    p = [row([], lambda: 0), row([0], lambda c: c),
         row([2], lambda u: b*u), row([3], lambda z: z)]
    zero, mid, end = (0, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 0)
    expected = {(zero, mid)}
    if x:
        expected.add((mid, end))
    actual = set()
    for u in product(BITS, repeat=4):
        v = tuple(at(f, u) for f in s)
        if tuple(at(f, v) for f in p) == u:
            actual.add((u, v))
    if broken:
        assert a == b == 1 and expected < actual and len(actual) == 2 * len(expected)
    else:
        assert expected == actual
    return raw(s, p)


if __name__ == '__main__':
    flips()
    prints = set()
    for a, b in product(BITS, repeat=2):
        pair = [small_product(x, a, b) for x in BITS]
        assert sum(i != j for i, j in zip(*pair)) == 1
        prints.update(pair)
    assert len(prints) == 8
    for x in BITS:
        small_product(x, 1, 1, True)
    print('Products: 8 prints, 2 broken guards')
