"""Check the dispersed-query comparison on a scaled projection and exact fractions."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from random import Random


def pair(a, b):
    return (a, b) if a < b else (b, a)


def cyclic(order, width):
    return {pair(a, order[(i+j) % len(order)]) for i, a in enumerate(order)
            for j in range(1, width+1)}


def sparse():
    # Three disjoint four-cycles. Check the clique budget and compatibility
    # by the explicit choices of opposite edges. No search over native cliques.
    k, ell, f = 96, 4, 15
    n, a0, H = k+ell, 7*k*k//10, 80
    host = [(2*i+a, 2*i+b) for i, a, b in product(range(3), range(2), range(2))]
    flags, side = len(host), 6
    V = 2*k
    filler = set(range(k-side-1))
    selector = k
    leaves = list(range(k+1, k+1+flags))
    block = filler | {selector} | set(leaves)
    spare = set(range(V))-block
    main = {edge for edge in combinations(sorted(block), 2) if filler.intersection(edge)}
    for i, j in combinations(range(flags), 2):
        if all(a != b for a, b in zip(host[i], host[j])):
            main.add((leaves[i], leaves[j]))
    wires = {(selector, v) for v in leaves}
    assert len(filler) + 1 + side == k
    # Every leaf clique chooses at most two leaves from each cycle.
    for base in range(0, flags, 4):
        adj = [(i, j) for i, j in combinations(range(4), 2)
               if (leaves[base+i], leaves[base+j]) in main]
        assert adj == [(0, 3), (1, 2)]
    assert all(sum(v in edge for edge in main) >= k-1 for v in block-{selector})
    assert n < len(block)-1 <= len(block) <= k+2*f
    for bits in product((0, 1), repeat=flags):
        choices = [(i, j) for i, j in zip(leaves, bits) if j]
        # With the selector included, the maximum leaf contribution
        # in each cycle is determined by the available opposite pairs.
        available = {v for v, _ in choices}
        counts = []
        for i in range(0, flags, 4):
            subset = sorted(set(leaves[i:i+4]) & available)
            counts.append(2 if any(e in main for e in combinations(subset, 2)) else int(bool(subset)))
        full = all(bits[i]*bits[i+3] or bits[i+1]*bits[i+2] for i in range(0, flags, 4))
        assert (len(filler)+1+sum(counts) == k) == full

    rng = Random(20261227)
    template = set(combinations(range(k+42), 2))  # known clique, with isolates
    assert set(combinations(sorted(filler), 2)) <= template
    pref = crossed = covered = gaps = 0
    for _ in range(24):
        # Two observation graphs, each a cycle covering all names.
        # The protected subset omits probes touching the selector or a leaf.
        S = set()
        for _ in range(2):
            S |= cyclic(rng.sample(range(V), V), 1)
        keep = {edge for edge in S if not (set(edge) & (block-filler))}
        assert not (wires & keep)
        covered += len(set().union(*keep))
        fixed = main | (keep & template)
        crossed += sum(bool(filler.intersection(e)) and bool(spare.intersection(e))
                       for e in keep & template)
        u = len(spare)
        possible = cyclic(sorted(spare), u//4) - keep
        assert len(possible) >= u*(u//4)-len(keep)
        assert min(sum(v in edge for edge in possible) for v in spare) >= 2*(u//4)-4
        assert max(sum(v in edge for edge in fixed | possible) for v in spare) < k-1
        booked = {min(e for e in possible if v in e) for v in spare}
        fixed |= booked
        pool = sorted(possible-booked)
        assert len(fixed) <= a0 < a0+H <= len(fixed)+len(pool)
        assert fixed & keep == template & keep and not (set(pool) & keep)
        # Check every upper corner with and without flags and every pair
        # of indices allowing the extra spare prefix after raising flags.
        starts = []
        for i in range(H):
            stop = a0+i-len(fixed)
            assert 0 <= stop <= len(pool)
            assert len(fixed)+stop == a0+i
            starts.append(stop)
            pref += 1
        for i, j in combinations(range(H), 2):
            assert starts[i] < starts[j]
            if i+flags <= j:
                end = starts[j]-flags
                assert starts[i] <= end
                assert end-starts[i] == j-i-flags
                assert len(fixed)+end+len(wires) == a0+j
                gaps += 1
    assert crossed > 0 and covered >= 24*k
    print("flag patterns, protected names summed, pinned positive cross edges", 2**flags, covered, crossed)
    print("prefix checks, strict comparisons", pref, gaps)


def moments():
    assert 1-Q(1, 24)-Q(2, 48) == Q(11, 12)
    assert Q(2, 3)-Q(1, 12) == Q(7, 12)
    assert Q(2, 3)-Q(1, 24) == Q(5, 8)
    assert (1 + Q(5, 12)*(Q(7, 5)-1))**2 * Q(5, 7) == Q(35, 36)
    for m in range(1, 161):
        p = Q(5, 12)
        err = sum(comb(m, j)*p**j*(1-p)**(m-j) for j in range((m+1)//2, m+1))
        assert err**2 <= Q(35, 36)**m
    assert Q(59, 54)**16*Q(3, 4)**5 < Q(49, 50)
    assert 501*Q(49, 50)**512 < Q(1, 2)
    assert Q(2*5000*48, 10**7) < Q(1, 2)
    assert Q(5, 16) + Q(1, 48) == Q(1, 3)
    print("exact majority tails checked", m)


if __name__ == "__main__":
    assert __debug__
    sparse()
    moments()
