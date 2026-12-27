"""Exact stress tests for the separator proof, including off-promise outputs."""

from itertools import combinations, permutations, product
from random import Random


def tree(N, target, value, p):
    """Low bit first, with threshold leaves. Evaluate both branches."""
    if p == 0:
        return N >= target
    # The step doubles here. Pass the original digit number through the recursion.
    def visit(bit, base):
        if bit == p:
            return base >= target
        no = visit(bit + 1, base)
        yes = visit(bit + 1, base + (1 << bit))
        return no or (bool(value & (1 << bit)) and yes)
    return visit(0, N)


def code():
    cases = 0
    for J in range(1, 33):
        p = (J + 1).bit_length()
        for count in range(J + 1):
            for word in range(1 << p):
                out = tree(count, J + 1, word, p)
                assert out == (word + count >= J + 1)
                for cut in range(J + 2):
                    offset = J + 1 - cut
                    winner = count >= cut
                    if (winner and offset & ~word == 0) or (
                            not winner and word & ~offset == 0):
                        assert out == winner
                        cases += 1
    print("One-sided completions", cases)


def partitions():
    # Points have one data bit and two valid dual-rail tag pairs.
    # Tests are the data bit (weight 1) and both rails at weights w and 700.
    # Gap one on every pair. Use a short list with the requisite local order
    # but a reversed pair globally. Here m=5, b=1, D=1/2, ell=6.
    points = tuple(range(6))
    count = [int(i % 2) + 3 * (i // 4) for i in points]
    assert count[4] > count[1]
    H, ell = 96, 6
    trials = 0
    patterns = set()
    for w in (0, 1):
        def distance(i, j):
            data, low, high = ((i ^ j) >> q & 1 for q in range(3))
            return data + 2 * w * low + 1400 * high

        good_count = [0] * len(points)
        labels = ((1, 3, 5), (0, 2, 4))
        for i, j in product(*labels):
            if distance(i, j) <= 2 * H * ell:
                assert count[i] > count[j]
        for order in permutations(points):
            for r in range(1, H + 1):
                center = [next(t for t in order if distance(i, t) <= r * ell)
                          for i in points]
                good = [distance(i, center[i]) <= (r-1)*ell for i in points]
                for i in points:
                    good_count[i] += good[i]
                trials += 1
                config = (w, tuple(center), tuple(good))
                if config in patterns:
                    continue
                patterns.add(config)
                for i, j in product(points, repeat=2):
                    if center[i] == center[j]:
                        assert distance(i, j) <= 2*H*ell
                    elif good[i] and good[j]:
                        assert distance(i, j) > ell
                offsets = [5 - min((count[y] for y in labels[0] if
                                    center[i] == center[y]), default=5)
                           for i in points]
                # Each unspecified output can be chosen adversarially.
                for q in (1, 2, 4):
                    U = [i for i in labels[0] if good[i] and offsets[i] & q]
                    V = [i for i in labels[1] if good[i] and not offsets[i] & q]
                    for y, z in product(U, V):
                        assert (distance(y, z) - 1) // 2 > 1
                for i in points:
                    if not good[i]:
                        continue
                    for word in range(8):
                        if i % 2 and offsets[i] & ~word == 0:
                            assert tree(count[i], 5, word, 3)
                        if i % 2 == 0 and word & ~offsets[i] == 0:
                            assert not tree(count[i], 5, word, 3)
        assert min(good_count) * 16 > 15 * (720*H)
    print("Orders and radii", trials, "distinct assignments and good sets", len(patterns))


def level_composition():
    # All monotone tables on four bits. Simultaneously try both outputs of
    # a product separator everywhere it has no obligation, point by point.
    pts = range(16)
    covers = [(i, i | (1 << a)) for i in pts for a in range(4) if not i >> a & 1]
    tables = 0
    for mask in range(1, (1 << 16) - 1):
        h = [mask >> x & 1 for x in pts]
        if any(h[i] > h[j] for i, j in covers):
            continue
        Y = [i for i in pts if h[i] and not any(h[a] for a, b in covers if b == i)]
        Z = [i for i in pts if not h[i] and all(h[b] for a, b in covers if a == i)]
        # The tests are h (weight 16) and four bits (weights 1,2,4,8).
        score = [16*h[i] + i for i in pts]
        mid2 = min(score[i] for i in Y) + max(score[j] for j in Z)
        level = {i: abs(2*score[i] - mid2).bit_length()-1 for i in Y+Z}
        for x in Y + Z:
            can = {0}
            for j in range(max(level.values())+1):
                A = [1] if h[x] and level[x] == j else (
                    [0] if not h[x] and level[x] <= j else [0, 1])
                C = [1] if h[x] and level[x] <= j else (
                    [0] if not h[x] and level[x] == j else [0, 1])
                can = {(f | a) & c for f, a, c in product(can, A, C)}
                if level[x] <= j:
                    assert can == {h[x]}
        tables += 1
    assert tables == 166
    print("Nonconstant monotone tables", tables)


def tag_control():
    # Valid tags use the rails t_j and 1-t_j. H is AND of two data bits
    # there. Test all balanced splits and all zero-gate raw separators.
    tags = range(8)
    hard = 0
    pairs = 0
    for plus in combinations(tags, 4):
        minus = set(tags) - set(plus)
        literal = any(all((i >> j & 1) == s for i in plus) and
                      all((i >> j & 1) != s for i in minus)
                      for j, s in product(range(3), (0, 1)))
        # Both data bits individually fail on one of the two maximal losers.
        hard += not literal
        for y, z in product(plus, minus):
            assert any((y ^ z) & (1 << j) for j in range(3))
            pairs += 1
    assert hard == 64
    # All signed characters, both orientations. Same-tag reversals vanish.
    for y, z in product(tags, repeat=2):
        answers = [(((y & c).bit_count() & 1) ^ sign,
                    ((z & c).bit_count() & 1) ^ sign)
                   for c, sign in product(tags, (0, 1))]
        assert answers.count((1, 0)) == answers.count((0, 1)) == 4 * (y != z)
    print("Hard balanced tag splits", hard, "free tag-pair products", pairs)

    # A full-cube lift with nonempty bad products. h is threshold 2 on
    # four bits. Give h weight 6 and bit 0 weight 4. On a bad product
    # h=1 rows omit bit 0, while h=0 columns have bit 0.
    def word(x, t):
        a, b = t & 3, t >> 2
        valid = not (a & b) and (a | b) == 3
        force = bool(a & b)
        return (valid, int(force or valid and x.bit_count() >= 2),
                int(force or valid and x & 1))

    rows = [word(x, t) for x, t in product(range(16), repeat=2)]
    nbad = 0
    for y in rows:
        if not y[1]:
            continue
        for z in rows:
            if z[1]:
                continue
            g = 6 + 4 * (y[2] - z[2])
            B = 4 * (1-y[2]) * z[2]
            assert g >= 1
            if B > g:
                assert y[0] and z[0]
                nbad += 1
    assert nbad > 0
    print("Full lift high-reversal pairs", nbad)


def enlarge():
    random = Random(601123)
    products, corners, large, deleted = 0, 0, 0, 0
    classes = set()
    for trial in range(90):
        k = 1 + trial % 3
        r = (k-1).bit_length()
        Y = set(range(16*k))
        Z = set(range(16*k, 80*k))
        # Metric data only. Repeated positions allow coincident centers.
        def pos():
            return (random.choice((0, 5, 17, 101, 302, 700)) + random.randrange(5),
                    random.randrange(8))

        loc = {x: pos() for x in Y | Z}
        cost = {x: random.choice((1, 2, 3, 10, 100)) for x in Y | Z}
        if trial == 1:
            # k=2. Ties at distance 200 let the first and second sets
            # each meet the radius-100 ball, with a tight third group outside.
            for x in Y:
                loc[x], cost[x] = ((0, 100) if x < 12 else (10000, 0)), 1
            loc[0], loc[1], loc[11] = (-100, 0), (100, 0), (0, -100)
            for x in Z:
                loc[x], cost[x] = (-50, -50), 99
        if trial % 4 == 0:
            # The small-offset winners coincide in a tight group, and
            # nonuniform outliers need their own offsets subtracted.
            for x in range(6*k):
                loc[x], cost[x] = (0, 0), 1

        def D(x, z):
            return abs(loc[x][0]-loc[z][0]) + abs(loc[x][1]-loc[z][1])

        def far(x, z):
            return D(x, z) > cost[x] + cost[z]

        def high(x, z):
            return D(x, z) > (4*r+3)*(cost[x]+cost[z])

        def pads(X, opposite):
            if len(X) <= 7*k:
                return set(), []
            anchors = sorted(X, key=lambda x: (cost[x], x))[:6*k]
            tau = -1
            for A in combinations(anchors, k):
                # Optimize B by taking the k largest distances from A.
                vals = sorted((min(D(x, y) for x in A), y)
                              for y in anchors if y not in A)
                if vals[-k][0] > tau:
                    tau = vals[-k][0]
                    first = set(A)
                    second = {y for _, y in vals[-k:]}
            # Directly find a clustered k-set, independent of graph peeling.
            p = min(anchors, key=lambda x: sorted(D(x, y) for y in anchors)[k-1])
            cluster = set(sorted(anchors, key=lambda y: D(p, y))[:k])
            assert max(D(p, y) for y in cluster) <= r*tau
            top = set(sorted(X, key=lambda x: (D(x, p)-cost[x], x))[-k:])
            keep = X - set(anchors) - top
            sets = [first, second, cluster, top]
            assert all(len(S) == k for S in sets)
            for z in opposite:
                if any(high(x, z) for x in keep):
                    assert any(all(far(x, z) for x in S) for S in sets)
            return keep, sets

        def group(P, x):
            return next((i for i, S in enumerate(P) if all(far(x, t) for t in S)), None)

        Y1, left = pads(Y, Z)
        if trial == 1:
            assert all(group(left, z) == 2 for z in Z)
        Z1 = set(Z)
        for z in Z:
            if group(left, z) is None:
                assert not any(high(y, z) for y in Y1)
        for i, A in enumerate(left):
            old = {z for z in Z if group(left, z) == i}
            keep, right = pads(old, Y1)
            Z1 -= old - keep
            for y in Y1:
                j = group(right, y)
                if j is None:
                    assert not any(high(y, z) for z in keep)
            for j, B in enumerate(right):
                U = {y for y in Y1 if group(right, y) == j}
                for seed in sorted(U)[:5]:
                    V = {z for z in keep if high(seed, z)}
                    if not V:
                        continue
                    U0 = {y for y in U if all(high(y, z) for z in V)}
                    assert all(far(y, z) for y, z in product(U0 | A, V | B))
                    assert len(U0 | A) >= k and len(V | B) >= k
                    products += 1
                    large += (len(U0) > 1 and len(V) > 1)
                    corners += len(A)*len(B)
                    classes.update((i, j))
        assert len(Y-Y1) + len(Z-Z1) <= 35*k
        deleted += len(Y-Y1) + len(Z-Z1)
    assert products and large and classes == set(range(4))
    print("Enlarged products", products, "nontrivial sides", large,
          "added corners", corners, "points set aside", deleted)


if __name__ == "__main__":
    code()
    partitions()
    level_composition()
    tag_control()
    enlarge()
