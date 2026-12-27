"""Exact small-shore signs, kernel products, and a missing-hypothesis test."""
from itertools import combinations, product


def submasks(mask):
    out = mask
    while True:
        yield out
        if not out:
            return
        out = (out - 1) & mask


def sign(x):
    return -1 if x.bit_count() & 1 else 1


def kernel():
    n = 7
    edges = [(i, (i + 1) % n) for i in range(n)] + [(0, 3), (2, 5)]
    cuts = [sum(1 << i for i, (a, b) in enumerate(edges) if sign(s & (1 << a))
                != sign(s & (1 << b))) for s in range(1 << n)]
    masks = columns = triangles = 0
    for d in range(1 << len(edges)):
        if any(not (cut & d) for cut in cuts[1:-1]):
            continue
        masks += 1
        balanced = {c & d for s, c in enumerate(cuts)
                    if n <= 3*s.bit_count() <= 2*n}
        unbalanced = {c & d: s for s, c in enumerate(cuts) if 3*s.bit_count() < n}
        assert not set(unbalanced).intersection(balanced)
        assert len(balanced) + len(unbalanced) == 1 << (n-1)
        for r in range(1 << n):
            if sign(r) == 1:
                continue
            columns += 1
            weight = {a: sign(s & r) for a, s in unbalanced.items()}
            for a, b in product(unbalanced, repeat=2):
                if a ^ b in balanced:
                    continue
                assert weight[a ^ b] == weight[a] * weight[b]
                triangles += 1
            # On each star, summing the Walsh expansion of a single-tuple
            # indicator gives zero on every failed port unless a difference
            # already witnesses the balanced cut.
            for v in range(n):
                star = cuts[1 << v]
                local = list(submasks(star))
                if balanced.intersection(local):
                    continue
                for t in local:
                    if sign(t & star & d) == sign(r & (1 << v)):
                        continue
                    assert sum(sign(t & a) * weight.get(a, 0) for a in local) == 0
    print("seven-vertex slopes", masks, "columns", columns, "signed triangles", triangles)


def boolean_pairs():
    # Restrict the original row characters to three independent parities
    # of disjoint two-vertex shores in a seven-vertex connected graph.
    # The first six demands are zero and the last is one. The sum of
    # any two selected shores is balanced. The sum of three is small on
    # the complementary side and hence has negative sign.
    def weight(a):
        return (1, 1, 0, -1)[a.bit_count()]

    walsh = [[sum(sign(x & a) for x in range(8) if f >> x & 1)
              for a in range(8)] for f in range(256)]
    values = [sum(w * weight(a) for a, w in enumerate(row)) for row in walsh]
    supports = [{0} | {a for a, w in enumerate(row) if w} for row in walsh]
    clean = forced = exceptions = 0
    for f, g in product(range(256), repeat=2):
        U = supports[f] | supports[g]
        if any((a ^ b).bit_count() == 2 for a, b in combinations(U, 2)):
            if values[f] == 0 and values[f & g] != 0:
                exceptions += 1
            continue
        clean += 1
        if values[f] == 0:
            forced += 1
            assert values[f & g] == 0
            assert values[f | g] == values[g]
    # Individual supports miss the balanced difference between the two.
    f, g = 0b10101010, 0b11001100
    assert all(a.bit_count() < 2 for a in supports[f] | supports[g])
    assert values[f] == values[g] == 0 and values[f & g] == -2
    print("Boolean pairs", 256**2, "clean", clean, "forced", forced,
          "failed null implications without avoidance", exceptions)


def local_identities():
    # On a cycle, all odd-weight frequencies are outside the cut space.
    # Check the strict-half functional near both cutoffs, for all odd r.
    checks = ties = 0
    for n in (8, 9, 10):
        full = (1 << n) - 1
        cuts = [s ^ ((s << 1) & full) ^ (s >> (n-1)) for s in range(1 << n)]
        small = [s for s in range(1 << n) if 4*s.bit_count() < n]
        changes = [s for s in range(1 << n) if 4*s.bit_count() <= n]
        for r in range(1 << n):
            if sign(r) == 1:
                continue
            L = [0] * (1 << n)
            for s, a in enumerate(cuts):
                if 2*s.bit_count() < n:
                    L[a] = sign(r & s)
            for s in small:
                for t in changes:
                    for offset in (0, 1):
                        a = cuts[s] ^ offset
                        assert L[a ^ cuts[t]] == sign(r & t) * L[a]
                        checks += 1
            if n == 8:
                # Relaxing the strictly-small representative to a quarter
                # can land exactly at a half after applying two equations.
                assert L[cuts[3]] and L[cuts[3] ^ cuts[12]] == 0
                ties += 1
    print("quarter identities", checks, "failed relaxed identities at ties", ties)


def semantic_steps():
    # Nine-cycle. A,B are two singleton cuts, Z one edge outside the cut
    # space. W misses A+B and A+B+Z. W+W+W has only shores of size <=2
    # for cut frequencies, strictly below a quarter. Test all Boolean
    # functions of these three parities whose supports fit in W.
    W = {0, 1, 2, 4, 5, 6}
    sums = {a ^ b for a in W for b in W}
    assert len(sums) == 8
    fourier = {f: [sum(sign(x & a) for x in range(8) if f >> x & 1)
                   for a in range(8)] for f in range(256)}
    lines = [f for f, coeff in fourier.items()
             if all(a in W or not c for a, c in enumerate(coeff))]
    steps = products = 0
    for r in range(4):
        # Any two demands extend to odd total. The free coordinate Z has
        # zero signed value also after adding any combination of A and B.
        L = [sign(a & r) if a < 4 else 0 for a in range(8)]
        values = {f: sum(c * w for c, w in zip(fourier[f], L)) for f in lines}
        zeros = [f for f in lines if not values[f]]
        for f in zeros:
            for a in sums:
                assert sum(c * L[a ^ b] for b, c in enumerate(fourier[f])) == 0
                products += 1
        for f, g, h in product(zeros, zeros, lines):
            if not (h & ~(f | g)):
                assert not values[h]
                steps += 1
    print("semantic lines", len(lines), "extra products", products, "implications", steps)


if __name__ == "__main__":
    kernel()
    boolean_pairs()
    local_identities()
    semantic_steps()
