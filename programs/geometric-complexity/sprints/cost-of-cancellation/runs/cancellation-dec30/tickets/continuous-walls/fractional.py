"""Fractional guards, conditional medians, and an adversarial grid partition."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log


def guards():
    # Two ordinary labels and one extra left, two ordinary and two extra right.
    left, right, x, y, z = (0, 1), (3, 4), 2, 5, 6
    edges = list(product((*left, x), (*right, y, z)))
    masks = [set(v for v, b in zip(left, bits) if b)
             for bits in product((0, 1), repeat=2)]
    count = 0
    for delta in (Q(1, 2), Q(1, 10**20)):
        offsets = {}
        for values in product((-1, 0, 1), repeat=4):
            levels = dict(zip(product(left, right), values))
            weights = {e: 1 + delta*levels.get(e, 0) for e in edges}
            for key in [None, *masks]:
                totals = [Q(0)]*7
                for a, j in edges:
                    weight = weights[a, j]
                    if key is None:
                        small = (1-delta)/200
                        pay = small if j == z else weight - small
                    else:
                        a_level = 0 if a in key else 3
                        j_level = {y: 0, 3: 1, 4: 2, z: 3}[j]
                        pay = weight/2 if a_level == j_level else weight*(a_level > j_level)
                    totals[a] += pay
                    totals[j] += weight - pay
                assert sum(totals) == sum(weights.values())
                below = {a for a in left if totals[a] < weights[a, y] +
                         sum(weights[a, j] for j in right)/2}
                assert below == (set() if key is None else key)
                threshold = sum(weights[x, j] for j in (*right, y)) + weights[x, z]/4
                assert (totals[x] < threshold) == (key is None)
                for subset in (masks if key is None else [key]):
                    for col in right:
                        shore = (subset | {y, *right}) - {col}
                        loss = sum(totals[a] for a in shore) - sum(
                            w for (a, j), w in weights.items() if a in shore and j in shore)
                        if key is None:
                            offset = loss - sum(weights[a, col] for a in subset)
                            assert offset == offsets.setdefault((tuple(sorted(subset)), col), offset)
                            assert abs(offset) <= (1-delta)/2 and 0 <= loss <= 4
                        else:
                            assert loss == 0
                        count += 1
    return count


def covariance(cell):
    """Use integer levels 0 through 3, with unit gaps before rescaling."""
    n = len(cell)
    tied = 0
    for u in range(4):
        groups = {}
        for row in cell:
            groups.setdefault(row[:u], []).append(row)
        scores = {}
        entropy = 0
        dev = Q(0)
        for rows in groups.values():
            data = sorted(row[u] for row in rows)
            m = data[len(data)//2]
            low = sum(k < m for k in data)
            high = sum(k > m for k in data)
            balance = Q(low-high, data.count(m))
            assert -1 <= balance <= 1
            tied += int(bool(balance))
            entropy += sum(log(len(data)/data.count(k)) for k in data)/n
            for row in rows:
                k = row[u]
                dev += Q(abs(k-m), n)
                scores[row] = balance if k == m else int(k > m) - int(k < m)
        assert sum(scores.values()) == 0
        correlations = [sum(scores[row]*row[j] for row in cell)/n for j in range(u+1)]
        assert all(x == 0 for x in correlations[:-1]) and correlations[-1] == dev
        assert float(dev)+0.25+1e-12 >= exp(entropy-1)/2
    return tied


if __name__ == "__main__":
    print("guarded losses", guards())
    count = total = 0
    for key in (lambda x: 0, lambda x: sum(x) % 4, lambda x: tuple(sorted(x)),
                lambda x: sum(i*v for i, v in enumerate(x))//2, lambda x: x):
        cells = {}
        for row in product(range(4), repeat=4):
            cells.setdefault(key(row), []).append(row)
        for cell in cells.values():
            total += covariance(cell)
            count += 1
    assert total > 0
    print("cells", count, "nonzero median corrections", total)
