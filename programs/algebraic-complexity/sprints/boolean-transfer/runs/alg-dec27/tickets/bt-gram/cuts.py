"""Finite certificates for cuts.md. Only integer and rational arithmetic."""

from fractions import Fraction as Q
from itertools import product


def chi(x, s):
    return 1 - 2 * ((x & s).bit_count() % 2)


def masks(rows):
    out = {0}
    for r in rows:
        out |= {r ^ t for t in out}
    return out


def weights(labels):
    w = {}
    for rows in labels:
        space = masks(rows)
        for s in space:
            w[s] = w.get(s, 0) + Q(1, len(labels) * len(space))
    assert sum(w.values()) == 1
    return w


def parity_cases(labels):
    w = weights(labels)
    n = 4
    words = range(1 << n)
    for t in range(1, 1 << n):
        left = [x for x in words if chi(x, t) == 1]
        right = [y for y in words if chi(y, t) == -1]
        reps = [s for s in words if s < s ^ t]
        coeff = {s: w.get(s, 0) - w.get(s ^ t, 0) for s in reps}
        for side in (left, right):
            for a, b in product(reps, repeat=2):
                assert sum(chi(x, a) * chi(x, b) for x in side) == len(side) * (a == b)
        for x, y in product(left, right):
            val = sum(coeff[s] * chi(x, s) * chi(y, s) for s in reps)
            assert val == Q(sum(all(chi(x ^ y, r) == 1 for r in rows)
                                for rows in labels), len(labels))
        g = sum(map(abs, coeff.values()))
        assert 1 - g == 2 * sum(min(w.get(s, 0), w.get(s ^ t, 0)) for s in reps)
        assert (g < 1) == (t in {a ^ b for a in w for b in w})
        if len(labels) == 4:
            assert g == (Q(3, 4) if t.bit_count() <= 2 else 1)
    print(f"four bits, {len(labels)} labels, {len(w)} masks, 15 exact parity decompositions")


def transform(data):
    """Unnormalized character sums over the cube in the order of integer masks."""
    out = list(data)
    step = 1
    while step < len(out):
        for i in range(0, len(out), 2 * step):
            for j in range(i, i + step):
                a, b = out[j], out[j + step]
                out[j], out[j + step] = a + b, a - b
        step *= 2
    return out


def inner_product(m, labels, extra=False):
    w = weights(labels)
    support = {s ^ t for s in w for t in w}
    base = 1 << m
    assert 0 in support and (len(support) >= base) == extra
    h = [chi(x & (base - 1), x >> m) for x in range(base**2)]
    coeff = transform(h)
    assert coeff == [base * x for x in h]
    discard = transform([h[t] if t in support else 0 for t in range(base**2)])
    if extra:
        # The cardinality test is inconclusive here. Check the sharper bound.
        assert len(support) == 274 and max(map(abs, discard)) == 210 < base
    witness = [base * x - y for x, y in zip(h, discard)]
    assert all(a * b > 0 for a, b in zip(witness, h))
    pos = [max(z, 0) for z in witness]
    neg = [max(-z, 0) for z in witness]
    assert sum(pos) == sum(neg) > 0
    pp, nn = transform(pos), transform(neg)
    assert all(pp[t] == nn[t] for t in support)
    # These are every score on pairs of label values, not just bit marginals.
    for i, a in enumerate(labels):
        for b in labels[:i+1]:
            space = masks(a + b)
            assert space <= support
            for t in space:
                assert pp[t] == nn[t]
    print(f"IP on {2*m} bits, words={len(h)}, |T|={len(support)},"
          f" common mass={sum(pos)}, matched all label pairs")


def compare(n):
    weights = [a for j in range(n) for a in (2**(n-1-j), -2**(n-1-j))] + [1]
    minimum = 1 << n
    for x in product((-1, 1), repeat=2*n+1):
        score = sum(a*b for a, b in zip(weights, x))
        first = next((x[i] for i in range(0, 2*n, 2) if x[i] != x[i+1]), x[-1])
        assert score * first > 0
        minimum = min(minimum, abs(score))
    assert minimum == 1
    # Lower recurrence for unit margin, normalized to sup norm one.
    w = []
    for _ in range(n):
        w.append(2 + sum(w))
    assert 1 + sum(w) == 2**(n+1) - 1 == sum(map(abs, weights))


if __name__ == "__main__":
    parity_cases([(1,), (2,), (4,), (8,)])
    parity_cases([(1, 6), (2, 3, 1), (12,), (9, 15), (0,)])
    inner_product(8, [(1 << j,) for j in range(16)])
    inner_product(8, [(65535, 1 << j) for j in range(16)], extra=True)
    inner_product(9, [(262143, 1 << j) for j in range(18)])  # includes all-bit parity
    for n in range(1, 7):
        compare(n)
    print("Comparison signs and recurrence checked on 1 through 6 pairs.")
