"""Exact finite checks from the ticket root. Standard library only."""

from fractions import Fraction as F
from itertools import combinations, product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def matvec(a, x):
    return tuple(dot(row, x) for row in a)


def matmul(a, b):
    return tuple(tuple(dot(row, col) for col in zip(*b, strict=True)) for row in a)


def normalized(row):
    return tuple(F(x, sum(row)) for x in row)


def moments(p, f):
    mean = dot(p, f)
    return mean, dot(p, tuple(x*x for x in f)) - mean*mean


def laws():
    count = scores = returns = paths = 0
    worst = F(0)
    for w in product(range(3), repeat=6):
        rows = [w[2*i:2*i+2] for i in range(3)]
        cols = list(zip(*rows, strict=True))
        if not all(map(sum, rows+cols)):
            continue
        count += 1
        px = normalized(list(map(sum, rows)))
        py = normalized(list(map(sum, cols)))
        p, adj = list(map(normalized, cols)), list(map(normalized, rows))
        t = matmul(adj, p)
        assert matvec(p, (1, 1, 1)) == (1, 1)
        for codes in product(range(4), repeat=3):
            # Optimize the observer independently for each label and side.
            value = F(0)
            for m in set(codes):
                f = tuple(int(c == m) for c in codes)
                r = matvec(t, f)
                z = matvec(p, tuple(x-F(4, 3)*y for x, y in zip(f, r, strict=True)))
                value += dot(py, tuple(max(a, 0) for a in z))
            assert value <= F(1, 6)
            worst = max(worst, value)
            scores += 1
        tk = t
        for k in range(1, 4):
            for mask in range(1, 8):
                ind = tuple((mask >> i) & 1 for i in range(3))
                endpoint = matvec(tk, ind)
                for eta in (F(1, 16), F(1, 4), F(1, 2)):
                    small = sum(px[i] for i in range(3) if ind[i] and endpoint[i] < eta)
                    assert small*small <= eta
                    returns += 1
            tk = matmul(t, tk)
        # Scalar martingale variance along a two-resampling walk.
        forecast = [(1, -1, 0)]
        kernels = [p, adj, p, adj]
        for kernel in kernels:
            forecast.append(matvec(kernel, forecast[-1]))
        tt = matmul(t, t)
        for start in range(3):
            m, var = moments(tt[start], forecast[0])
            assert m == forecast[4][start]
            # Sum conditional squared changes forward in reverse forecast order.
            law = tuple(int(i == start) for i in range(3))
            total = 0
            for j in reversed(range(4)):
                kernel = kernels[j]
                local = tuple(moments(row, forecast[j])[1] for row in kernel)
                total += dot(law, local)
                law = tuple(dot(law, col) for col in zip(*kernel, strict=True))
            assert law == tt[start] and total == var
            paths += 1
    print("laws, codes, maximum score, return tests, path variances",
          count, scores, worst, returns, paths)


def graphs():
    # Four symmetric threshold graphs stacked from broadest to narrowest.
    # Level 1 covers losses, 2 observer deletions, 3 supplier deletions,
    # 4 final high-degree checks. All opposite predictions must be at level 4.
    n = 4
    universe = (1 << n) - 1
    indices = range(n)
    pairs = list(combinations(indices, 2))
    members = [[i for i in indices if (s >> i) & 1] for s in range(1 << n)]
    size = int.bit_count
    checked = asymmetric = losses = 0
    patterns = set()
    for assignment in product(range(5), repeat=len(pairs)):
        masks = [[0]*n for _ in range(4)]
        for (i, j), level in zip(pairs, assignment, strict=True):
            for layer in masks[:level]:
                layer[i] |= 1 << j
                layer[j] |= 1 << i
        pay, obs, sup, high = masks
        for true in range(1, universe + 1):
            # Allow one internal neighbor at each nonbad anchor.
            good = sum(1 << i for i in members[true] if size(pay[i] & true) <= 1)
            known = true ^ good
            x = y = universe
            anchors = 0
            for i in members[good]:
                if size(sup[i] & x) > 1:
                    anchors += 1
                    x &= ~sup[i]
                    y &= ~obs[i]
                    known |= pay[i] & true
            assert not (y & ~x)
            assert size(known) <= size(true ^ good) + anchors
            keep = sum(1 << i for i in members[y] if size(high[i] & y) <= 1)
            assert not (true & ~(known | keep))
            checked += 1
            asymmetric += x != y
            losses += bool(true & ~y)
            patterns.add((keep, tuple(high)))
    split = 0
    for keep, high in patterns:
        for labels in product((-1, 0, 1), repeat=n):
            pos = [i for i in members[keep] if labels[i] == 1]
            neg = [i for i in members[keep] if labels[i] == -1]
            if pos and neg and all(high[i] & (1 << j) for i in pos for j in neg):
                assert len(pos) == len(neg) == 1
                split += 1
    print("graph/true-set tests, unequal residuals, paid losses, split tests",
          checked, asymmetric, losses, split)


def overlap():
    # Every listed vertex covers the actual question. Transfers on other
    # pair comparisons can only remove false vertices when legal tests pass.
    checked = unfiltered = 0
    for n in range(1, 5):
        vertices = list(range(n))
        pairs = list(combinations(vertices, 2))
        for mask in range(1, 1 << n):
            true = [i for i in vertices if mask & (1 << i)]
            for signs in product((-1, 1), repeat=n):
                b = signs[true[0]]
                if any(signs[i] != b for i in true):
                    continue
                free = [(i, j) for i, j in pairs if i not in true and j not in true]
                for choices in product((-1, 1), repeat=len(free)):
                    tests = dict(zip(free, choices, strict=True))
                    keep = set(vertices)
                    for i, j in pairs:
                        bit = tests.get((i, j), b)
                        if signs[i] != bit:
                            keep.discard(i)
                        if signs[j] != bit:
                            keep.discard(j)
                    assert keep.issuperset(true) and {signs[i] for i in keep} == {b}
                    unfiltered += signs[0] != b
                    checked += 1
    print("overlap tests, wrong first answer without filtering", checked, unfiltered)


def constants():
    assert (F(7, 24))**2 > F(1, 12)
    # Count all balanced fingerprints for the sixteen-letter control.
    hits = sum((0 in a) == (1 in a) for a in combinations(range(16), 8))
    assert F(hits, 12870) == F(7, 15)
    print("control match and mismatch", F(2, 3)+F(1, 90),
          F(2, 3)*F(hits, 12870)+F(1, 90))
    for m, jump, root, detect, mass, none in (
        (4, F(3, 10), F(2), F(8, 25), F(1, 6), F(1, 6)),
        (5, F(29, 100), F(2237, 1000), F(324, 1000), F(1, 21), F(1, 100))
    ):
        assert root*root >= m
        assert root*jump < F(13, 20)
        assert 1 - F(m-1, 10*m)/jump**2 >= mass
        assert m*2 < 16
        assert F(1, 3) - F(4, 1000) - root/1000 > F(13, 40)
        assert detect <= F(13, 40)-F(1, 1000)
        low = (7*(detect-F(2, 1000))-1)/6
        err = F(10 + m, 10**6)/mass
        assert low*(1-none-err)-F(4, 3)*err > (root-1)/6
        assert mass*none/2 - F(1, 10**4) > (F(1, 100) if m == 4 else F(1, 10000))
        assert root*F(4, 1000) <= F(1, 100)
        print("labels, selected score, joint mass bound", m, low, mass*none)


if __name__ == "__main__":
    constants()
    laws()
    graphs()
    overlap()
