"""Finite falsification tests for both dense statements. Python 3.10+, no dependencies."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def bits(n, mask):
    return [(mask >> a) & 1 for a in range(n)]


def score(y, x, v, A, X, P):
    # Direct square-free expansion of the price on a word.
    result = P * (sum(y) - 2 * sum(a*b for a, b in combinations(y, 2)))
    for a, row in enumerate(X):
        for j, w in enumerate(row):
            result += w * x[a]*v[j]
            for i, yi in enumerate(y):
                result -= w * yi * (v[j] if A[i][a] else x[a])
    return result


def readout():
    tests = 0
    for p, q, scale, change in [(4, 25, 2, 1), (100, 1, 2**120, 1),
                                 (8, 13, 2**80, 2**80 - 1)]:
        # All scores scaled by scale. P just exceeds the strict threshold.
        P = p*q*(scale+change)+1
        for salt in range(3):
            X = [[scale + change*(1 if (a*a + j*7 + salt) % 5 < 2 else -1)
                  for j in range(q)] for a in range(p)]
            A = [bits(p, 0), [int((a+salt) % 3 == 0) for a in range(p)], [1]*p]
            for j in range(q):
                v = [int(h != j) for h in range(q)]
                subsets = [bits(p, k) for k in range(1 << p)] if p <= 8 else (
                    A + [bits(p, 1 << k) for k in range(p)])
                for x in subsets:
                    for i, current in enumerate(A):
                        slack = P-score(bits(3, 1 << i), x, v, A, X, P)
                        expected = sum(X[a][j] for a in range(p) if x[a] and not current[a])
                        expected += sum(sum(X[a])-X[a][j] for a in range(p)
                                        if current[a] and not x[a])
                        assert slack == expected >= 0
                        if x == current:
                            assert slack == 0
                        if q == 1 and not any(x):
                            assert slack == 0
                        tests += 1
            for u in (0, 3, 5, 6, 7):
                assert score(bits(3, u), [1]*p, [1]*q, A, X, P) < P
    print(tests, "translated word readouts before adding the common deficit")


def clipping():
    # t=1, A empty, Q={0}, p=5, q=20, delta=1/2. Split a row indicator
    # into two copies, reserving one unit (in doubled prices) on each
    # declared good subset and zero elsewhere. The remainder is nonnegative.
    # The other rows can use their own indicators with zero offsets.
    p, q = 5, 20
    all_s = set(range(1 << p))
    near = {s for s in all_s if s.bit_count() <= 1}
    rest = sorted(all_s - near)
    intersection = all_s.copy()
    count = 0
    for j in range(q):
        bad = near | {rest[(2*j+h) % len(rest)] for h in range(2)}
        good = all_s - bad
        assert len(good)*4 == 3*len(all_s)
        intersection &= good
        for column in product((1, 3), repeat=p):
            for s in all_s:
                total = sum(x for a, x in enumerate(column) if s >> a & 1)
                reserved = int(s in good)
                other = total-reserved
                assert other >= 0
                clipped = max(0, reserved-1) + other
                assert (clipped == total-1) == (s in good)
                if not s:
                    assert clipped == 0       # no residual, shift is -1
                count += 1
    assert not intersection
    print(count, "clipped queries, all one-bit additions excluded, empty common good set")


def moments(words):
    """Compute the innovation and sign cross moment, using exact conditional means."""
    n = len(words)
    rows = []
    for x in words:
        innovation = []
        for i, sign in enumerate(x):
            block = [y[i] for y in words if y[:i] == x[:i]]
            innovation.append(sign-F(sum(block), len(block)))
        rows.append(innovation)
    assert all(sum(v) == 0 for v in zip(*rows))
    C = tuple(tuple(sum(a*b for a, b in zip(u, x))/n for x in zip(*words))
              for u in zip(*rows))
    for i, u in enumerate(zip(*rows)):
        for j, v in enumerate(zip(*rows)):
            assert sum(a*b for a, b in zip(u, v))/n == (C[i][i] if i == j else 0)
    assert all(sum(a*a for a in col) <= 1 for col in zip(*C))
    assert sum((v-(i == j))**2 for i, row in enumerate(C)
               for j, v in enumerate(row)) <= 2*sum(1-C[i][i] for i in range(3))
    return C


def projection():
    # Both cells can involve dependent bits or a forced bit. Complete
    # by independent free bits to dimension p=8192 with q=1, or use one
    # correlated payload column at p=4,q=25. Half-density is admissible.
    words = list(product((-1, 1), repeat=3))
    laws = [moments(s) for m in range(4, 9) for s in combinations(words, m)]
    assert len(laws) == 163
    counts = Counter(laws)
    projections = [(1, 2, -3), (2, -2, 1), (0, 0, 1)]
    tested = 0
    for C, mc in counts.items():
        gap = sum((v-(i == j))**2 for i, row in enumerate(C) for j, v in enumerate(row))
        for B, mb in counts.items():
            assert 1+sum(B[i][i] for i in range(3)) >= F(3*4, 5)
            raw = sum(a*b for u, v in zip(C, B) for a, b in zip(u, v))
            if gap <= F(4, 16):
                assert raw+1 >= 1  # four coordinates, no projection
            for h in projections:
                hh = sum(v*v for v in h)
                # Project off span(h), leaving the independent tail fixed.
                removal = sum(sum(z*a for z, a in zip(h, u))*sum(z*b for z, b in zip(h, v))
                              for u, v in zip(zip(*C), zip(*B))) / hh
                assert gap <= F(8192, 16)
                assert raw-removal+8192-3 >= F(8192, 4)
                tested += mc*mb
    print(len(laws), "sign cells,", len(counts), "distinct moments,", tested,
          "weighted projection checks")


def levels():
    # Each indicator is the first bit of a uniform subset in p=4.
    # At a sampled address it has probability 1/4. All weak orders
    # below have ties. Pick the worst threshold and order after the draw.
    t = 16
    orders = [
        lambda i, b: b,
        lambda i, b: 1-b,
        lambda i, b: (3*i+b) % 5,
        lambda i, b: 2*(i % 2)+(b ^ (i % 3 == 0)),
    ]
    candidates = set()
    for level in orders:
        for cutoff in range(6):
            masks = tuple(sum((level(i, b) >= cutoff) << i for i in range(t)) for b in (0, 1))
            candidates.add(masks)
    # Mass is measured in halves. A weight-1 address vector means all
    # sampled subset indicators are one, the least probable choice.
    histogram = Counter()
    avoid = 0
    for sample in range(1 << t):
        weight = 3**(t-sample.bit_count())
        options = [(a.bit_count()+b.bit_count(),
                    (a & ~sample).bit_count()+(b & sample).bit_count())
                   for a, b in candidates]
        best = max(options, key=lambda x: x[0]-16*x[1])
        histogram[best] += weight
        avoid += weight * max(mass for mass, hits in options if not hits)
    denom = 4**t
    assert sum(histogram.values()) == denom and (16, 0) in histogram
    # exp(mass/16 - hits) <= (16/15)^mass / 2^hits.
    upper = sum(w*F(16, 15)**m/(2**h) for (m, h), w in histogram.items())/denom
    assert upper <= 4*len(orders)
    # Stronger than 2(1+ln M), since ln 2 >= 1/2.
    assert F(avoid, 2*denom) <= 2 + len(candidates).bit_length()-1
    print(1 << t, "weighted tuples,", len(candidates), "nested candidates across",
          len(orders), "orders,", len(histogram), "extremal (mass, hits) pairs")


if __name__ == "__main__":
    readout()
    clipping()
    projection()
    levels()
