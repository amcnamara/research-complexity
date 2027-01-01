"""Exact checks for pools.md on the stated common-winner family.

All probabilities in the row and clipping tests are multiplied by one common
integer denominator. The column test also takes fractional terminal masses.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

stats = Counter()


def slot_tree(entries, m, k):
    """Section 2, including branches with partly clipped copies."""
    # Entries are (q, set of labels with y_i=q). Zero entries can be dropped:
    # every score in (4) is nonnegative.
    if not entries or not m:
        return []
    largest = max(q for q, _ in entries)
    out = []
    for j in range(m):
        clip = lambda x: min(largest, max(0, m*x - j*largest))
        rows = [(clip(q), bits) for q, bits in entries]
        scores = [a * (1 + sum(1 << i for i in bits)) for a, bits in rows]
        top = max(scores)
        T = tuple(max(s + a*(i in bits) for s, (a, bits) in zip(scores, rows)) - top
                  for i in range(k))
        assert min(T) >= 0 and max(T) <= largest
        out.append((largest, T))
        reduced = []
        for q, bits in entries:
            # If y_i is q only the second argument of the max can contribute.
            new = max(min(q, largest-T[i] if i in bits else T[i]) for i in range(k))
            if new:
                reduced.append((new, bits))
        out.extend(slot_tree(reduced, m-1, k))
    return out


def covering(entries, k):
    assert len(set(bits for _, bits in entries)) <= 4
    slots = slot_tree(entries, 4, k)
    assert len(slots) <= 64
    for q, bits in entries:
        assert any(L >= q and all(t == L*(i in bits) for i, t in enumerate(T))
                   for L, T in slots)
    stats["coverage lists"] += 1
    return slots


def row(k, core, edges, extra, beta):
    """For every assignment verify the true mask, its weight and the margin."""
    core, extra = frozenset(core), frozenset(extra)
    r = k//3
    assert len(core) == r-2 and len(extra) == r
    pool = Counter()
    for pair, weight in edges.items():
        assert weight >= 0 and len(pair) == 2 and core.isdisjoint(pair)
        if weight:
            pool[frozenset(pair)] += weight
    if core <= extra and beta:
        pool[extra-core] += beta
        beta = 0
    law = Counter({core | pair: w for pair, w in pool.items()})
    if beta:
        law[extra] += beta
    den = sum(law.values())
    assert den > 0 and all(len(mask) == r for mask in law)
    p = [0] * k
    P = [[0]*k for _ in range(k)]
    for mask, w in law.items():
        for i in mask:
            p[i] += w
            for j in mask:
                P[i][j] += w
    entries = []
    for h, ph in enumerate(p):
        t = den - ph
        values = [pi - x for pi, x in zip(p, P[h])]
        q = max(0, t - 2*sum(min(x, t-x) for x in values))
        if not q:
            continue
        y = [min(q, max(0, 2*x-t)) for x in values]
        assert set(y) <= {0, q}
        bits = frozenset(i for i, a in enumerate(y) if a)
        assert h not in bits and 2*law[bits] > t
        entries.append((q, bits))
    stats["max patterns"] = max(stats["max patterns"], len({bits for _, bits in entries}))
    slots = covering(entries, k)
    L, T = (0, [0]*k)
    assigned = Counter()
    if beta:
        assert (beta, extra) in entries
        L, T = next((L, T) for L, T in slots if L >= beta and
                    all(x == L*(i in extra) for i, x in enumerate(T)))
        assigned[extra] = beta
    found = min([L] + [den-pi+x for pi, x in zip(p, T)])
    assert found == beta
    total = den - found
    marginal = [min(total, max(0, pi-min(x, found))) for pi, x in zip(p, T)]
    assert marginal == [sum(w for e, w in pool.items() if i in core or i in e)
                        for i in range(k)]
    outside = sorted(set(range(k))-core, key=lambda i: (-marginal[i], i))
    M = [total] + sorted(marginal, reverse=True)
    gap = [M[r-2+j]-M[r-1+j] for j in range(3)]
    base = []
    for j in range(3):
        bits = [min(gap[j], max(0, x-M[r-1+j])) for x in marginal]
        labels = frozenset(i for i, x in enumerate(bits) if x)
        assert set(bits) <= {0, gap[j]}
        if gap[j]:
            assert labels == core | set(outside[:j])
        base.append(labels)
    grouped = [Counter() for _ in gap]
    for edge, w in pool.items():
        ell = next(j for j in range(3) if outside[j] not in edge)
        j = max(range(ell+1), key=gap.__getitem__)
        assert gap[j] > 0
        remaining = edge - base[j]
        assert len(remaining) <= 2 and remaining.isdisjoint(base[j])
        grouped[j][remaining] += w
        assigned[base[j] | remaining] += w
    assert assigned == law
    for j, weights in enumerate(grouped):
        mass = sum(weights.values())
        assert mass <= 27*gap[j]
        assert k*mass + sum(w*len(R) for R, w in weights.items()) <= 27*(k+2)*gap[j]
        stats["used gap " + str(j)] += int(mass > 0)
    stats["rows"] += 1
    stats["mask entries"] += len(law)


def fixtures():
    # A repeated pattern straddling several bin boundaries, with other very
    # small weights, including alternatives tied at the runner-up score.
    patterns = [frozenset({j}) for j in range(4)]
    for sizes in product((1, 2, 3, 4, 2**80), repeat=4):
        entries = list(zip(sizes, patterns)) + [(1, patterns[-1]), (2, patterns[1])]
        covering(entries, 6)
    # The full list of four different concentrated patterns can occur.
    row(9, [0], {(1, 2): 40, (1, 3): 2, (2, 4): 1}, [1, 2, 5], 10)
    assert stats["max patterns"] == 4
    # p_0 = p_1 despite 0 being in the core and 1 outside it.
    row(9, [0], {(1, 2): 5, (3, 4): 3}, [1, 6, 7], 3)
    # No weight cutoff. Arbitrarily close, equal, zero, dominant or absorbed.
    huge = 10**100
    for w in (0, 1, huge-1, huge, huge+1):
        for b in (0, 1, huge-1, huge, huge+1, huge**2):
            row(9, [0], {(1, 2): w, (3, 4): huge, (2, 4): 1}, [1, 2, 5], b)
    for b in combinations(range(9), 3):
        row(9, [0], {}, b, 1)
        row(9, [0], {(1, 2): 1, (3, 4): 1, (5, 6): 1}, b, 1)
    for w in product(range(3), repeat=5):
        row(6, [], dict(zip(combinations(range(5), 2), w)), [3, 5], 1)
    rng = Random(7321)
    for r in (3, 4, 5, 8, 16):
        k = 3*r
        for _ in range(80):
            ids = rng.sample(range(k), k)
            edges = list(combinations(ids[r-2:], 2))
            weights = {e: rng.choice((1, 3, 4, 5, 7, 2**80))
                       for e in rng.sample(edges, rng.randint(1, len(edges)))}
            row(k, ids[:r-2], weights, rng.sample(range(k), r),
                rng.choice((0, 1, 2**80, 2**82)))
    # The exact half-up half-down family from repair.md, at the same supports.
    r, t = 32, 8
    k = 3*r
    for delta in (0, t, -t):
        for bits in product(range(2), repeat=t//2):
            extra = set(range(1, r-t//2+1)) | {r-1+2*j+b for j, b in enumerate(bits)}
            # Scale by 64*k*t. Move one fixed core member into every pair.
            weights = {(0, r-1+i): 64*k-1 + (-1)**i * delta for i in range(t)}
            row(k, list(range(1, r-1)), weights, extra, t)
            stats["repair rows"] += 1


def column_checks():
    # Check (8) for one remaining set at a time. It is linear in all weights.
    k = 4
    pairs = list(combinations(range(k), 2))
    bits = list(product((0, 1), repeat=k))
    for b, y, x in product(bits, repeat=3):
        diff = [i-j for i, j in zip(b, y)]
        err = list(map(abs, diff))
        pair_terms = [err[i]+err[j]+x[i]*x[j]*(b[i]*b[j]-y[i]*y[j]) for i, j in pairs]
        assert min(pair_terms) >= 0
        outside = [i for i in range(k) if not b[i]]
        for size in range(3):
            for R in combinations(outside, size):
                extra = sum(x[i] for i in R)
                inc = [err[j]+x[i]*x[j]*diff[j] for i in R for j in range(k)]
                assert min(inc, default=0) >= 0
                for s, t in product((0, 1), repeat=2):
                    def loss(mask):
                        n = sum(a*v for a, v in zip(mask, x)) + extra
                        return t*(1-s)+(s-t)*n+n*(n-1)//2
                    singles = [err[j]+(s-t)*x[j]*diff[j] for j in range(k)]
                    assert min(singles) >= 0 and loss(y) >= 0
                    paid = loss(y) + sum(singles) + sum(pair_terms) + sum(inc)
                    assert paid == loss(b) + (k+size)*sum(err)
                    stats["column identities"] += 1
                    stats["overlap predictions"] += int(any(y[i] for i in R))


def fractional():
    """Tiny signed instance of (7) with one terminal, all corners and mid-splits.

    Use only the r=2 rows on masks 01, 02, 34. The two terminal readings
    are L-T and T with L=F0, T=F2. The fixed columns z precede the rows.
    """
    k = 6
    K = 27*(k+2)
    C = (((), ()), ((0,), (-1,)), ((0, 0), (1, 0)), ((1, 0, -1), (0, 0, 1)))
    B = [0, 0, 0, K]
    U = B.copy()
    for i in (2, 1, 0):
        S = sum(U[j]*max(abs(c[i]) for c in C[j]) for j in range(i+1, 4))
        B[i], U[i] = 1+S, 1+2*S
    columns = []
    for split in product((F(0), F(1, 2), F(1)), repeat=4):
        z = [None]*4
        for i in reversed(range(4)):
            total = B[i] + sum(z[j][h]*C[j][h][i] for j in range(i+1, 4)
                               for h in (0, 1))
            assert 1 <= total <= U[i]
            z[i] = (total*(1-split[i]), total*split[i])
        columns.append(z)
    for a, b, c in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0),
                    (2, 1, 3), (3, 2, 1), (1, 3, 2)):
        den = a+b+c
        p0, p1, p2 = F(a+b, den), F(a, den), F(b, den)
        direct = ((0, 2*p0-1), (0, p1), (0, -p2), (0, 0))
        maxima, slacks = [], []
        for j, pair in enumerate(C):
            alt = [direct[j][h] + sum(v*m for v, m in zip(coeffs, maxima))
                   for h, coeffs in enumerate(pair)]
            maxima.append(max(alt))
            slacks.append([max(alt)-v for v in alt])
        L, T = maxima[0], maxima[2]
        assert 0 <= T <= L and maxima[-1] == max(L-T, T)
        support = sum(x*y for x, y in zip(B, maxima))
        readings = []
        for z in columns:
            reading = sum(z[i][h]*direct[i][h] for i, h in product(range(4), range(2)))
            readings.append(reading)
            loss = sum(z[i][h]*slacks[i][h] for i, h in product(range(4), range(2)))
            assert support - reading == loss >= 0
            if L > 0 and T in (0, L):
                wrong = z[-1][int(T == 0)]
                paid = (k+2)*L
                assert paid <= K*L
                assert wrong*L == (wrong/K)*paid + wrong*(L-paid/K)
                stats["fractional terminal splits"] += int(0 < wrong < K)
            stats["support identities"] += 1
        assert max(readings) == support


if __name__ == "__main__":
    fixtures()
    column_checks()
    fractional()
    for key, value in sorted(stats.items()):
        print(key, value)
