"""Small exact checks of the projected union lists and diagonal bins."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cc-marginal-exchange"))
from core import basis, dot, interpolation, pivots
from prefix import wide


def upper(positions, columns, height):
    """All endpoint settings of the generically perturbed upper facets."""
    n = len(positions)
    s = len(columns[positions[0]])
    subsets = set()
    for subset in combinations(positions, s):
        if len(basis({i: columns[i] for i in subset})) < s:
            continue
        at = interpolation(columns, subset)
        ones = set()
        for i in positions:
            if i in subset:
                continue
            y = at(columns[i])
            delta = height[i]-dot(y, [height[j] for j in subset])
            if not delta:
                terms = {j: -v for j, v in zip(subset, y) if v}
                terms[i] = F(1)
                delta = terms[min(terms)]
            if delta > 0:
                ones.add(i)
        for bits in product((0, 1), repeat=s):
            subsets.add(frozenset(ones | {j for j, b in zip(subset, bits) if b}))
    assert len(subsets) <= (2*n)**s
    return subsets


def scores(seed, negative, degenerate):
    rng = Random(seed)
    n = 10
    ids = range(n)
    # Positive pairs and positive diagonal in both signatures.
    weights = [[rng.randrange(6, 16), rng.randrange(0, 6)] for _ in ids]
    sign = -1 if negative else 1
    mat = [[u*x+sign*v*y for x, y in weights] for u, v in weights]
    cols = {i: [mat[j][i] for j in basis(dict(enumerate(mat)))] for i in ids}
    s = len(cols[0])
    assert s == 2
    height = [F(mat[0][i]) if degenerate else F(rng.randrange(-20, 550)) for i in ids]
    residual = [height[i]/2-F(mat[i][i], 4) for i in ids]
    tests = upper(ids, cols, height)

    def score(t):
        return 2*sum(residual[i] for i in t)-sum(mat[i][j] for i, j in combinations(t, 2))

    maximum = max(score(t) for t in tests)
    gap = F(s*max(mat[i][i] for i in ids), 8)
    all_scores = [score([i for i in ids if x >> i & 1]) for x in range(2**n)]
    assert max(all_scores) <= maximum+gap
    return len(tests), len(all_scores), int(max(all_scores) > maximum)


def recover(mat):
    # Reconstruct the whole nonpivot square from the observed rectangle only.
    k = len(mat)
    input_pairs = [[F(v) if i != j else F() for j, v in enumerate(row)] for i, row in enumerate(mat)]
    p, _ = pivots(input_pairs)
    a, b = p[::2], p[1::2]
    at = interpolation({i: [input_pairs[i][j] for j in b] for i in a}, a)
    keep = set(range(k))-set(p)
    assert len(a) <= 2
    for i in keep:
        coeff = at([input_pairs[i][j] for j in b])
        for j in keep:
            assert dot(coeff, [input_pairs[l][j] for l in a]) == mat[i][j]
    return len(a), len(keep)


def two_orders():
    assert wide() == (26, 325)
    n = 27
    v = [1]+[2**257+i for i in range(1, n)]
    w = list(reversed(v))
    assert all(v[i] < v[j] and w[i] > w[j] for i, j in combinations(range(n), 2))
    cases = []
    for q in [1, 2**201]:
        # Genuine by summing two relabelings of the certified example.
        m = [[v[i]*v[j]+q*w[i]*w[j] for j in range(n)] for i in range(n)]
        assert max(map(max, m)).bit_length() < 1000
        assert len(basis(dict(enumerate(m)))) == 2
        bins = {m[i][i].bit_length()-1 for i in range(n)}
        assert len(bins) <= 3
        assert len({sum(row)-row[i] for i, row in enumerate(m)}) >= n//2
        cases.append((q.bit_length()-1, len(bins), *recover(m)))
    return cases


def visits():
    # Use repeated within-block cliques of very different cardinalities.
    # The symbolic repetition counts exceed the large-step threshold.
    h = 3
    C = 8*(h+1)**2
    J = C*(2+h+4)
    K = 8*(h+1)*J**2
    counts = [(K+1)*(4*C)**p for p in range(h)]
    visits = []
    while counts:
        n = sum(counts)
        step = [q for q in counts if C*(q-1) >= n]
        assert len(step) == 1 and n > K
        assert all(C*(q-1) < n for q in counts if q not in step)
        visits.append(n)
        counts.remove(step[0])
    assert len(visits) == h
    return visits


if __name__ == "__main__":
    for negative, tied in product((False, True), repeat=2):
        cases = [scores(seed, negative, tied) for seed in range(8)]
        print("indefinite, tied", negative, tied, "listed, compared, strict misses",
              tuple(map(sum, zip(*cases))))
    print("opposite orderings: exponent, bins, pivots, nonpivots", two_orders())
    print("successive bin populations", visits())
