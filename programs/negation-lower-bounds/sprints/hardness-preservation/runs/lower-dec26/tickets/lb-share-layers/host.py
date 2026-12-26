"""Integration check on a toy two-level host, including an unused bit.

Bitwise operations on integers evaluate the DAG on every input in parallel.
All positive gates in the replacement go through Circuit.conj or Circuit.disj.
"""
from itertools import product
from math import comb
from layers import Circuit, MAJ

N, B, OUTER = 14, 5, 8
H, D = N // 2, N // 2 - B
NALL = N + OUTER


def lift(value, bits):
    """Extend an existing truth table, ignoring all additional inputs."""
    for i in range(bits, NALL):
        value |= value << (1 << i)
    return value


def column(i):
    return lift(((1 << (1 << i)) - 1) << (1 << i), i+1)


def sections(c):
    # c already paid once for thresholds on the first N coordinates.
    layers = [[] for _ in range(N + 1)]
    for x in range(1 << N):
        layers[x.bit_count()].append(x)
    width, mid = 1 << (N-B), 1 << (N-1)
    patch = c.disj(c.lex(mid+width), c.conj(c.lex(mid-width), c.switch(D)))
    indices = {}
    tables = {}
    for status in product(range(3), repeat=3):
        f = 0
        for x in range(8):
            args = [([0, (x >> i) & 1, 1])[s] for i, s in enumerate(status)]
            f |= int(sum(args) >= 2) << x
        indices[status] = f
        if f in tables:
            continue
        table = 0
        for k, words in enumerate(layers):
            a = sum(comb(N-3, k-x.bit_count()) for x in range(8)
                    if f & (1 << x) and 0 <= k-x.bit_count() <= N-3)
            gate = patch if f == MAJ and k == H else c.lex(words[-a] if a else 1 << N)
            table = c.disj(table, c.conj(c.atleast[k], gate))
        tables[f] = lift(table, N)
    return {s: tables[f] for s, f in indices.items()}


def majority(x, y, z):
    return (x & y) | (z & (x | y))


def run():
    c = Circuit(N)
    masks = sections(c)
    x, y, z = map(lambda a: lift(a, N), c.bits[:3])
    a, b, e, sibling, u, v, w, unused = map(column, range(N, NALL))
    old_leaf = majority(x & a, y | b, z & e)
    old = majority(old_leaf, sibling, u & (v | w))
    one = lift(c.one, N)
    compare = [(one, a, 0), (one, one, b), (one, e, 0)]
    leaf = 0
    for status, value in masks.items():
        for i, s in enumerate(status):
            value = c.conj(value, compare[i][s])
        leaf = c.disj(leaf, value)
    # Conserve the weight counts of u AND (v OR w) by colex compression.
    high = c.conj(w, c.disj(u, v))
    new = c.disj(c.conj(leaf, sibling), c.conj(high, c.disj(leaf, sibling)))
    assert old != new
    assert leaf != old_leaf
    assert majority(old_leaf, sibling, high) != old
    assert ((new & ~unused) << (1 << (NALL-1))) == new & unused
    assert new & sibling & ~high == leaf & sibling & ~high
    assert new & ~sibling & high == leaf & ~sibling & high

    # Split on every setting outside the N-block. Check the local claim
    # before summing the *whole* weight profile after the second change.
    old_profile = [0]*(NALL+1)
    new_profile = [0]*(NALL+1)
    for i in range(1 << OUTER):
        shift = i << N
        o, r, s, t = [(v >> shift) & c.one for v in (old_leaf, leaf, old, new)]
        for j in range(N+1):
            layer = c.atleast[j] ^ (c.atleast[j+1] if j < N else 0)
            assert (o & layer).bit_count() == (r & layer).bit_count()
            k = i.bit_count()+j
            old_profile[k] += (s & layer).bit_count()
            new_profile[k] += (t & layer).bit_count()
    assert old_profile == new_profile
    assert sum(new_profile) == new.bit_count()
    for j in range(NALL):
        assert not (((new & ~column(j)) << (1 << j)) & ~new)
    print(f"bits={NALL} gates={c.cost} changed={(old ^ new).bit_count()} "
          f"accepted={new.bit_count()}")
    print(new_profile)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
