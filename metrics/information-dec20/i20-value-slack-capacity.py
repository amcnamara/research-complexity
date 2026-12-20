"""Finite samples, clipping under a shared branch, and two overfit controls."""
from fractions import Fraction as F
from itertools import product


def score(table, prior, masks):
    # Four input pairs, four answer pairs. The independent local records
    # within one branch need not have the same laws across branches.
    out = F(0)
    for s, t in product(range(2), repeat=2):
        out += max(sum(prior[i]*table[i//2][s]*table[i%2][t]*((masks[i] >> z) & 1)
                       for i in range(4)) for z in range(4))
    return out


def exercise():
    rows = [((F(7, 8), F(1, 8)), (F(1, 4), F(3, 4))),
            ((F(1, 2), F(1, 2)), (F(0), F(1)))]
    reference = [(F(3, 4), F(1, 4)), (F(1, 4), F(3, 4))]
    loss = [F(0), F(0)]
    clipped = []
    for a, r in zip(rows, reference):
        c = [[min(x, 2*u) for x, u in zip(line, r)] for line in a]
        clipped.append(c)
        for i in range(2):
            loss[i] += (1-sum(c[i]))/2
    count = 0
    for x, y in product(range(2), repeat=2):
        failure = sum(1-sum(c[x])*sum(c[y]) for c in clipped)/2
        assert failure <= loss[x]+loss[y]
    masks = (1, 6, 10, 8)
    prior = [F(1, 4)]*4
    base = sum(score(c, prior, masks) for c in clipped)/2
    values = []
    for sample in product(range(4), repeat=4):
        p = [F(sample.count(i), 4) for i in range(4)]
        full = sum(score(a, p, masks) for a in rows)/2
        partial = sum(score(c, p, masks) for c in clipped)/2
        assert 0 <= full-partial <= 2*max(loss)
        values.append(partial)
        count += 1
    average = sum(values)/count
    assert average > base
    print("Clipped empirical excess", average-base, "samples", count)


def overfit():
    for k in (2, 3, 4):
        n = 20*k*k
        # All k-element answer sets allow every k-sample to be covered.
        assert F(k, n) <= F(1, 40)
        # Uniform observation class and a separate, fair, hidden bit.
        # Collision union bound on the k observed class names.
        assert 1-F(k*(k-1), 2*n) > F(39, 40)
    print("Two sample overfit controls passed")


if __name__ == "__main__":
    exercise()
    overfit()
