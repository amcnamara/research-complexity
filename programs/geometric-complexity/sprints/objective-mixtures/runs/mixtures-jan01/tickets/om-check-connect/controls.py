"""Exact finite controls for the two connectivity statements.

Run with python3 -B. These small spaces test identities and failure modes.
No asymptotic conclusion is inferred from their sizes.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product


def rank(rows):
    basis = {}
    for row in rows:
        v = list(map(Fraction, row))
        for j in range(len(v)):
            x = v[j]
            if not x:
                continue
            if j not in basis:
                basis[j] = [y / x for y in v]
                break
            v = [a - x * b for a, b in zip(v, basis[j])]
    return len(basis)


def submasks(i):
    j = i
    while j:
        yield j
        j = (j - 1) & i
    yield 0


@lru_cache(None)
def families(i):
    """All disjoint nonempty pieces, with arbitrary uncovered remainder."""
    if not i:
        return ((),)
    bit = i & -i
    other = i ^ bit
    return families(other) + tuple(
        (bit | j,) + rest for j in submasks(other) for rest in families(other ^ j)
    )


def support(rows, n):
    whole = (1 << n) - 1
    d = rank(rows)
    proj = [rank([[x for j, x in enumerate(r) if jmask & (1 << j)] for r in rows])
            for jmask in range(whole + 1)]
    supported = [d - proj[whole ^ j] for j in range(whole + 1)]
    cut = [d - supported[j] - supported[whole ^ j] for j in range(whole + 1)]
    return supported, cut


def minimizers(cut, cap, rate, counts):
    """Rate is rational. Compare every original cut with every family."""
    whole = len(cut) - 1
    tests = [j for j in range(whole + 1) if j.bit_count() <= cap]
    choices = []
    for fam in families(whole):
        if any(a.bit_count() > cap for a in fam):
            continue
        # The pieces are disjoint so their bit masks add without carries.
        uncovered = whole ^ sum(fam)
        charge = sum(cut[a] for a in fam)
        choices.append((charge + rate * uncovered.bit_count(), uncovered))
        for j in tests:
            clipped = sum(cut[a & ~j] for a in fam)
            assert clipped <= charge + cut[j]
            counts["clips"] += 1
            if sum(bool(a & j and a & ~j) for a in fam) >= 2:
                counts["crossings"] += 1
    best = min(choices)[0]
    assert best <= rate * whole.bit_count()
    opt = {u for score, u in choices if score == best}
    for u in opt:
        assert all(2 * cut[j] >= rate * (u & j).bit_count() for j in tests)
    return opt, tests


def flag(m, k, counts):
    n = len(m[0])
    assert rank(m + k) == rank(m) == len(m)
    assert rank(k) == len(k)
    whole = (1 << n) - 1
    mm, cm = support(m, n)
    kk, ck = support(k, n)
    # Take the physical map to be the quotient by k, in any coordinates.
    visible = [x - y for x, y in zip(mm, kk)]
    for b in range(whole + 1):
        for o in range(whole + 1):
            w = b & o
            d = whole ^ o
            loss = visible[b] - visible[b & ~w]
            assert max(0, visible[b] - visible[d]) <= loss <= w.bit_count()
            counts["comparisons"] += 1
    for h, r, t, u in [(3, Fraction(1, 4), 2, Fraction(1, 2)),
                       (2, Fraction(1), 2, Fraction(1)),
                       (2, Fraction(1, 2), 1, Fraction(1, 2))]:
        bs, js = minimizers(cm, h, r, counts)
        os, ts = minimizers(ck, t, u, counts)
        for b, o in product(bs, os):
            w = b & o
            for cut, rate, tests in [(cm, r, js), (ck, u, ts)]:
                for j in tests:
                    assert 2 * cut[j] >= rate * (w & j).bit_count()
                    if (j & w) and (j & ~b):
                        counts["outside"] += 1
    return cm, ck, visible


def flags():
    counts = dict(clips=0, crossings=0, comparisons=0, outside=0)
    # The first three coordinates carry only M cuts, the last three only K cuts.
    m = [[1, 1, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0],
         [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]
    cm, ck, _ = flag(m, [[0, 0, 0, 1, 1, 1]], counts)
    assert [(cm[1 << i], ck[1 << i]) for i in range(6)] == [(1, 0)] * 3 + [(0, 1)] * 3
    # P adds coordinates. The first coordinate is decisive only inside B.
    _, _, v = flag([[1, 0], [0, 1]], [[1, -1]], counts)
    assert v[1] - v[0] == 1 and v[3] - v[2] == 0
    # Lift of a segment. Its slacks are x, 1-x, 2x, 3-3x, z, 2z, x+z.
    # z is unbounded above, and an independent free t touches no slack.
    def slack(x, z, _t):
        return [x, 1 - x, 2 * x, 3 - 3 * x, z, 2 * z, x + z]

    a = slack(0, 0, 0)
    assert a == slack(0, 0, -40)
    m = [[y - x for x, y in zip(a, b)] for b in [slack(1, 0, 2), slack(0, 1, 3)]]
    _, _, v = flag(m, m[1:], counts)
    assert v[-1] == 1 and v[15] == 0 and v[15 | 64] == 1
    # A real evaluation flag with a duplicate column and a zero column.
    m = [[x ** i for x in [-3, -1, 0, 2, 4, 4]] + [0] for i in range(4)]
    flag(m, m[:2], counts)
    assert [len(families((1 << n) - 1)) for n in (2, 6, 7)] == [5, 877, 4140]
    assert min(counts.values()) > 0
    return counts


LABELS = tuple(range(14))
TRIPLES = tuple(combinations(LABELS, 3))
SPLIT = TRIPLES.index((0, 6, 12))


def column(word):
    """R is the origin. Split one indicator on global orientation."""
    c = [int(word[i] == word[j] == word[k]) for i, j, k in TRIPLES]
    c.append(c[SPLIT] * int(word[0] < 0))
    c[SPLIT] -= c[-1]
    return c


def evaluate(c):
    # A row gives its mass on the split triple to both copies.
    y = c[:-1]
    y[SPLIT] += c[-1]
    return y


def labeled_test(positive, probes):
    # Signed literal numbers start at one. The last pair uses the extra bit.
    literals = [v for x in positive for v in (x, -x)]
    tight = [t for t, tri in enumerate(TRIPLES)
             if any(literals[i] == -literals[j] for i, j in combinations(tri, 2))]
    samples = []
    for bits in product((-1, 1), repeat=max(map(abs, positive))):
        word = [bits[abs(x) - 1] * (1 if x > 0 else -1) for x in literals]
        c = column(word)
        assert all(c[t] == 0 for t in tight)
        if SPLIT in tight:
            assert c[-1] == 0
        samples.append((bits, c))
    for a, b in probes:
        weights = [4 * x[a - 1] * x[b - 1] for x, _ in samples]
        assert sum(weights) == 0
        avg = [sum(w * c[t] for w, (_, c) in zip(weights, samples))
               for t in range(len(TRIPLES) + 1)]

        def edge(i, j):
            u, v = literals[i], literals[j]
            if {abs(u), abs(v)} != {a, b}:
                return 0
            return 1 if u * v > 0 else -1

        expected = [sum(edge(i, j) for i, j in combinations(tri, 2)) for tri in TRIPLES]
        assert any(expected) and all(expected[t] == 0 for t in tight)
        assert evaluate(avg) == [len(samples) * x for x in expected]
    return len(probes)


def split_factor():
    # Reversal preserves every point-law evaluation and changes the
    # actual column. The invisible direction belongs to the difference span.
    p, q = column([1] * 14), column([-1] * 14)
    assert p != q and evaluate(p) == evaluate(q)
    checks = 0
    # All signs on two fixed groups of three pairs each.
    for signs in product((-1, 1), repeat=6):
        labels = [x * (1 + i // 3) for i, x in enumerate(signs)]
        checks += labeled_test(labels + [3], [(1, 2)])
    # Every signed matching of two pairs per bank with an extra pair.
    for perm in permutations((1, 2)):
        for signs in product((-1, 1), repeat=2):
            qx = [x * y for x, y in zip(perm, signs)]
            checks += labeled_test([1, 2] + qx + [3, 4, 5], list(product((1, 2), (3, 4))))
    return checks, len(TRIPLES)


def fresh_rounds():
    """Three good groups, one scalar row per group and round.
    Each prescription is a fixed linear combination of the observed values.
    """
    signs = list(product((-1, 1), repeat=3))
    identity = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    cyclic = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]
    dense = [[1, -1, 1], [0, 2, -1], [1, 1, -1]]
    means = []
    for prescribed in [identity, cyclic, dense]:
        paths = [([], 3)]
        for _ in range(3):
            children = []
            for seen, prior in paths:
                dims = {}
                for s in signs:
                    extra = [[x - s[i] * int(i == j) for j, x in enumerate(row)]
                             for i, row in enumerate(prescribed)]
                    conditions = seen + extra
                    dims[s] = 3 - rank(conditions)
                    children.append((conditions, dims[s]))
                assert all(dims[s] + dims[tuple(-x for x in s)] <= prior for s in signs)
            paths = children
        mean = Fraction(sum(d for _, d in paths), len(paths))
        assert mean <= Fraction(3, 8)
        means.append(mean)
    # For the identity prescription, repeating the first fresh signs in
    # all rounds leaves the first-round dimension unchanged.
    reused = Fraction(sum(s.count(1) for s in signs), len(signs))
    assert means[0] == Fraction(3, 8) < reused == Fraction(3, 2)
    return tuple(map(str, means)), str(reused)


if __name__ == "__main__":
    print("Structural flags", flags())
    print("Signed products and point readings per product", split_factor())
    print("Three fresh rounds and identity with reused signs", fresh_rounds())
