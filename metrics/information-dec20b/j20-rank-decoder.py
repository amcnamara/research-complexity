"""Small exact decoder tests. Population rows stand in for estimated columns.
This does not run the large sample or net budgets from the proof.
"""
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(20261220)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def inf(x):
    return max(map(abs, x))


def one(x):
    return sum(map(abs, x))


def combine(w, rows):
    return tuple(dot(w, c) for c in zip(*rows, strict=True))


def right(x):
    # Raw one-parameter array z*(3,2,1)/6. Three attainable signed probes
    # +++, ++-, +-+ give rows 1,2/3,1/3. Floor |z|/32.
    # For a given cost t feasible z lies in the intersection of intervals
    # centered at c_i of radius s_i*t. Pairwise compatibility is sufficient.
    c = (x[0], 3*x[1]/2, 3*x[2], F(0))
    s = (F(1), F(3, 2), F(3), F(32))
    d = max(abs(c[i]-c[j])/(s[i]+s[j]) for i, j in product(range(4), repeat=2))
    z = max(u-v*d for u, v in zip(c, s))
    assert d == max(abs(z-u)/v for u, v in zip(c, s))
    assert d <= inf(x) <= abs(z)+6*d and abs(z) <= 64*inf(x)
    return z, d


def probe(x):
    a, b, c = x
    return a+b+c, a+b-c, a-b+c


def costs():
    grid = [tuple(map(F, v)) for v in product(range(-2, 3), repeat=3)]
    nonadditive = 0
    for _ in range(2000):
        X = rng.choices(grid, k=7)
        coeff = [F(rng.randint(-5, 5), rng.randint(1, 11)) for _ in X]
        Z, D = zip(*(right(x) for x in X))
        y = combine(coeff, X)
        assert abs(dot(coeff, Z)) <= 34*(inf(y)+dot(list(map(abs, coeff)), D))
        nonadditive += dot(coeff, Z) != right(y)[0]
    assert nonadditive > 500
    print("seven inputs: 2000 relations,", nonadditive, "nonlinear")


def merge():
    count = 0
    for bits in (2, 48, 1200, 4096):
        tiny = F(1, 2**bits)
        # Three consecutive variables: hidden prefix, left outcome, right.
        # Left and right may have tiny likelihood ratios at designated cells.
        base = (F(1, 2), F(1, 3), F(1, 6))
        perturbed = (tiny, 1-tiny, F(0))
        spare = (F(1), F(0), F(0))
        laws = ((base, perturbed, spare), (perturbed, base, spare))
        probs = ((1-tiny, tiny, F(0)), (tiny, F(0), 1-tiny))
        prior = (1-tiny, tiny)
        # Exact joint probe masses at the left leaf
        columns = [tuple(tuple(p*x for x in probe(l)) for p, l in zip(ps, ls))
                   for ps, ls in zip(probs, laws)]
        # Check population paired Gram on all nine columns with a common
        # earlier prefix. Compare explicit sums over original and sibling.
        for i, j, k, l in product(range(3), repeat=4):
            predicted = sum(w*cols[i][j]*cols[k][l] for w, cols in zip(prior, columns))
            paired = sum(prior[h]*probs[h][i]*probs[h][k] *
                         laws[h][i][u]*laws[h][k][v] *
                         probe(tuple(int(t == u) for t in range(3)))[j] *
                         probe(tuple(int(t == v) for t in range(3)))[l]
                         for h, u, v in product(range(2), range(3), range(3)))
            assert paired == predicted
        # One raw evaluation for an actual prefix, with displacement.
        for h in range(2):
            actual = columns[h]
            changed = list(actual)
            changed[2] = (tiny, -tiny, tiny)
            left = sum(inf(combine((1, -1), (x, y))) for x, y in zip(actual, changed))
            q = error = budget = e2 = F(0)
            mass = sum(map(inf, changed))
            total = F(0)
            for x, p, law in zip(changed, probs[h], laws[h]):
                z, d = right(x)
                g, t = right(probe(law))
                budget += p*(one(combine((g, -1), (base, law)))+t)
                error += one(combine((z, -p), (base, law)))
                q += d
                total += abs(z)
                if inf(x):
                    # Proposal probabilities for left letter and right word
                    # multiply. The weights (before resampling) recover
                    # every target array entry in absolute value.
                    w = mass*abs(z)/inf(x)
                    e2 += inf(x)*w*w/mass
                    for b in base:
                        assert inf(x)/mass*b*w == abs(z)*b
            assert q <= left+budget
            assert error <= 64*(left+q)+65*budget
            assert mass <= total+6*q
            k = 2**15
            assert (e2+(k-1)*total**2)/k <= 2*(total+6*q)**2
            count += 1
        # Check conditional selection on a small pair, including ties/zeros.
        for w1, w2 in product((F(0), tiny, F(5)), repeat=2):
            if w1+w2:
                assert w1/(w1+w2)*((w1+w2)/2) == w1/2
    print(4*81, "paired Gram entries,", count, "merges through 2^-4096")


def signs():
    # Verify (2) under a nonlinear decoder applied to a true linear left row.
    m = [[tuple(F(rng.randint(-6, 6), 7) for _ in range(3)) for _ in range(2)]
         for _ in range(3)]
    sharp = 0
    for _ in range(300):
        p = [tuple(F(rng.randint(-12, 12)) for _ in range(2)) for _ in range(5)]
        a = [F(rng.randint(-10, 10), 7) for _ in range(5)]
        p.append(combine(a, p))
        a.append(-1)
        # Scalar outputs below multiply the same nonnegative unit row.
        sums = defect = F(0)
        for block in m:
            vals, penalties = zip(*(right(combine(y, block)) for y in p))
            sums += abs(dot(a, vals))
            defect += dot(list(map(abs, a)), penalties)
        assert sums <= 64*defect
        sharp += sums > 0
    print(sharp, "nonzero defects among 300 exact zero sums")
    assert sharp > 200


def amplification():
    # Absolute signed error from the projection counterexample on all
    # mixed digit strings, using the binomial count of adjacent equalities.
    from math import comb
    for n in (96, 384, 768, 3072):
        p = F(1, 64)
        bias = F(1, 2**(n//6))
        full = (1-p)**n
        lower_mass = 1-sum(comb(n-1, k)*2**(n-1-k)
                           for k in range(n//4))/F(3**(n-1))-F(1, 3**(n-1))
        ratio = 2*bias*full*2**(n//4)
        assert lower_mass*ratio/(4*(1+ratio)) > F(239, 1000)
        # A right row for a sign, probed by its sum and signed difference.
        # If represented by the fair row, the omitted second response
        # incurs cost exactly bias for a parameter floor below bias.
        for k in (0, 1, n//2, n):
            active = (1-p)**k
            stopped = 1-active
            assert sum(F(1, 4)*mass*bias for _ in range(3)
                       for mass in (active, stopped)) == 3*bias/4
    print("rank-nine control: four amplification lengths, 16 mass budgets")


if __name__ == "__main__":
    costs()
    merge()
    signs()
    amplification()
