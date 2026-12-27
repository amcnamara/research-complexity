"""Finite checks of the count and law arguments in margin.md."""

from itertools import combinations_with_replacement, product
from serial import Circuit, serialize, truth


def ordered_masks(n):
    return [f for f in range(1 << (1 << n))
            if all((f >> i & 1) <= (f >> (i | 1 << j) & 1)
                   for i in range(1 << n) for j in range(n))]


def sample_checks():
    # Each positive word contains a one in the first two positions and the
    # third bit is one.  The negative set is the full complement.
    n = 3
    U = [5, 6, 7]
    V = [0, 1, 2, 3, 4]
    tests = ordered_masks(n)
    cuts = [sum(1 << x for x in range(8) if x.bit_count() >= t)
            for t in range(5)]
    wires = [sum(1 << x for x in range(8) if x >> j & 1) for j in range(3)]
    classes = [cuts, cuts + wires, tests]
    cases = ordered = clipped = 0
    for size in range(1, 6):
        for us, vs in product(combinations_with_replacement(U, size),
                              combinations_with_replacement(V, size)):
            def gap(f):
                return sum(f >> u & 1 for u in us) - sum(f >> v & 1 for v in vs)

            gaps = {f: gap(f) for f in tests}
            for large in classes:
                for small in classes[:classes.index(large) + 1]:
                    a = max(gaps[f] for f in large)
                    b = max(-gaps[f] for f in small)
                    shifted = {f: gaps[f] + b * ((f >> 7 & 1) - (f & 1))
                               for f in large}
                    assert min(shifted[f] for f in small) >= 0
                    assert max(shifted.values()) <= a + b
                    for M in (2, 4, 6, 10):
                        assert M * a + (M - 1) * b >= size or \
                            M * max(shifted.values()) < size + b
                        cases += 1
            if min(gaps[c] for c in cuts) >= 0:
                ordered += 1
                for lo in range(4):
                    for hi in range(lo, 4):
                        # Clip the given true-set predicate to this interval.
                        f = cuts[hi + 1] | cuts[lo] & sum(1 << u for u in U)
                        assert f in gaps
                        ucount = sum(lo <= u.bit_count() <= hi for u in us)
                        vcount = sum(lo <= v.bit_count() <= hi for v in vs)
                        assert gaps[f] == ucount + gaps[cuts[hi + 1]]
                        assert gaps[f] == vcount + gaps[cuts[lo]]
                        assert gaps[f] >= max(ucount, vcount)
                        clipped += 1
    print("Law comparisons, ordered list pairs, clipped intervals:", cases, ordered, clipped)


def check_counts():
    # Test all values of the producer vector including incomparable ties.
    total = 0
    for m in range(1, 14):
        for bits in product((0, 1), repeat=m):
            r = sum(bits)
            x = sum(1 << i for i, b in enumerate(bits) if b)
            for y in (0, 1):
                # A positive continuation on the complements and another raw bit.
                def output(cs):
                    return int(y or any(c and bits[(i + 1) % m]
                                        for i, c in enumerate(cs)))
                true = output([1 - b for b in bits])
                cuts = []
                for j in range(m + 1):
                    ds = [(x & ~(1 << i)).bit_count() >= j for i in range(m)]
                    if j == r:
                        assert all(c != b for c, b in zip(ds, bits))
                    fj = output(ds)
                    cuts.append(int(r >= j + 1 or (r >= j and fj)))
                assert sum(cuts) - r == true
                combined = [c for pair in zip(cuts, [int(r >= j)
                                                       for j in range(1, m + 2)])
                            for c in pair][:-1]
                assert combined == [1] * (2 * r + true) + [0] * (2 * m + 1 - (2 * r + true))
                total += 1
    print("Counts and nested cuts:", total)


def bins():
    # U and V counts go up to N inclusive, especially at the right endpoint.
    checks = equalities = 0
    for M in range(2, 33, 2):
        for N in range(1, 30):
            def bucket(i):
                return min(M - 1, M * i // N)

            for i, j in product(range(N + 1), repeat=2):
                # i-j is the difference of the SECOND counts.
                if bucket(i) == bucket(j):
                    # The largest payoff for a nonpositive first difference
                    # is attained at zero. Compute in units of 1/(MN).
                    assert M * (M - 1) * (j - i) <= (M - 1) * N
                    equalities += M * (j - i) == N
                    checks += 1
    print("Same-bin pairs and tight endpoint comparisons:", checks, equalities)
    assert equalities


def global_cuts():
    # Use a prefix circuit for all global thresholds. Check both cofactors
    # of each resulting serial producer on all words, not just reached contexts.
    total = 0
    for n in range(1, 11):
        c = Circuit(n)
        xs, mask = truth(n)
        cuts = [1] + [0] * (n + 1)
        for i in range(n):
            cuts = [1] + [c.put("|", cuts[j], c.put("&", 2 + i, cuts[j - 1]))
                          for j in range(1, n + 2)]
        for i in range(2 * n + 1):
            c.put("~", cuts[(i * 5 + i // 2) % (n + 2)])
        d, old = serialize(c)
        outputs = c.eval(xs, mask)
        allowed = {outputs[x] for x in cuts}
        restored = d.eval(xs, mask)
        assert all(restored[k] == outputs[j] for j, k in enumerate(old))
        for forced in (0, mask):
            wires = [0, mask] + xs
            for op, a, b in d.ops:
                if op == "~":
                    assert wires[a] in allowed
                    total += 1
                    wires.append(forced)
                else:
                    wires.append(wires[a] & wires[b] if op == "&" else wires[a] | wires[b])
    print("Whole-cube frozen global producers:", total)


if __name__ == "__main__":
    check_counts()
    sample_checks()
    bins()
    global_cuts()
