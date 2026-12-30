"""Finite checks for (7)-(8). The smaller test graph forces a delayed owner."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

from tiles import clip, recode, sat


def graph(length):
    # Degree five. For length >= 6 all central ports are shared with leaves.
    slots = []
    for i in range(length):
        for h in range(5):
            if length >= 6 and i == 0:
                slots.append((0, h+1))
            elif length < 6 or i > 5 or h:
                slots.append((i,))
    return slots


def expand(length):
    edges = graph(length)
    neighbors = [set(j for j, e in enumerate(edges) if i in e) for i in range(length)]
    checks = 0
    for k in range(1, min(8, length)+1):
        for it in combinations(neighbors, k):
            assert len(set.union(*it))*4 > 15*k
            checks += 1
    return checks


def assign(scores, b):
    edges = graph(len(scores))
    x = list(scores)
    rounds = (2*b-1).bit_length()+1
    assert sum(t > 0 for t in x) <= 2*b
    for t in range(rounds):
        y = x.copy()
        for subset in edges:
            data = {}
            for i in subset:
                peer = max((x[j] for j in subset if j != i), default=0)
                y[i] = min(y[i], peer)
                lead = 16*rounds*(x[i]-peer)
                data[i] = sat(lead-1), sat(lead)
            assert sum(u > 0 for c, u in data.values()) <= 1
            yield t, data
        assert not any(x) or 2*sum(v > 0 for v in y) < sum(v > 0 for v in x)
        x = y
    assert not any(x)


def send(q, z, low, high, scores, w, out, stats, terminal=False):
    b, n = len(q), len(z)
    prev = low[:]
    for t, data in assign(scores, b):
        moves = []
        for i, (c, d) in data.items():
            a = prev[i]
            prev[i] = min(high[i], a+c)
            if a < prev[i]:
                assert d == 1
                moves.append((i, a, prev[i]))
        assert len(moves) <= 1
        if not moves:
            # Equal height clips cancel, including with arbitrary control flags.
            continue
        i, lo, hi = moves[0]
        stats["delayed" if t else "immediate"] += 1
        stats["partial"] += hi < high[i]
        stats["terminal"] += terminal
        left = [[sum(min(q[j][k*w+a], d) for k, (_, d) in data.items())
                 for a in range(w)] for j in range(b)]
        for j in range(b):
            assert left[j] == q[j][i*w:(i+1)*w]
            if not terminal:
                assert all(x in (0, 1) for x in left[j])
        for a in range(w):
            for col, value in enumerate(z[i*w+a]):
                # All other sources at this destination have unchanged heights.
                real = clip(value, hi)-clip(value, lo)
                assert abs(real) <= 1
                for j in range(b):
                    flag = left[j][a]
                    shift = 2*flag-1
                    out[j][col] += max(0, real+shift)-max(0, shift)
    assert prev == high


def trial(bmat, z, stats):
    b, n = len(bmat), len(z)
    u = list(map(recode, bmat))
    q = [[sat(3*x-1) for x in row] for row in u]
    out = [[0]*n for _ in range(b)]

    def amplitude(w):
        return [max(min(v, 1-v) for row in u for v in row[i:i+w])
                for i in range(0, n, w)]

    w = b
    scores = amplitude(w)
    high = [1-sat(8*x-1) for x in scores]
    # Separate top strips.
    for i, h in enumerate(high):
        for a in range(i*w, (i+1)*w):
            for j in range(b):
                assert not h or q[j][a] in (0, 1)
                for col, value in enumerate(z[a]):
                    out[j][col] += q[j][a]*clip(value, h)
    while w > 1:
        w //= 2
        low = [x for x in high for _ in range(2)]
        parent = [x for x in scores for _ in range(2)]
        scores = amplitude(w)
        high = [1-sat(8*x-1) for x in scores]
        send(q, z, low, high, parent, w, out, stats)
    send(q, z, high, [1]*n, scores, 1, out, stats, terminal=True)
    for j, row in enumerate(bmat):
        if all(x in (0, 1) for x in row):
            assert out[j] == [sum(v*z[k][t] for k, v in enumerate(row)) for t in range(n)]
            stats["intact"] += n


def run():
    rng = Random(118)
    stats = Counter()
    n, b = 16, 4
    print("small-set expansion", sum(expand(k) for k in (4, 8, 16)))
    # Place three potential ambiguities in distinct parent intervals, each
    # yielding two identical child scores. The fourth row remains intact.
    for r in range(48):
        rows = [[rng.randrange(2) for _ in range(n)] for _ in range(b)]
        z = [[F(rng.randint(-8, 8), 8) for _ in range(n)] for _ in range(n)]
        if r % 2:
            norm = sum(abs(v) for row in z for v in row)
            z = [[v/norm for v in row] for row in z]
        for j in range(3):
            a = 2*j+1 if r < 16 else rng.randrange(n)
            if r < 8:
                strength = F(1, 2)
            elif r < 16:
                strength = F(1, 2) if j == 0 else F(61, 128)
            else:
                strength = F(rng.choice((0, 1, 2, 4, 8, 9, 12, 15, 16, 31, 32)), 64)
            rows[j][a] = (1+(a+strength)/n)/2
        trial(rows, z, stats)
    assert all(stats[k] for k in ("intact", "delayed", "partial", "terminal"))
    print(dict(stats))


if __name__ == "__main__":
    run()
