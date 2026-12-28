"""Exact finite controls for profile_threshold.md. Run with Python 3."""
from fractions import Fraction as F
from itertools import product
from math import comb


def nonpositive(a, b, m):
    """Decide a + b sqrt(m) <= 0, with integral coefficients."""
    if b == 0:
        return a <= 0
    if b > 0:
        return a <= 0 and a*a >= b*b*m
    return a <= 0 or a*a <= b*b*m


def compositions(n, parts):
    if parts == 1:
        yield (n,)
        return
    for j in range(n+1):
        for rest in compositions(n-j, parts-1):
            yield (j, *rest)


def supporting_line(m, n):
    # Lambda = 2(m-sqrt(m))/(m(m-1)). Counts can include empty labels.
    total = 0
    for sizes in compositions(n, m):
        active = [j for j in sizes if nonpositive(
            j*m*(m-1) - 2*m*n, 2*n, m)]
        missing = n - sum(active)
        # Multiply objective minus bound by n^2 m (m-1).
        a = (n*n - m*sum(j*j for j in active))*(m-1) - 2*m*n*missing
        assert nonpositive(a, 2*n*missing, m)
        total += 1
    assert total == comb(n+m-1, m-1)
    return total


def mixtures(r, h):
    # Square alphabets give rational expressions throughout.
    m = r*r
    u = F(1, m+r)
    e = F(1, m) / (1+2*u)
    tau = r*e
    assert 0 < tau < 1
    assert (m-1)*u*u == 2*u-F(1, m)
    assert 1-(m-1)*u == F(1, r)
    assert (1-tau)/m + tau*(m-1)*u*u == e
    length = (h//m+1)*m
    collision = F(length//m-1, length-1)
    shift = (1-tau)*(1-F(1, m))/(2*(length-1))
    assert 0 < shift < tau
    diag = (tau-shift)/r
    off = (1-tau+shift)*collision + (tau-shift)*(m-1)*u*u
    assert diag == e-shift/r and off <= e-shift
    assert shift/(2*r) >= (1-tau)*(1-F(1, m))/(8*r*h)


def overlaps():
    # Two shared questions and one private question per tile.
    # The last supplier is on both tiles. All 10 legal cells vary.
    tiles = [((0, 2), (0, 1, 2)), ((1, 2), (0, 1, 3))]
    domain = [sorted({z for xs, zs in tiles if x in xs for z in zs})
              for x in range(3)]
    cells = [(x, z) for x in range(3) for z in domain[x]]
    assert len(cells) == 10
    cases = wrong_first = 0
    for bits in product((0, 1), repeat=len(cells)):
        table = dict(zip(cells, bits))
        profiles = []
        for t, (xs, zs) in enumerate(tiles):
            # One representative per distinct local profile.
            rows = {tuple(table[x, z] for z in zs): x for x in xs}
            profiles.extend((t, x, dict(zip(zs, row))) for row, x in rows.items())
        tests = [set() for _ in profiles]
        for i, (_, _, left) in enumerate(profiles):
            for j, (_, _, right) in enumerate(profiles[:i]):
                diff = [z for z in left.keys() & right.keys() if left[z] != right[z]]
                if diff:
                    tests[i].add(min(diff))
                    tests[j].add(min(diff))
        for x, legal in enumerate(domain):
            for vote in product((0, 1), repeat=4):
                if any(vote[z] != table[x, z] for z in legal):
                    continue
                cases += 1
                kept = {}
                for (tile, rep, row), questions in zip(profiles, tests):
                    if all(row[z] == vote[z] for z in questions):
                        kept.setdefault(tile, rep)
                for z in legal:
                    answers = [table[rep, z] for t, rep in kept.items()
                               if z in tiles[t][1]]
                    assert answers and all(v == table[x, z] for v in answers)
                    # A reader taking the first available raw representative.
                    t, rep, _row = next(p for p in profiles if z in p[2])
                    wrong_first += table[rep, z] != table[x, z]
    assert cases == 5*2**10 and wrong_first > 0
    return cases, wrong_first


if __name__ == "__main__":
    print("ordered partitions", sum(supporting_line(m, n)
          for m in range(2, 6) for n in range(1, 21)))
    for r in range(2, 11):
        for h in range(r*r, 4*r*r+1):
            mixtures(r, h)
    print("mixtures", sum(3*r*r+1 for r in range(2, 11)))
    print("overlap cases and raw first-choice errors", *overlaps())
