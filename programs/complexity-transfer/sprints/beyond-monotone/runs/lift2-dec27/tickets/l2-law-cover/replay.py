"""Small structural checks for law-dependent covers. Run with python3 -B."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from random import Random
from subprocess import check_output
import sys

prior = Path(__file__).resolve().parents[1] / "l2-odd-test" / "examples.py"
assert check_output(["git", "hash-object", str(prior)], cwd=prior.parent,
                    text=True).strip() == "8a61896cf2a938d09be71e8ce82c881dd274635d"
sys.path.insert(0, str(prior.parent))
from examples import add, augment, bits, par, rank, vector


def subsets(n, k):
    return (vector(c) for c in combinations(range(n), k))


def balanced():
    cases = 0
    for q in range(3, 15):
        div = list(subsets(q, q//2))
        for n in range(2, q+1):
            x = (1 << n)-1
            assert sum((a & x) in (0, x) for a in div)*2**(n-1) <= len(div)
            for i, j in combinations(range(q), 2):
                sep = [a for a in div if (a >> i ^ a >> j) & 1]
                assert sum((a & x) in (0, x) for a in sep)*2**(n-2) <= len(sep)
                cases += 1
    print("balanced placement and distinguished pair checks", cases)


def sampling():
    # Arbitrary fixed pairings. Check all words and all orientations.
    paths = matchings = 0
    for q, g in [(7, 3), (8, 2), (10, 4)]:
        n = (q+1)//2
        for x in subsets(q, (q-g)//2):
            signs = [1-2*((x >> i) & 1) for i in range(q)] + [0]*(q % 2)
            assert sum(signs) == g
            maximum_sq = 0
            for flip in range(1 << n):
                left = [signs[2*i+((flip >> i) & 1)] for i in range(n)]
                right = [signs[2*i+1-((flip >> i) & 1)] for i in range(n)]
                z = [u-v for u, v in zip(left, right)]
                maximum_sq += max(sum(z[:j])**2 for j in range(n+1))
                for j in range(n+1):
                    a = sorted(left[:j]+right[j:])
                    b = sorted(-v for v in right[:j]+left[j:])
                    assert all(p >= t for p, t in zip(a, b))
                    assert sum(a)-sum(b) == g
                    matchings += 1
                paths += 1
            # The maximal L2 estimate for twice the partial sums.
            assert maximum_sq <= 16*n*(1 << n)
    print("orientation paths, sorted comparisons", paths, matchings)


def moments():
    # Exact averages over all 2 by 4 binary matrices with k=g=1.
    totals = [0]*6
    for f, *a in product(range(4), repeat=4):
        for i in range(3):
            h, j = (i+1) % 3, (i+2) % 3
            w = int(rank([f, a[i]]) == 2)
            y = int(rank([a[h], a[j]]) == 2)
            left = [rank([a[i], a[t]]) == 2 for t in (h, j)]
            right = [rank([f, a[t]]) == 2 for t in (h, j)]
            for start, v, ok in [(0, w, left), (3, y, right)]:
                totals[start] += v
                totals[start+1] += v*ok[0]
                totals[start+2] += v*all(ok)
    density = [Q(x, 3*4**4) for x in totals]
    assert density == [Q(3, 8), Q(3, 16), Q(3, 32)]*2
    print("fixed legal index patterns, good, one move, both moves", density[:3])


def auxiliary():
    # Actual P=16, g=2. Exhaust all centers and all possible moves.
    r, k, n = 10, 8, 18
    gen = Random(290)
    cols = [gen.randrange(1 << r) for _ in range(n)]
    fixed = [1, 2]
    def good(i, designated):
        return rank(designated+[cols[j] for j in bits(i)]) == r
    w = {i for i in subsets(n, k) if good(i, fixed)}
    y = {i for i in subsets(n, r) if good(i, [])}
    moves = list(subsets(n, 2))
    sample, counts = {}, []
    for s in moves:
        edges = [u for u in w if not u & s and u | s in y]
        assert edges
        sample[s] = min(edges)
        assert len(edges) == sum(v & s == s and v ^ s in w for v in y)
        counts.append(len(edges))
    print("good centers, selectable gaps, edge range", len(w), len(y),
          len(sample), min(counts), max(counts))
    return cols, fixed, sample


def endpoints(cols, fixed, sample):
    # One fixed matrix, including augmentation, across all laws.
    c = [0b1011, 0b0110, 0b1101, 0b1100]
    t, theta = 15, 1 << 8
    pairs = []
    for i in range(4):
        u = 1 << i
        pairs += [u, u ^ (c[i] << 4)]
    for i in range(4):
        v = 16 << i
        pairs += [v, v ^ theta]
    base = (pairs + [v << 9 for v in cols] + [t ^ theta]
            + [v << 9 for v in fixed] + [t])
    assert rank(base) == 19
    aug = augment(base)
    target = len(base)-1
    f = vector(range(34, target))
    high = vector(range(2*len(base)+1, len(aug)))
    variables = vector(range(34)) | vector(range(len(base), len(aug)))
    assert variables.bit_count() == 112 and len(aug) == 116
    def dim(i):
        return rank(aug[j] for j in bits(i))
    def accept(x):
        rev = not (x & high)
        a = sum(((x >> (2*i+int(not rev))) & 1) << i for i in range(4))
        b = sum(((x >> (2*i+8+int(not rev))) & 1) << i for i in range(4))
        return par(add(c[i] for i in bits(a)) & b) == rev

    def evaluate(a, b, gap, w):
        z = par(add(c[i] for i in bits(a)) & b)
        aux = w | (gap if z else 0)
        data = a | (b << 4)
        low = vector(2*i+((data >> i) & 1) for i in range(8))
        e = high | low | (aux << 16)
        x = variables ^ e if z else e
        y = variables ^ x
        assert not (x & (gap << 16))
        assert x.bit_count() == 55 and y.bit_count() == 57
        assert dim(x | f) == 58 and dim(x | (1 << target)) == 55
        assert dim(y | f) == dim(y) == 57 and dim(y | (1 << target)) == 58
        assert accept(x) and not accept(y)

    for s, w in sample.items():
        evaluate(0, 0, s, w)
        evaluate(1, 1, s, w)
    for a, b in product(range(16), repeat=2):
        evaluate(a, b, *next(iter(sample.items())))
    print("augmented input pairs with direct exact readout", 2*len(sample)+256)


def signs():
    checked = 0
    for c in product(range(8), repeat=3):
        signs = sum((-1)**par(add(c[i] for i in bits(a)) & b)
                    for a, b in product(range(8), repeat=2))
        assert signs*(2**rank(c)) == 64
        checked += 1
    print("bilinear differences and exact correlations", checked)


if __name__ == "__main__":
    balanced()
    sampling()
    moments()
    signs()
    endpoints(*auxiliary())
