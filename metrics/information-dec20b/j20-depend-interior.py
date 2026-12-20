"""Interior table checks. Exact arithmetic, no external packages."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random


def hist(words, d):
    counts = Counter(words)
    return tuple(counts[i] for i in range(1 << d))


def margins(words, d):
    return tuple(sum(t >> j & 1 for t in words) for j in range(d))


def fit(x, d):
    # Multiplicative coefficients of the log-quadratic truncation.
    values = [F(x[0])]
    for i in range(1, 1 << d):
        values.append(F(x[i], prod(values[j] for j in range(i) if i & j == j))
                      if i.bit_count() < 3 else F(1))
    y = [prod(v for j, v in enumerate(values) if i & j == j) for i in range(1 << d)]
    return tuple(v/sum(y) for v in y)


def mask(x, d):
    for i, j, k in combinations([1 << h for h in range(d)], 3):
        for a in range(1 << d):
            if not a & (i+j+k):
                if x[a]*x[a+j+k]*x[a+i+j]*x[a+i+k] != x[a+i]*x[a+j]*x[a+k]*x[a+i+j+k]:
                    return False
    return True


def exchange(start, end, d):
    # First construct a path, then allocate fresh pairs for all its moves.
    assert margins(start, d) == margins(end, d)
    left = list(start)
    moves = []
    for h in range(d):
        j = 1 << h
        a = [i for i in range(len(left)) if left[i] & j and not end[i] & j]
        b = [i for i in range(len(left)) if end[i] & j and not left[i] & j]
        for i, k in zip(a, b, strict=True):
            if left[i] ^ left[k] != j:
                moves.append((left[i], left[k], j))
            left[i] ^= j
            left[k] ^= j
    assert left == list(end)
    debit = Counter(a for m in moves for a in m[:2])
    needed = max((debit[x]-Counter(start)[x] for x in debit), default=0)
    extra = max(0, needed)
    frozen = Counter(start + list(range(1 << d))*extra)
    frozen.subtract(debit)
    assert min(frozen.values()) >= 0
    outputs = []
    for u, v in product(range(2), repeat=2):
        out = list(frozen.elements())
        for a, b, j in moves:
            out.extend(((a & j if u else b & j) | ((b if not v else a) & ~j),
                        (b & j if u else a & j) | ((a if not v else b) & ~j)))
        expected = (start if u == v else end)+list(range(1 << d))*extra
        assert hist(out, d) == hist(expected, d)
        outputs.append(out)
    for site in zip(*outputs):
        for j in range(d):
            p, q, r, s = (x >> j & 1 for x in site)
            assert p+s == q+r
    return extra, len(moves)


def reflected(d, odds, n):
    # Integer reference type weights grouped by fixed margins.
    m = 1 << d
    levels = {tuple([0]*m): 1}
    for _ in range(n):
        updated = Counter()
        for t, v in levels.items():
            for i, a in enumerate(odds):
                updated[t[:i]+(t[i]+1,)+t[i+1:]] += v*a
        levels = updated
    groups = {}
    for t, v in levels.items():
        key = margins([i for i, z in enumerate(t) for _ in range(z)], d)
        groups.setdefault(key, {})[t] = v
    pairs = 0
    for weights in groups.values():
        # Use a feasible reference type as reflection center for this finite test.
        center = max(weights, key=weights.get)
        out = Counter()
        for t, mass in weights.items():
            r = tuple(2*a-b for a, b in zip(center, t))
            common = min(mass, weights.get(r, 0))
            out[t] += 2*mass-common
            out[r] += common
            pairs += int(common > 0 and t != r)
        assert out == Counter({k: 2*v for k, v in weights.items()})
    return len(groups), pairs


if __name__ == "__main__":
    tests = 0
    for w in product((1, 2, 3), repeat=8):
        q = fit(w, 3)
        assert mask(q, 3)
        assert mask(w, 3) == (q == tuple(F(a, sum(w)) for a in w))
        tests += 1
    print("mask", tests)
    rng = Random(31415)
    moves = sparse = 0
    for d in range(3, 7):
        for _ in range(100):
            w = [rng.randrange(1 << d) for _ in range(20)]
            z = [sum((x >> j & 1) << j for j, x in enumerate(row))
                 for row in zip(*(rng.sample(w, len(w)) for _ in range(d)))]
            # Cancel common cells before constructing the assignment.
            a, b = Counter(w), Counter(z)
            extra, count = exchange(list((a-b).elements()), list((b-a).elements()), d)
            moves += count
            sparse += int(extra > 0)
    print("moves, needing extra cells", moves, sparse)
    print("margin groups and matched reflections", reflected(3, [1, 1, 1, 2, 1, 2, 2, 8], 10))
