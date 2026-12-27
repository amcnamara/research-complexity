"""Exact finite tests for the four-label reduction and report comparison."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter

L = range(4)
T = range(1, 8)
FIRST, SECOND = 5, 6


def test(t, label):
    return (t << 1 >> label) & 1


def bit(column, label):
    return (column >> label) & 1


def normalized(column):
    return (column ^ (15 if column & 1 else 0)) >> 1


def pick(column):
    return normalized(column) or 1


def post(column, answer):
    return (column & 1) ^ (answer if normalized(column) else 0)


def crossing():
    targets = [(test(FIRST, x), test(SECOND, x)) for x in L]
    assert len(set(targets)) == 4
    count = 0
    for sender, g, h in product(range(16), L, L):
        proposal = [(bit(g, bit(sender, x)), bit(h, bit(sender, x))) for x in L]
        assert targets != proposal
        count += 1
    print("incompatible one-bit descriptions", count)


def lifts():
    # All truth columns and every pattern of possibly correlated mistakes
    # across seven one-bit auxiliary reports on a fixed tape.
    cases = 0
    for column, label in product(range(16), L):
        j = pick(column)
        answer = bit(column, label)
        assert post(column, test(j, label)) == answer
        for noise in range(128):
            packed = sum((test(t, label) ^ bit(noise, t - 1)) << (t - 1) for t in T)
            read = post(column, bit(packed, j - 1))
            auxiliary = post(column, test(j, label) ^ bit(noise, j - 1))
            assert (read != answer) == (auxiliary != answer)
            cases += 1
    assert {normalized(c) for c in range(16)} == set(range(8))
    for c in range(4):  # one-bit, one nontrivial split
        for label in range(2):
            assert bit(c, label) == (bit(c, 0) ^ ((bit(c, 0) ^ bit(c, 1)) & label))
    print("full tape tests", cases)


def thin():
    trials = Counter()
    correct = Counter()
    for start, bad, fallback in product(range(64), range(16), range(2)):
        triple = tuple(1 + (start + j) % 7 for j in range(3))
        assert len(set(triple)) == 3
        for t in T:
            trials[t] += 1
            # One bad tape out of sixteen, one good guess out of two.
            correct[t] += (bad != 0) if t in triple else fallback
    rates = [F(correct[t], trials[t]) for t in T]
    assert min(rates) == F(701, 1024) > F(2, 3)
    print("sampled success by type", [str(x) for x in rates])


def one_bit_blocks():
    # One row suffices to exercise every local question. At p=0 any
    # one-bit report gives two possible seven-bit response vectors at a=1.
    # For each pair, translation reduces the first vector to all zeros.
    words = range(128)
    best = F(0)
    for diff in words:
        hits = sum(7 - min(w.bit_count(), (w ^ diff).bit_count()) for w in words)
        best = max(best, F(hits, 128*7))
    assert best == F(21, 32) < F(2, 3)
    # Public masks make every fixed input uniform. Unmask the majority
    # prediction in each of two groups, with fair tie breaking.
    rates = []
    for size in (3, 4):
        for position in range(size):
            wins = 0
            for w, coin in product(range(1 << size), range(2)):
                twice = 2*w.bit_count()
                prediction = coin if twice == size else int(twice > size)
                wins += prediction == bit(w, position)
            rates.append(F(wins, 2 << size))
    assert min(rates) == F(11, 16) > F(2, 3)
    legal = 0
    for w in words:
        for t, a in product(T, range(2)):
            out = a & bit(w, t-1)
            enc = next(l for l in L if test(t, l) == out)
            assert test(t, enc) == out
            assert out == a * bit(w, t-1)
            legal += 1
        star = bit(w, FIRST-1) + 2*bit(w, SECOND-1)
        for t in (FIRST, SECOND):
            assert test(t, star) == bit(w, t-1)
            legal += 1
    print("one-row legal cases, one-bit optimum, achieved two-bit success",
          legal, best, min(rates))


def products():
    vectors = []
    for d in range(16):
        v = [sum((-1)**(bit(d, a) + (a & w).bit_count()) for a in L) for w in L]
        assert sum(z*z for z in v) == 16
        vectors.append(v)
    # The tables are four times the true correlations.
    cases = 0
    for x, y, z in product(vectors, repeat=3):
        assert sum((a*b*c)**2 for a, b, c in product(x, y, z)) == 4**6
        cases += 1
    # All bias magnitudes on this alphabet belong to {0,1/2,1}.
    checks = 0
    for row in product(range(3), repeat=7):
        rhs = 16 + sum(a*b*c for a, b, c in combinations(row, 3))
        assert 4*sum(row) <= rhs
        checks += 1
    assert 7*(F(1, 3)-F(1, 32)) > F(21, 10)
    assert 350**2 < 2**17
    print("three-table squares, scalar checks", cases, checks)


if __name__ == "__main__":
    crossing()
    lifts()
    thin()
    one_bit_blocks()
    products()
