"""Replay the swap probes and the tight four-coordinate readout."""
from fractions import Fraction as Q
from itertools import combinations, product


def words(k):
    return list(product(range(4), repeat=k))


def link(z):
    return 2**sum(x >= 2 and y >= 2 for x, y in zip(z, z[1:]))


def switch(z, w, i):
    return z[:i]+w[i:i+1]+z[i+1:], w[:i]+z[i:i+1]+w[i+1:]


def probes(k):
    count = colors = 0
    for z, w in combinations(words(k), 2):
        different = [i for i in range(k) if z[i] != w[i]]
        if sum(z) % 4 == sum(w) % 4:
            colors += 1
            assert len(different) >= 2
        if len(different) < 2:
            continue
        for i in different:
            a, b = switch(z, w, i)
            assert len({a, b, z, w}) == 4
            # Neither order can dominate the two old words simultaneously.
            assert (a < z or b < w) and (a < w or b < z)
            assert all(sorted(p) == sorted(q) for p, q in zip(zip(z, w), zip(a, b)))
            # k-site unit boundaries. The 2 x 2 perturbations are positive.
            assert 4 * link(z) * link(w) > 1
            assert 4 * link(a) * link(b) > 1
            count += 1
    return count, colors


def cover(k, removed):
    # Partition by the first prefix outside the trie of removed words.
    prefixes = []
    for d in range(k):
        for p in {z[:d] for z in removed}:
            for c in range(4):
                q = p + (c,)
                if all(z[:d+1] != q for z in removed):
                    prefixes.append(q)
    assert len(prefixes) <= 4*len(removed)*k
    for z in words(k):
        assert sum(z[:len(p)] == p for p in prefixes) == (z not in removed)
    return len(prefixes)


def pairing(z, w, vectors, y):
    return sum(y[j]*y[l] for j, (a, s) in enumerate(vectors) if z == a
               for l, (b, t) in enumerate(vectors) if w == b and s == t)


def readout(k):
    data = words(k)
    q = 4**k
    # Tag each exterior word by its own output. Unit weight scaling
    # is omitted for testing swaps. It preserves exactly the same zeros.
    vectors = [(z, z[1:]) for z in data]
    y = [Q((-1)**j * (1+j), 7) for j in range(q)]
    values = {(z, w): pairing(z, w, vectors, y) for z in data for w in data}
    assert len({s for z, s in vectors}) * 4 == q
    assert sum(values[z, z] for z in data) == sum(v*v for v in y)
    for z, w in combinations(data, 2):
        for i in range(k):
            assert values[z, w] == values[switch(z, w, i)]
    # Read a fifth coordinate into a single copy across two sites.
    z, w = (0,)*k, (1, 1) + (0,)*(k-2)
    v = [(p, 0) for p in (data[:4]+[w])]
    a, b = switch(z, w, 0)
    assert pairing(z, w, v, y) != pairing(a, b, v, y)
    return q


if __name__ == "__main__":
    print("swaps and monochromatic pairs", [probes(k) for k in (2, 3, 4)])
    print("readout dimensions", [readout(k) for k in (2, 3)])
    print("subcubes", [cover(k, {(0,)*k, (1,)*k,
                                     (1,)+(0,)*(k-1), (0,)+(1,)*(k-1)})
                         for k in range(2, 7)])
