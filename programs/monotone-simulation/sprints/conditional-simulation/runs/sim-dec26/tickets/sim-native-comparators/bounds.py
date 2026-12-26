"""Finite checks for shared certificates, padding and the positive selector."""
from itertools import combinations, product
from math import comb


def shared(common):
    # Compare one copy of each label with its partner, keeping one raw copy.
    # The disjoint control pairs 03 and 12 in the middle comparison.
    edges = list(combinations(range(4), 2))
    if common:
        edges[3], edges[4] = edges[4], edges[3]
    labels = [sum(1 << i for i in e) for e in edges]
    # Site 0 is the center, 1..6 are raw leaves, 7..9 are AND leaves.
    # OR leaves have empty lists and can be omitted in the pattern count.
    sites = 10
    active = []
    for t in range(16):
        on = 1
        for i in range(0, 6, 2):
            x, y = (t & e == e for e in labels[i:i+2])
            if x and y:
                on |= 1 << (7 + i//2)
            elif x:
                on |= 1 << (1+i)
            elif y:
                on |= 1 << (2+i)
        active.append(on)

    total = 0
    for picks in product((0, 1), repeat=6):
        chosen = [1 | 1 << (7 + i//2 if pick else 1+i)
                  for i, pick in enumerate(picks)]
        masses = [sum(w & link == link for w in active) for link in chosen]
        for i, (e, link) in enumerate(zip(labels, chosen)):
            distinct = (e | labels[i ^ 1]).bit_count()
            expected = 2**(4 - distinct)
            assert masses[i] == (expected if picks[i] else 4 - expected)
            assert all(t & e == e for t, w in enumerate(active) if w & link == link)
        if min(masses) < 2:
            continue
        forced = []
        for z in range(1 << sites):
            mask = 0
            for e, link in zip(labels, chosen):
                if z & link == link:
                    mask |= e
            forced.append(mask.bit_count())
        for z, f in enumerate(forced):
            sizes = [forced[z & w] for w in active]
            assert sum(2**a for a in sizes) <= 16 * (2**z.bit_count())
            assert 2*f <= sum(sizes) <= 16*z.bit_count()
            assert f <= 8*z.bit_count()
            total += 1
    assert total == (65536 if common else 16384)
    return total


def blocks():
    # Length, source width, block number and threshold decisions only.
    total = 0
    for n in [1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78, 91]:
        for width in range(1, 2*n + 4):
            d = (width + 1)//2
            assert 2*d-1 <= width < 2*(d+1)-1
            m = (n + d-1)//d
            q = (m-1).bit_length()
            starts = [min(1 + i*d, n+1) for i in range(1 << q)]
            for x in range(n+1):
                flags = [True]
                cost = 0
                for depth in range(q):
                    half = 1 << (q-depth-1)
                    right = any(flag and x >= starts[(2*i+1)*half]
                                for i, flag in enumerate(flags))
                    cost += 4*len(flags)-1
                    flags = [flag and (right == side)
                             for flag in flags for side in (False, True)]
                    assert sum(flags) == 1
                assert cost <= 4*((1 << q)-1)
                i = flags.index(True)
                assert i < m
                if x == 0:
                    assert i == 0
                else:
                    assert i == (x-1)//d and 0 <= 2*(x-starts[i]) < width
                total += 1
    return total


def padding():
    # Test the worst p and z+a_0 at each V, independent of n or the matching.
    total = 0
    for V in range(1024, 100001):
        K, N = (V+1)//2, comb(V, 2)
        p = excess = V//64
        F = (V-K-excess)*(K-2)
        assert 3*comb(K+excess, 2) <= N
        assert 3*(comb(K-p, 2) + F) >= 2*N
        total += 1
    return total


if __name__ == "__main__":
    print("shared-link designations and site sets", shared(True), shared(False))
    print("block tests", blocks())
    print("padding tests", padding())
