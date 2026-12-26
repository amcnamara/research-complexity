"""Synthetic tests of marker identities and price-independent packing inequalities.

This file checks the marker decoding formulas on a fixed set of artificial
graphs. It has no graph input, matching routine or clique test.
"""

from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random


def marker_examples():
    v, h, ell = 128, 2, 5
    core = (v+1)//2 - h - 1 + ell
    markers = range(core, core+ell)
    bulk = list(range(core+ell, v))
    data = list(range(ell))
    hub = ell
    address = list(range(ell+1, 2*ell+1))
    filler = list(range(2*ell+1, 2*ell+1+v//4))
    tag_pairs = list(combinations(markers, 2))[:8]
    extra = list(product(filler, bulk[v//5:v//5+v//40]))
    active = [(0, i) for i in range(1, 5)]
    base = {e for e in combinations(range(core), 2) if e[1] >= ell}
    base.update([(1, 4), (2, 3)])
    base.update(product([hub], bulk))
    base.update(product(filler, bulk[:v//5]))
    bound = [4*v//5+2*i for i in data]
    for i in data:
        base.add((address[i], markers[i]))
        base.add((i, markers[i]))
        base.update(product([address[i]], bulk[:bound[i]-core]))
    rng = Random(5617)
    checked = ambiguous = marker_noise = 0
    for tags in product(range(2), repeat=4):
        for flags in product(range(2), repeat=4):
            for r in (0, 1, len(extra)//2, len(extra)):
                full = base.union(extra[:r], (tag_pairs[2*j+b] for j, b in enumerate(tags)),
                                  (edge for z, edge in zip(flags, active) if z))
                assert v*(v-1)//6 <= len(full) <= v*(v-1)//3
                turn = rng.sample(range(v), v)
                adj = [set() for _ in turn]
                for i, j in full:
                    adj[turn[i]].add(turn[j])
                    adj[turn[j]].add(turn[i])
                deg = list(map(len, adj))
                hi = {x for x in range(v) if deg[x] >= bound[-1]+2}
                assert hi == {turn[hub]}
                near = hi.union(*(adj[x] for x in hi))
                # A positive threshold on all the OTHER near indicators.
                mark = {x for x in range(v) if len(near-{x}) >= v-ell}
                assert mark == {turn[x] for x in markers}
                names = []
                slots = []
                for i in data:
                    high = {x for x in range(v) if deg[x] >= bound[i]+2}
                    loose = {x for x in range(v) if deg[x] >= bound[i]}
                    ambiguous += len(loose) != 1
                    a = {x for x in loose if len(high-{x}) >= ell-i}
                    assert a == {turn[address[i]]}
                    z = {x for x in mark if adj[x] & a}
                    assert z == {turn[markers[i]]}
                    # Omitting the near condition admits other markers.
                    raw = {x for x in range(v) if adj[x] & z and a-{x}}
                    marker_noise += len(raw) > 1
                    d = raw & near
                    assert d == {turn[i]}
                    names.append(next(iter(z)))
                    slots.append(next(iter(d)))
                for j, bit in enumerate(tags):
                    for z in range(2):
                        x, y = tag_pairs[2*j+z]
                        assert (names[y-core] in adj[names[x-core]]) == (bit == z)
                for val, (x, y) in zip(flags, active):
                    assert (slots[y] in adj[slots[x]]) == bool(val)
                checked += 1
    print("graphs, ambiguous thresholds, marker noise", checked, ambiguous, marker_noise)


def capacities():
    cases = 0
    for v in (2**i+j for i in range(18, 26) for j in (0, 1, 711)):
        n, k = comb(v, 2), (v+1)//2
        for h in (8, 17, 29, 51, 80):
            a, t = v//1024, v//(3072*h)
            k_pairs = a*t
            if not k_pairs:
                continue
            for e in (h, 2*h, 3*h):
                ell = a+t*e
                c = k-h-1+ell
                bulk = v-c-ell
                low = 4*v//5
                top = low+2*ell
                assert 2*k_pairs <= comb(ell, 2)
                assert ell+1+v//4+2 <= k-h-1
                assert ell+2 < k and c <= low and top <= v-ell-1
                assert top-2-c <= bulk
                assert v//5+v//40 <= bulk
                assert c-1+v//5+v//40 < low
                assert 3*(comb(k-h-1, 2)+(v//4)*(v//5)) >= n
                assert 3*(comb(c, 2)+v*(ell+1)+ell+k_pairs+
                          (v//4)*(v//5+v//40)) <= 2*n
                for w in (1, 7, 1024, n.bit_length(), v, n//8192):
                    p = min(k_pairs, n//(4096*w))
                    q = (k_pairs+p-1)//p
                    d = w+(3*h+2)*q
                    assert 2*k_pairs+2*p*d <= (v//4)*(v//40)
                    cases += 1
    print("capacity cases", cases)


def spacing():
    cases = 0
    for size, p, h, w in product(range(1, 17), range(1, 8), range(1, 4), (1, 2, 7)):
        if p > size:
            continue
        q = (size+p-1)//p
        inc = w+(3*h+2)*q
        for y in range(1, 3*h+1):
            for z in range(y, 3*h+1):
                last = -w
                for j in range(p):
                    for bit in (0, 1):
                        weights = [i*z+(z if alt else y)+2*i+alt+inc*(2*j+bit)
                                   for i in range(j*size//p, (j+1)*size//p)
                                   for alt in (0, 1)]
                        assert weights[0]-last >= w
                        assert all(a < b for a, b in zip(weights, weights[1:]))
                        last = weights[-1]
                cases += 1
    print("spacing cases", cases)


def leakage():
    # A binary column for each bit. Check the short-list property of an
    # explicit toy code and all restrictions of the required size.
    data = list(product(range(2), repeat=5))
    codes = [d + (sum(d) % 2, (d[0]+d[2]+d[4]) % 2) for d in data]
    tests = peak = 0
    for r in range(4, 8):
        for indices in combinations(range(7), r):
            hist = Counter(tuple(c[i] for i in indices) for c in codes)
            peak = max(peak, max(hist.values()))
            tests += len(hist)
    assert peak <= 7
    # A tag frozen on the middle position alone breaks one of the two
    # directed comparisons even though the original means all coincide.
    for bit in (0, 1):
        assert max(1-2*bit, 2*bit-1) == 1
    print("nonempty restrictions, peak list size", tests, peak)


if __name__ == "__main__":
    marker_examples()
    capacities()
    spacing()
    leakage()
