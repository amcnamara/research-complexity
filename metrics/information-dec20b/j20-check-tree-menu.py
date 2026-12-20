"""Exact finite controls for the common-part check. Run with Python 3.13."""
from fractions import Fraction as F
from itertools import product, permutations

bits = list(product(range(2), repeat=6))
paths = [(0, 1, 2, 3, 4, 5), (0, 3, 4, 1, 2, 5), (1, 3, 5, 2, 4, 0)]
sides = [(0, 1, 2), (0, 3, 4)]


def matching(path, side):
    """Alternate edges on each run of crossing edges."""
    size = count = streak = 0
    for i, j in zip(path, path[1:]):
        if (i in side) != (j in side):
            count += 1
            streak += 1
            size += streak % 2
        else:
            streak = 0
    return size, count


def polarity(x, path, w):
    return (-1)**(w + sum(x[i]*x[j] for i, j in zip(path, path[1:])))


def idx(x, side):
    return sum(x[i] << j for j, i in enumerate(side))


def choices(a, shift):
    marginal = [0, 1, 0, a, 1, 2, 3, 1]
    return [F(marginal[(i+shift) % 8], sum(marginal)) for i in range(8)]


def check(kappa, alpha, rare):
    # Labels 0 and 1 are easy for one cut each (one crossing).
    # The remaining positive label crosses each cut at least twice.
    pi = [F(1, 2), F(1, 2)-rare, rare, F(0)]
    routing = [[1, 0, 0, 2], [4, 0, 0, 0], [5, 7, 4, 3], [0, 3, 1, 5]]
    denominator = 2*sum(map(sum, routing))
    common = bias = loss = total = F(0)
    trimmed = overlaps = 0
    for j, w in product(range(4), range(2)):
        lam = pi[j]/2
        target = [lam*(1+alpha*polarity(x, paths[j % 3], w))/64 for x in bits]
        data = []
        for a, u in enumerate(routing[j]):
            if not u:
                continue
            side = sides[a % 2]
            other = sorted(set(range(6))-set(side))
            m = F(u, denominator)
            row, col = choices(5**a, j+w), choices(3**a, a+w)
            T = kappa*lam/m
            part = [m*row[idx(x, side)]*col[idx(x, other)] for x in bits]
            keep = [8*max(row[idx(x, side)], col[idx(x, other)]) <= T for x in bits]
            data.append((m, side, part, keep))
        W = [sum(v) for v in zip(*(r[2] for r in data))]
        C = list(map(min, W, target))
        common += sum(C)
        total += sum(W)
        if j != 2:
            continue
        h = [polarity(x, paths[j], w) for x in bits]
        overlaps += sum(c > 0 and sum(d[2][i] > 0 for d in data) > 1
                        for i, c in enumerate(C))
        used = [F(0)]*len(bits)
        for m, side, part, keep in data:
            c = [p*v/t if t else F(0) for p, v, t in zip(part, C, W)]
            used = [v+z for v, z in zip(used, c)]
            signed = sum(p*s for p, s, k in zip(part, h, keep) if k)
            tail = sum(z for z, k in zip(c, keep) if not k)
            bias_i = sum(z*s for z, s in zip(c, h))
            rank, count = matching(paths[j], side)
            assert count >= 2
            assert 2**rank*signed**2 <= (kappa*lam)**2
            assert tail*kappa <= 2*(1+alpha)*m
            assert bias_i <= signed + m-sum(c) + tail
            trimmed += tail > 0
            bias += bias_i
            loss += m - sum(c)
        assert used == C
    assert total == 1
    assert loss <= 1-common
    assert alpha*rare <= 1-common+bias
    return trimmed, overlaps


if __name__ == "__main__":
    # Check the exact Gram-block formula for all orientations of a six-site path.
    side = sides[0]
    for path in permutations(range(6)):
        r, count = matching(path, side)
        assert 2*r >= count
        rows = [[polarity(x, path, 0) for x in bits if idx(x, side) == i]
                for i in range(8)]
        for row in rows:
            inner = [abs(sum(a*b for a, b in zip(row, v))) for v in rows]
            assert set(inner) <= {0, 8} and inner.count(8) == 8 // 2**r
    trials = [check(F(t), a, p) for t, a, p in product(
        (1, 4, 8, 16, 32, 128, 2**39), (F(1), F(1, 2), F(1, 99)),
        (F(1, 4), F(1, 11), F(1, 2**40)))]
    totals = [sum(v) for v in zip(*trials)]
    assert min(totals) > 0
    print("720 path Gram checks, trials, positive trims and overlapping cells", len(trials), totals)
