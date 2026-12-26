"""Finite tests of literal compression and the subsequent degree substitution."""
from functools import lru_cache
from itertools import combinations, product
from math import prod


@lru_cache(None)
def shapes(a, b):
    if b == a + 1:
        return (a,)
    return tuple((l, r) for c in range(a + 1, b)
                 for l in shapes(a, c) for r in shapes(c, b))


# Bit vectors index all assignments with the first variable changing fastest.
def variable(i, k):
    return sum(1 << x for x in range(1 << k) if x >> i & 1)


def patterns(a, b, z):
    return a & ~z, b & ~z, z & ~a & ~b


def row(tree, live):
    full = 255
    leaves = [variable(i, 3) for i in range(3)]
    targets = {0, full ^ (leaves[0] | leaves[1] | leaves[2])}
    targets.update(a & b for a, b in combinations(leaves, 2))
    pins = dict(zip(live, leaves))
    gates, sources = [], []

    def walk(t):
        if isinstance(t, int):
            return ({t} if t in live else set()), pins.get(t, 0)
        u, a = walk(t[0])
        v, b = walk(t[1])
        if not u or not v:
            z = a | b
        elif len(u | v) == 2:
            c, = set(live) - u - v
            z = full ^ pins[c]
        else:
            z = full
        gates.append(z)
        sources.extend(patterns(a, b, z))
        return u | v, z

    assert walk(tree)[1] == full
    assert set(sources) <= targets
    assert len(set(sources) - {0}) == 3
    return tuple(gates), targets


def sweep(pins, k):
    """Check all free, positive and negative choices by literal image and truth table."""
    full = (1 << (1 << k)) - 1
    valid = {full: 0, 0: 0}
    for i in range(k):
        x = variable(i, k)
        valid[x], valid[full ^ x] = i + 1, -(i + 1)

    @lru_cache(None)
    def canonical(pos, neg):
        q = full
        for i in range(k):
            if pos >> i & 1:
                q &= variable(i, k)
            if neg >> i & 1:
                q &= ~variable(i, k)
        return q

    def extend(i, pos, neg, q, dead):
        if i == len(pins):
            assert q == (0 if dead else canonical(pos, neg))
            return 1
        count = extend(i + 1, pos, neg, q, dead)
        for x in (pins[i], full ^ pins[i]):
            code = valid[x]
            p = pos | ((1 << (code - 1)) if code > 0 else 0)
            n = neg | ((1 << (-code - 1)) if code < 0 else 0)
            count += extend(i + 1, p, n, q & x, dead or x == 0)
        return count

    count = extend(0, 0, 0, full, False)
    assert count == 3 ** len(pins)
    return count


def row_test():
    trees = guards = 0
    for n in range(3, 9):
        for t in shapes(0, n):
            for live in combinations(range(n), 3):
                gates, _ = row(t, live)
                trees += 1
                if n <= 4:
                    leaves = dict(zip(live, (variable(i, 3) for i in range(3))))
                    guards += sweep(tuple(leaves.get(i, 0) for i in range(n)) + gates, 3)
    # Two sets of five inputs, with complements pointing in different directions.
    a, b, c, d, e, f = (variable(i, 6) for i in range(6))
    all_bits = (1 << 64) - 1
    guards += sweep((a, b, c, all_bits ^ c, all_bits, d, e, f, all_bits ^ d, all_bits), 6)
    print("row shapes with placements", trees, "guards", guards)


def hole_test():
    instances = 0
    for n in range(2, 9):
        for k in range(1, min(6, n) + 1):
            for t in shapes(0, n):
                for live in combinations(range(n), k):
                    leaves = {i: variable(h, k) for h, i in enumerate(live)}
                    forks = []

                    def compress(u):
                        if isinstance(u, int):
                            return leaves.get(u, 0)
                        a, b = compress(u[0]), compress(u[1])
                        if a and b:
                            forks.append((a, b))
                        # Evaluate each fresh output at the true OR only for
                        # the degree test. Compression itself keeps it free.
                        assert not any(patterns(a, b, a | b))
                        return a | b

                    assert compress(t) == ((1 << (1 << k)) - 2)
                    assert len(forks) == k - 1
                    instances += 1
    print("hole shapes with placements", instances)
    # Telescope at ordinary integer points, before Boolean reduction.
    identities = 0
    for k in range(2, 7):
        for y in product((-2, 0, 1, 3), repeat=k):
            for h in range(1, k):
                a, b = prod(y[:h]), prod(y[h:])
                z = a * b
                telescope = sum(prod(y[:i]) * (t*t-t) * prod(y[i+1:])**2
                                for i, t in enumerate(y))
                assert z*z-z == telescope
                assert z*(1-a) == -b*(a*a-a)
                assert z*(1-b) == -a*(b*b-b)
                assert (1-z)*a*b == -telescope
                identities += 1
    print("formal substitutions at integer points", identities)


if __name__ == "__main__":
    row_test()
    hole_test()
