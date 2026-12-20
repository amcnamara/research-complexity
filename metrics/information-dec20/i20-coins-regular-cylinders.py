"""Degree filtration and safety checks by finite enumeration."""
from fractions import Fraction as F
from itertools import product


def rank(rows):
    a = [list(map(F, r)) for r in rows]
    if not a:
        return 0
    i = 0
    for col in range(len(a[0])):
        j = next((j for j in range(i, len(a)) if a[j][col]), None)
        if j is None:
            continue
        a[i], a[j] = a[j], a[i]
        for l in range(i+1, len(a)):
            factor = a[l][col]/a[i][col]
            a[l] = [x-factor*y for x, y in zip(a[l], a[i])]
        i += 1
    return i


def splits():
    words = range(8)
    degrees = {}
    weights = {}
    v = F(1, 3)
    for s in range(256):
        for d in range(4):
            rows = [[int((x & m) == m) for m in words if m.bit_count() <= d]
                    for x in words if s >> x & 1]
            degrees[s, d] = rank(rows)
        weights[s] = (1-v)*sum(v**d*degrees[s, d] for d in range(3))+v**3*s.bit_count()
    assert weights[255] == (1+v)**3
    total = 0
    for query in range(1, 255):
        f = [(query >> x) & 1 for x in words]
        coefficients = [sum((-1)**(m.bit_count()-x.bit_count())*f[x]
                            for x in words if (x & m) == x) for m in words]
        k = max(m.bit_count() for m in words if coefficients[m])
        for s in range(1, 256):
            b, c = s & ~query, s & query
            for d in range(4):
                assert degrees[s, d] >= degrees[b, d]+degrees.get((c, d-k), 0)
            assert weights[s] >= weights[b]+v**k*weights[c]
            total += 1
    return total


def certificates():
    # State bits are either revealed with probability 1/3, or erased.
    # For each nonempty posterior support, the state is uniform there.
    # Output bit at site 0 must match the input. Check all rules on one query.
    total = bad = 0
    for states in range(1, 256):
        current = [x for x in range(8) if states >> x & 1]
        for site, rule in product(range(3), product(range(2), repeat=3)):
            errors = sum((rule[(x >> site) & 1] != x % 2)+2*(rule[2] != x % 2)
                         for x in current)
            if errors:
                bad += 1
                assert F(errors, 3*len(current)) >= F(1, 3*len(current))
            total += 1
    return total, bad


if __name__ == "__main__":
    print("Rank and weight tests:", splits())
    print("One-query tapes and unsafe tapes:", certificates())
