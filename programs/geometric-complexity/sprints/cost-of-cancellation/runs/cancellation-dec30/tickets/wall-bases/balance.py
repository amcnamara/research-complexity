"""Exact finite checks of (1) and (6). Run with Python 3, standard library only."""
from itertools import combinations, permutations, product
from math import comb, prod


def subsets(seq):
    for k in range(len(seq) + 1):
        yield from combinations(seq, k)


def independent(columns):
    n = len(columns)
    if n > 4:
        return False
    for rows in combinations(range(4), n):
        determinant = 0
        for order in permutations(rows):
            inversions = sum(i > j for k, i in enumerate(order) for j in order[k + 1:])
            determinant += (-1) ** inversions * prod(col[j] for col, j in zip(columns, order))
        if determinant:
            return True
    return False


def sign(v):
    return (v > 0) - (v < 0)


def blocks():
    # One common coordinate. Three pairs over three independent lines.
    # Column 6 is exceptional. The last cost is 5/2. Dual values and
    # costs are doubled. The other costs are 1, 2 and 3 on the pairs.
    cols = [(1,) + tuple(s * int(j == i) for j in range(3))
            for i in range(3) for s in (1, -1)] + [(2, 1, 1, 1)]
    costs = (2, 2, 4, 4, 6, 6, 5)
    records = {}
    pairs = 0
    for h in range(-2, 3):
        widths = [2 * i - h for i in range(1, 4)]
        for p in product(*(range(-w, w + 1) for w in widths)):
            dual = (h,) + p
            slack = [c - sum(u * v for u, v in zip(dual, col)) for c, col in zip(costs, cols)]
            if min(slack) < 0:
                continue
            tight = tuple(i for i, g in enumerate(slack) if g == 0)
            assert independent([cols[i] for i in tight])
            for support in subsets(tight):
                y = tuple(sum(cols[i][j] for i in support) for j in range(4))
                assert sum(a*b for a, b in zip(y, dual)) == sum(costs[i] for i in support)
                z = int(6 in support)
                local = tuple(sign(a - z) for a in y[1:])
                record = (z, local, tuple(map(sign, widths)))
                records.setdefault(record, set()).add(support)
                pairs += 1
    varying = 0
    for supports in records.values():
        union = set().union(*supports)
        assert independent([cols[i] for i in union])
        assert len(supports) <= 2  # at most one opposite pair can vary
        varying += len(supports) > 1
    assert varying and any(6 in k for ss in records.values() for k in ss)
    print("coefficient certificates", pairs, "records", len(records), "varying supports", varying)


def cube():
    checked = 0
    for u in range(2, 11):
        for r in range(2, u + 1):
            patterns = set()
            for bits in product((-1, 1), repeat=u):
                changes = [i for i in range(1, u) if bits[i-1] != bits[i]]
                if len(changes) >= r:
                    continue
                # Twice each linear root factor, roots at i+1/2.
                values = [bits[0] * prod(2*i + 1 - 2*x for i in changes)
                          for x in range(1, u + 1)]
                assert tuple(map(sign, values)) == bits
                patterns.add(bits)
                for extra in (0, 2, 10):
                    # Check the doubled basis position realizes the price.
                    v = values[-1]
                    pos = max(0, v) + extra // 2
                    neg = max(0, -v) + extra // 2
                    assert pos - neg == v
                    assert sum(abs(a) for a in values[:-1]) + pos + neg == sum(map(abs, values)) + extra
                    checked += 1
            projected = {p[:-1] for p in patterns}
            assert len(patterns) == 2 * sum(comb(u - 1, j) for j in range(r))
            assert len(projected) == 2 * sum(comb(u - 2, j) for j in range(r))
            assert len(projected) <= len(patterns) <= 2 * len(projected)
    print("signed polynomial representations", checked)


if __name__ == "__main__":
    blocks()
    cube()
