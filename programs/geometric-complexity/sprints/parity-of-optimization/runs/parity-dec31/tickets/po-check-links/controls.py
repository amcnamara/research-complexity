"""Small exact stress tests. Only the scalar consequences are sampled here."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, prod

# Two-bit control in independent coordinates u = (H_empty, H_1, H_2, H_12).
# Four defining comparisons, one comparing y_1 and y_2, a second copy
# of the H_1 comparison, and an identical-arm maximum. Two sum gates.
G = 7
D = 2**(G + 2 + 1)
K = 1 + G * factorial(4) * D**4 + 2 * 4 * D
M = 2 * G * (K + 1)**G
ALL = range(4)


def checked_channels(u, right):
    a, p, q, z = u
    gaps = (a, p, q, z, abs(p - q), p, 0)
    # Opposing choices across p=q. Each tuple names one word's old rows.
    uses = ((0,), (2, 4), (2,), (3,)) if right else ((0,), (5,), (5, 4), (3,))
    assert tuple(sum(gaps[i] for i in use) for use in uses) == u
    y = [0, *sorted(gaps)]
    b = [max(0, v - K * t) for t, v in zip(y, y[1:])]
    groups = [{i for i, r in enumerate(gaps) if r >= y[j+1]} if t else set()
              for j, t in enumerate(b)]
    out, totals = {}, [0] * 4
    for i, r in enumerate(gaps):
        paid = [min(t, max(0, r - K * y[j])) for j, t in enumerate(b)]
        assert paid == [t if i in group else 0 for t, group in zip(b, groups)]
        rem = 2 * G * r - sum(paid)
        upto = y.index(r)
        choice = max(range(upto), key=b.__getitem__) if r else None
        if r:
            assert i in groups[choice] and G*r <= rem <= M*b[choice]
        for j, t in enumerate(b):
            f = min(rem, M*t)
            for side, value in enumerate((f, M*t - f)):
                if not value:
                    continue
                support = set()
                for x, use in enumerate(uses):
                    weight = len(groups[j].intersection(use))
                    if not side and j == choice and i in use:
                        weight += G*M
                    if weight:
                        support.add(x)
                        totals[x] += weight * value
                assert support == {x for x in ALL if groups[j].intersection(uses[x])}
                out[j, i, side] = support
    assert totals == [2*G*G*M*v for v in u]
    old = [{x for x in ALL if i in uses[x]} for i in range(G)]
    return out, old


def boundary():
    hits = disagreements = 0
    # Integer rescaling leaves room for a one-unit displacement on either
    # side of the tie, including ties at the exact separation threshold.
    scale = 16 * G * M * (K + 1)
    for a, p, z in product((1, K, K+1), (1, K+1), (0, 1, K-1, K, K+1, M+1)):
        center = (scale*a, scale*p, scale*p, scale*z)
        common, _ = checked_channels(center, True)
        left, old_l = checked_channels((scale*a, scale*p-1, scale*p, scale*z), False)
        right, old_r = checked_channels((scale*a, scale*p+1, scale*p, scale*z), True)
        assert old_l[2] != old_r[2] and old_l[5] != old_r[5]
        disagreements += 2
        for channel, support in common.items():
            assert left[channel] == support == right[channel]
            hits += 1
    print("tie controls, old discrepancies and positive channel checks", disagreements, hits)


def slack(w):
    a, s, t, p = w
    return a, a-s, a-t, a-s-t-p


def chart(w):
    a, *y = w
    q = (1, 1, -2)
    e = sum(min(abs(t), abs(t-a*v)) for t, v in zip(y, q))
    c = [min(max(0, a), max(0, (4 if i < 2 else -2)*y[i] - 2*a)) for i in range(3)]
    d = [v*b-t for v, b, t in zip(q, c, y)]
    debt = -sum(min(t, 0) for t in d)
    eta = max(0, min(2*a-8*e, a-debt))
    xi = [min(eta, max(0, t-debt)) for t in d]
    phi = (a-eta, *(t-v*min(b, eta)+r for t, v, b, r in zip(y, q, c, xi)))
    if not eta:
        assert a <= 4*e and phi == w and not any(xi)
    else:
        assert set(c) <= {0, a} and e == sum(map(abs, d))
        code = (1, *(v * (b == a) for v, b in zip(q, c)))
        assert tuple(r + eta*z + v for r, z, v in
                     zip(slack(phi), slack(code), slack((0, *(-x for x in xi))))) == slack(w)
        if min(slack(w)) >= 0:
            assert min(slack(phi)) >= 0 and min(slack(code)) >= 0
    return eta, xi, phi


def det(rows):
    def sign(p):
        return (-1)**sum(p[i] > p[j] for i, j in combinations(ALL, 2))
    return sum(sign(p)*prod(rows[i][p[i]] for i in ALL) for p in permutations(ALL))


def lists():
    trials = 0
    for a in (-1, 0, 8, 12, 16, 32):
        for z in product((0, 1), (0, 1), (0, -2)):
            for d in product(range(-2, 3), repeat=3):
                chart((a, *(a*t-v for t, v in zip(z, d))))
                trials += 1

    # The coordinate suppliers have the same supports on all four
    # approaches, including when their gaps at the price itself vanish.
    codes = [(1, a, b, -2*a*b) for a, b in product((0, 1), repeat=2)]
    for z in codes:
        assert chart(z) == (1, [0, 0, 0], (0, 0, 0, 0))
        rows = []
        for j in ALL:
            d = [1 + (i == j) for i in range(3)]
            w = (64, *(64*t-u for t, u in zip(z[1:], d)))
            assert min(slack(w)) > 0 and chart(w) == (64, d, (0, 0, 0, 0))
            rows.append(w)
        assert det(rows) != 0

    for h in (1, 2, 5):
        tables = []
        labels = range(1, h+1)
        for j, z in enumerate(codes):
            rows = []
            for x, m in enumerate(slack(z)):
                choices = [set()]
                if m:
                    choices = [{i for i in labels if mask & (1 << (i-1))}
                               for mask in range(1, 2**h)]
                for chosen in choices:
                    weights = [Fraction(m, sum(chosen)) if i in chosen else 0 for i in labels]
                    assert sum(i*w for i, w in zip(labels, weights)) == m
                    assert {i for i, w in zip(labels, weights) if w > 0} == chosen
                # For five labels take alternating and overlapping selections
                # with the last label always empty. All local splits tested above.
                if h == 5 and m:
                    choices = [{1 + (j+x) % 4, 1 + (2*j+x) % 4}]
                rows.append(choices)
            tables.append([tuple(frozenset(x for x in ALL if i in row[x]) for i in labels)
                           for row in product(*rows)])
        count = 0
        for table in product(*tables):
            for row, code in zip(table, codes):
                assert set().union(*row) == {x for x, m in enumerate(slack(code)) if m}
            count += 1
        assert count == (3**10 if h == 2 else 1)
        print("labels and simultaneous list tables", h, count)
    print("coordinate trials and independent frames", trials, len(codes))


def subsets(mask, size):
    return [sum(1 << i for i in t) for t in combinations(
        [i for i in range(mask.bit_length()) if mask & (1 << i)], size)]


def incidence(k, r):
    # Cross-row test. Keep the same family B fixed while varying C.
    # Families may contain edges with *two* vertices outside C.
    v = (1 << k) - 1
    edges = subsets(v, r)

    def internal(s):
        return sum(1 << j for j, e in enumerate(edges) if not e & ~s)

    def forbidden(s):
        return sum(1 << j for j, e in enumerate(edges) if (e & ~s).bit_count() == 1)

    masks = {s: (internal(s), forbidden(s)) for s in range(v+1)}
    counts = Counter()
    for n in range(2*r, k+1):
        rows = subsets(v, n)
        extensions = {c: [(masks[s][0],
                           [(masks[s | u][0] & ~masks[s][0]) for u in subsets(c ^ s, 1)])
                          for s in subsets(c, 2*r-1)] for c in rows}
        for family in range(1, 1 << len(edges)):
            first = []
            for c in rows:
                inside, bad = masks[c]
                if family & bad or not family & inside:
                    continue
                # Least integer b giving the density premise on this row.
                occupied = (family & inside).bit_count()
                total = comb(n, r)
                b = ((total-1)//occupied).bit_length()
                first.append(b)
                num = den = 0
                found = False
                for internal_s, links in extensions[c]:
                    weight = (family & internal_s).bit_count()
                    missed = sum(not family & mask for mask in links)
                    num += weight * missed
                    den += weight
                    if weight and missed <= b*(n-2*r+1)//r:
                        found = True
                assert den > 0 and r*num <= b*(n-2*r+1)*den and found
                counts["eligible"] += 1
                counts["outside"] += bool(family & ~inside)
                counts["fractional"] += b*(n-2*r+1) % r != 0
            if not first:
                continue
            for b in sorted({0, *first, 2*k}):
                d = 2*r-1 + b*(n-2*r+1)//r
                served = sum(t <= b for t in first)
                assert served <= sum(comb(k, j) for j in range(min(d, k)+1))
                counts["several rows"] += served > 1
                counts["truncated"] += d > k
    print("cross-row controls", k, r, dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    boundary()
    lists()
    incidence(6, 1)
    incidence(6, 2)
