"""Finite checks on the structural comparison. No separator is evaluated."""
from itertools import combinations, permutations, product


def disjoint_sets():
    alphabet = range(5)
    family = [frozenset(t) for r in range(1, 4) for t in combinations(alphabet, r)]
    # Redundant tests allowed. Use all cuts up to complement on this alphabet.
    tables = [frozenset(t) for r in range(1, 3) for t in combinations(alphabet, r)]

    def record(A):
        return [{a in h for a in A} for h in tables]

    reports = {a: record(a) for a in family}
    for a, b in product(family, repeat=2):
        common = all(s & t for s, t in zip(reports[a], reports[b]))
        assert common == bool(a & b)
    # Each position may hit a different nonempty subset of the three indices.
    hits = list(product((0, 1), repeat=3))[1:]
    count = 0
    for s in range(1, 7):
        worst = min(max(map(sum, zip(*r))) for r in product(hits, repeat=s))
        assert worst == (s + 2) // 3
        count += len(hits) ** s
    print("compatible-set pairs", len(family) ** 2, "coverage patterns", count)


def stub():
    count = 0
    for m in (3, 4):
        # Old vertices 0,...,2^m-1. Shift them to the tag-one half.
        off = 1 << m
        d = off // 2
        for u, z, v in permutations(range(1, off), 3):
            S = list(range(off))
            P = S.copy()
            S[0], S[z] = u, v
            P[u], P[v] = 0, z
            S1 = list(range(off)) + [off + a for a in S]
            P1 = list(range(off)) + [off + a for a in P]
            S1[0], S1[d], P1[d], P1[off] = d, off, 0, d
            assert P1[0] == 0 and S1[0] == d and P1[S1[0]] == 0
            assert max(0, S1[0], P1[0]) < off
            actual = {i for i in range(1, 2 * off)
                      if (P1[S1[i]] == i) != (S1[P1[i]] == i)}
            assert actual == {off + u, off + z, off + v}
            count += 1
    print("two-edge stubs including mixed colours", count)


def parameters():
    for m in range(3, 10003):
        h = 1
        while (1 << h) < 128 * ((m + h - 1) // h):
            h += 1
        k = (m + h - 1) // h
        s, q = 128 * k, 1 << h
        assert s <= q <= 512 * k
        t, P = (s + 2) // 3, 3 * s
        assert 2 * (P + 1) * k <= (28 * k) ** 2
        assert 28 * k < t and 12 * (t * t - P * k) > P * (t - k)
    print("integer parameter widths", 10000)


def marker():
    # y is a one-bit witness, the two public bits give its label and target.
    # Entries are c,t,r,y,marker,public1,public2,accept,masked-label,guard,pad.
    words = list(product((0, 1), repeat=11))
    cases = 0
    for label, target in product((0, 1), repeat=2):
        def S(x):
            _, t, _, y, a, b, d, acc, _, g, _ = x
            return (1, t, 1, y, 1, a & label, a & target,
                    int(y == d), a & b, (1 - acc) & (1 - g), 0)

        def P(x):
            return (x[1], x[1], 0) + tuple(x[1] & b for b in x[3:-1]) + (0,)

        actual = [x for x in words[1:] if (P(S(x)) == x) != (S(P(x)) == x)]
        assert len(actual) == 3 and all(x[0] for x in actual)
        # Physical front after moving pad and masked-label into slots 2 and 3.
        assert sum((x[0], x[-1], x[8]) == (1, 0, 1) for x in actual) == 2 * label
        assert S(words[0]) in actual and S(words[0])[8] == 0
        cases += 1
    print("unambiguous marker rows", cases)


if __name__ == "__main__":
    assert __debug__
    disjoint_sets()
    stub()
    parameters()
    marker()
