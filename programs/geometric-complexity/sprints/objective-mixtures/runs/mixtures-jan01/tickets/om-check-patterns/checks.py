"""Exact fixtures for the bounded-pattern mixture review, using only the given masks."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

stats = Counter()


def pos(z):
    return max(z, 0)


def fraction(j, M):
    a = F((j + 1) // 2, 4 * M)
    return a if j % 2 else 1 - a


def branch(scores, M, penalties, log):
    """Check the selected tree with all entries, including previously collapsed ones."""
    l, u = min(scores), max(scores)
    if l == u:
        return [(l, penalties)]
    gap = (u - l) / (16 * M)
    for j in range(1, M + 2):
        v = l + fraction(j, M) * (u - l)
        if min(abs(x - v) for x in scores) >= gap:
            break
    else:
        raise AssertionError("no gap")
    log.append(j)
    low = tuple(min(x, l + 16 * M * pos(v - x)) for x in scores)
    high = tuple(max(x, u - 16 * M * pos(x - v)) for x in scores)
    assert set(low) == {x for x in scores if x < v}
    assert set(high) == {x for x in scores if x > v}
    assert j <= 2 * min(len(set(low)), len(set(high))) + 1
    left = [p + pos(x - v) for p, x in zip(penalties, scores)]
    right = [p + pos(v - x) for p, x in zip(penalties, scores)]
    return branch(low, M, left, log) + branch(high, M, right, log)


def bits(k, chosen):
    return tuple(int(i in chosen) for i in range(k))


def table(masks, weights):
    k = len(masks[0])
    assert all(len(a) == k == 3 * sum(a) for a in masks)
    assert len(weights) == len(masks) and min(weights) > 0
    total = sum(weights)
    means = [F(sum(w * a[i] for a, w in zip(masks, weights)), total)
             for i in range(k)]
    dist = [[F(sum(w * abs(a[i] - a[j]) for a, w in zip(masks, weights)), total)
             for j in range(k)] for i in range(k)]
    return means, dist


def words(k):
    for v in product((0, 1), repeat=k):
        hits = [i for i in range(k) if v[i]]
        for s, t in product((0, 1), repeat=2):
            yield hits, s, t


def check_brackets(k, a, b):
    """b stores twice the provisional bits. Check four times the identity."""
    er = [abs(2*x-y) for x, y in zip(a, b)]
    for hits, s, t in words(k):
        count = sum(a[i] for i in hits)
        target = t * (1-s) + (s-t) * count + count * (count-1) // 2
        approx = 4*t*(1-s) + 2*(s-t)*sum(b[i] for i in hits)
        # Every unhit single or pair contributes just its nonnegative error.
        charge = 2*k*sum(er)
        for i in hits:
            correction = 2*(s-t)*(2*a[i]-b[i])
            assert 2*er[i] + correction >= 0
            charge += correction
        for i, j in combinations(hits, 2):
            approx += b[i]*b[j]
            correction = 4*a[i]*a[j] - b[i]*b[j]
            assert 2*(er[i]+er[j]) + correction >= 0
            charge += correction
        assert approx >= 0 and approx+charge == 4*target + 2*k*sum(er)
        stats["mask-word identities"] += 1


def fixture(groups, weights, M):
    k = 3 * len(groups[0])
    masks = [bits(k, a) for a in groups]
    means, d = table(masks, weights)
    # Fixed probe for these fixtures only. The universal separation proof is analytic.
    scores = [sum(3**j * u for j, u in enumerate(row)) for row in d]
    m = len(set(zip(*masks)))
    assert len(set(scores)) == m <= M
    log = []
    leaves = branch(scores, M, [F(0)] * k, log)
    assert len(leaves) == m
    reps = [scores.index(score) for score, _ in leaves]
    penalty = [p for _, p in leaves]
    K = 16*M*k  # These fixtures admit separation constant one for this probe.
    for i in range(k):
        assert min(p[i] for p in penalty) == 0
        for e, j in enumerate(reps):
            assert K*penalty[e][i] >= k*d[i][j]
            stats["margins"] += 1
    # Three column choices depend only on the ordered leaves and label indices.
    # Each pair represents the two atoms of a probability measure of mass one.
    for ties in ([(0, 0)]*k, [(i % m, i % m) for i in range(k)],
                 [(i % m, (i+1) % m) for i in range(k)]):
        expected = [F(0)] * k
        for a, w in zip(masks, weights):
            pattern = tuple(a[j] for j in reps)
            b = [pattern[e]+pattern[f] for e, f in ties]
            for i in range(k):
                expected[i] += F(w * abs(2*a[i]-b[i]), 2*sum(weights))
            check_brackets(k, a, b)
        for i, (e, f) in enumerate(ties):
            paid = K*(penalty[e][i]+penalty[f][i])/2
            residual = sum(K*penalty[g][i]-k*d[i][reps[g]] for g in (e, f))/2
            assert residual >= 0 and residual+k*expected[i] == paid
            stats["terminal balances"] += 1
    stats["fixtures"] += 1
    return means, d, log


def collisions():
    # First four thresholds each fail on a different interior value.
    values = [F(i, 24) for i in (0, 1, 2, 22, 23, 24)]
    log = []
    branch(values, 6, [F(0)]*6, log)
    assert log[0] == 5
    # An exact margin is admissible.
    log = []
    branch([F(0), F(3, 64), F(1)], 4, [F(0)]*3, log)
    assert log[0] == 1
    # Pure masks at k=3. The left subtree of a three-leaf test is tied
    # throughout at the first price. Label 2 must switch sides at the second.
    for i, expected in [(0, [2, 4, 4]), (1, [1, 5, 1])]:
        _, d = table([bits(3, [i])], [1])
        x = [4*r[0]+r[1]+r[2] for r in d]
        assert x == expected
        v = min(x) + (max(x)-min(x))/12
        if i == 0:
            assert all(min(y, min(x)+48*pos(v-y)) == x[0] for y in x)
            assert pos(v-x[2]) == 0
        else:
            assert pos(v-x[2]) == F(1, 3)


def main():
    collisions()
    fixture([(0,)], [1], 2)
    a, b = [(0, 1), (2, 3), (4, 5)], [(1, 2), (3, 4), (5, 0)]
    p, d, _ = fixture(a, [1]*3, 3)
    q, e, _ = fixture(b, [1]*3, 3)
    assert p == q and d != e
    for h in (8, 80, 240):
        u, f, _ = fixture(a+b, [2**h-1]*3+[1]*3, 6)
        assert p == u and f[0][1] == F(2, 3*2**h)
    # Even and odd parity on three opposite pairs. Positions 6,7,8 are unused.
    parity = [[], []]
    for w in product((0, 1), repeat=3):
        parity[sum(w) % 2].append(tuple(2*i+t for i, t in enumerate(w)))
    first = fixture(parity[0], [1]*4, 7)
    second = fixture(parity[1], [1]*4, 7)
    assert first == second and set(parity[0]).isdisjoint(parity[1])
    print(dict(stats))


if __name__ == "__main__":
    main()
