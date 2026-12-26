"""Small exact tests for the deletion bound in precision.md. Standard library."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb, fsum, log, prod


def law(s, theta):
    return [comb(s, i)*theta**i*(1-theta)**(s-i) for i in range(s+1)]


def chi_squares():
    cases = 0
    for theta in [Q(1, 100), Q(1, 3), Q(1, 2), Q(99, 100)]:
        for s in range(1, 31):
            # One deletion against the all-present reference. The other
            # direction cannot work, because the top atom disappears.
            q, p = law(s, theta), law(s-1, theta) + [Q(0)]
            assert q[-1] > 0 == p[-1]
            assert all(p[i]/q[i] == (s-i)/(s*(1-theta)) for i in range(s+1))
            assert sum((x-y)**2/y for x, y in zip(p, q)) == theta/(s*(1-theta))
            cases += 1
    print(f"Deletion likelihood ratios and chi-square identities: {cases}")


def budget():
    cases = empty = 0
    # By block symmetry, a row is determined by the numbers of marked sites
    # it contains in each block and outside. Include small B as a stress test.
    for B in range(2, 6):
        for r in range(1, 5):
            for a in combinations_with_replacement(range(B+1), r):
                for outside in range(3):
                    hits = total = weight = Q(0)
                    for h in product(range(2), repeat=r):
                        ways = prod(x if b else B-x for x, b in zip(a, h))
                        if ways == 0:
                            continue
                        R = outside+sum(a)-sum(h)
                        assert R >= 0
                        empty += int(R == 0 and any(a))
                        # Sum skips blocks containing no tested position.
                        cost = sum(Q(x, R+b) for x, b in zip(a, h) if x)
                        lost = Q(sum(h), R+1)
                        assert cost <= 1+lost
                        total += ways*cost
                        hits += ways*lost
                        weight += ways
                    assert weight == B**r
                    assert total/B == hits
                    assert hits/weight <= Q(1, B-1)
                    cases += 1
    # The same indicator in every group violates independence. All groups
    # are hit with probability 1/B, and none otherwise. Now E[D/(R+1)]=r/B.
    B, r = 3, 4
    assert Q(r, B) > Q(1, B-1)
    print(f"Rows up to permutation: {cases}, nonempty rows with zero survivors: {empty}")


def entropy(probabilities):
    return -fsum(float(p)*log(float(p)) for p in probabilities if p)


def information():
    # Two blocks of three, one deletion in each. Test each row occupancy
    # profile against the actual information, including a completely empty row.
    B = 3
    cases = 0
    for theta in [Q(1, 11), Q(1, 2), Q(10, 11)]:
        for a in product(range(B+1), repeat=2):
            for outside in range(3):
                rows = []
                for u in product(range(B), repeat=2):
                    r = outside+sum(a)-sum(v < x for v, x in zip(u, a))
                    rows.append(law(r, theta)+[Q(0)]*(2*B+outside-r))
                mix = [sum(col)/len(rows) for col in zip(*rows)]
                info = entropy(mix)-fsum(entropy(row) for row in rows)/len(rows)
                assert -1e-12 <= info <= theta/((1-theta)*(B-1))+1e-12
                cases += 1
    print(f"Information checks with floating logarithms: {cases}")


def union_distance():
    B, r = 3, 2
    words = list(product(range(B), repeat=r))
    cells = [[int(v != j) for v in word for j in range(B)] for word in words]
    masks = list(product((0, 1), repeat=B*r))
    for (u, x), (v, y) in product(zip(words, cells), repeat=2):
        dist = max(abs(sum(i*(a-b) for i, a, b in zip(mask, x, y))) for mask in masks)
        assert dist == sum(i != j for i, j in zip(u, v))
    print(f"All {len(masks)} unions on {len(words)**2} ordered pairs of deletion words")


if __name__ == "__main__":
    chi_squares()
    budget()
    information()
    union_distance()
