"""Small exact checks of the construction and the probabilistic identities."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def subsets(cells):
    for j in range(len(cells) + 1):
        yield from combinations(cells, j)


def multiply(seq):
    value = F(1)
    for x in seq:
        value *= x
    return value


def check_clusters():
    # Pairwise uniform parity labels. The last symbol is a singleton leftover.
    m, a, h = 5, 2, 3
    b, r = divmod(m, a)
    labels = [(i, j, (i + j) % a) for i in range(a) for j in range(a)]
    rows = []
    seen = set()
    for c in labels:
        alphabets = [set() for _ in c]
        for u in product(range(m), repeat=h):
            prefix = tuple(x if x >= a * b else j * b + x % b for j, x in zip(c, u))
            for support, letter in zip(alphabets, prefix):
                support.add(letter)
            # A separate strength-two suffix array for every label.
            # The eight linear forms in the three seed digits are pairwise
            # independent. The shifts distinguish the prefix labels.
            key = c[:2] + u
            for seed in product(range(m), repeat=3):
                x, y, z = seed
                suffix = (
                    x, y, z, (x + y + key[0]) % m, (x + z + key[1]) % m,
                    (y + z + key[2]) % m, (x + y + z + key[3]) % m,
                    (x + 2 * y + z + key[4]) % m,
                )
                assert suffix not in seen
                seen.add(suffix)
                rows.append(prefix + suffix)
        assert all(len(t) == b + r for t in alphabets)
    for i, j in combinations(range(len(rows[0])), 2):
        counts = Counter((row[i], row[j]) for row in rows)
        assert len(counts) == m * m and set(counts.values()) == {len(rows) // (m * m)}
    print("cluster rows, distinct suffixes, pair tests", len(rows), len(seen),
          comb(len(rows[0]), 2))


def check_blocks():
    # Two groups of three positions. There are two accessible cells per table.
    g, groups = 3, 2
    positions = range(g * groups)
    blocks = [tuple(range(g * j, g * (j + 1))) for j in range(groups)]
    target = {z for z in product((0, 1), repeat=len(positions))
              if all(any(z[i] == 0 for i in block) for block in blocks)}
    tables = [v for v in product(range(4), repeat=len(positions))
              if all(any(v[i] == 0 for i in block) for block in blocks)]
    for x in product((0, 1), repeat=len(positions)):
        assert {tuple((v[i] >> x[i]) & 1 for i in positions) for v in tables} == target
    # Enumerate every partial transcript and the possible unique zero placements.
    checked = 0
    one_per_group = list(product(*blocks))
    for choices in product(*[list(subsets(block)) for block in blocks]):
        if any(len(t) == g for t in choices):
            continue
        probed = set().union(*choices)
        if len(probed) >= groups * (g - 1):
            continue
        possible = [v for v in one_per_group if probed.isdisjoint(v)]
        assert len(possible) >= 2
        assert any(len({v[i] for v in possible}) > 1 for i in range(groups))
        checked += 1
    print("column tables, projected words, ambiguous transcripts", len(tables),
          len(target), checked)


def check_channel():
    # Arbitrary biased and correlated priors on two signs, including degeneracy.
    outcomes = tuple(product((-1, 1), repeat=2))
    tests = 0
    for counts in product(range(4), repeat=4):
        if not sum(counts):
            continue
        prior = [F(x, sum(counts)) for x in counts]

        def moments(law):
            a, b, mixed = [sum(p * f(x, y) for p, (x, y) in zip(law, outcomes))
                           for f in (lambda x, y: x, lambda x, y: y, lambda x, y: x*y)]
            return a, b, mixed - a*b

        a, b, c = moments(prior)
        for rho in (F(0), F(1, 9), F(1, 2)):
            s = rho**2
            self_error = cross = F(0)
            for w in (-1, 1):
                weight = [p * (1 + w*rho*x) / 2 for p, (x, _) in zip(prior, outcomes)]
                prob = sum(weight)
                aa, bb, cc = moments([p / prob for p in weight])
                assert cc == c * (1 - s) / (1 + w*rho*a)**2
                cross += prob * (bb - b)**2
                self_error += prob * (aa - w*rho)**2
            assert cross == s*c*c / (1 - s*a*a)
            assert self_error == a*a * (1 - s)**2 / (1 - s*a*a)
            tests += 1
    print("posterior covariance and variance tests", tests)


def check_reports():
    # A nonsymmetric set of tables and a nonconstant product reference.
    prior = [(0, 0, 1), (0, 1, 0), (1, 1, 0), (1, 1, 1)]
    p, zeta = F(1, 4), F(1, 7)
    base = (F(1, 3), F(1, 2), F(2, 3))
    cells = range(3)

    def channel(y, i, v):
        return (1 - zeta) * (y[i] == v) + zeta * (base[i] if v else 1 - base[i])

    def weights(w):
        return [multiply(1-p if v is None else p*channel(y, i, v)
                         for i, v in enumerate(w)) / len(prior) for y in prior]

    count = 0
    total = F(0)
    for w in product((None, 0, 1), repeat=3):
        mass = weights(w)
        total += sum(mass)
        for indices in subsets([i for i in cells if w[i] is None]):
            for labels in product((0, 1), repeat=len(indices)):
                q = list(w)
                for i, v in zip(indices, labels):
                    q[i] = v
                planted = sum(weight * multiply(channel(y, i, q[i]) for i in indices)
                              for weight, y in zip(mass, prior))
                assert sum(weights(q)) == planted * (p / (1-p))**len(indices)
                count += 1
    assert total == 1
    print("enlarged signed reports", count)


def check_survival():
    # Uniform transversal of three blocks of two cells.
    demands = [set(x) for x in product((0, 1), (2, 3), (4, 5))]
    q = F(1, 5)
    cells = range(6)
    tests = 0
    for fixed in subsets(cells):
        family = [s for s in demands if s.issuperset(fixed)]
        if not family:
            continue
        for b in (1, 2, 3):
            value = F(0)
            for selected in subsets(cells):
                weight = q**len(selected) * (1-q)**(len(cells) - len(selected))
                z = sum((1-q)**(-len(s)) for s in family if s.isdisjoint(selected))
                value += weight * F(z, len(demands))**b
            by_union = sum((1-q)**(len(set().union(*seq)) - 3*b)
                           for seq in product(family, repeat=b)) / len(demands)**b
            assert value == by_union
            a = F(len(family), len(demands))
            assert value <= a * (F(1, 2)/(1-q))**(len(fixed)*(b-1)) * (
                1 + q/(2*(1-q)))**(3*b*b)
            tests += 1
    print("restriction moment identities", tests)


if __name__ == "__main__":
    check_clusters()
    check_blocks()
    check_channel()
    check_reports()
    check_survival()
