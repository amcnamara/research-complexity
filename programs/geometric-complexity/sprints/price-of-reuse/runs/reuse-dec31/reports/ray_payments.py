"""Exact controls for the hour-one ray argument. No lift existence is inferred."""
from fractions import Fraction as Q
from itertools import product


def paired():
    # Six component labels (data empty or singleton, payload zero or one).
    # The two matrices read below are g by i. Each g has two physical copies.
    labels = list(product(range(3), range(2)))
    count = 0
    for power, scale in product(range(14), (1, 2, 17, 100, 10**6)):
        delta = Q(1, 2**power)
        u = 1 - delta
        ray = ((1, u), (u, 1))
        target = ((1, 0), (0, 1))
        z = [[Q(v) / (1-u*u) for v in row] for row in ((1, -u), (-u, 1))]
        mean = 16 * (scale + 1) / delta

        def center(values):
            avg = sum(values) / len(values)
            return [x - avg for x in values]

        def mixed(s):
            return [s[2*i+1] - s[2*i] - s[1] + s[0] for i in (1, 2)]

        noisy, quiet = [], []
        for g in (0, 1):
            signal = center([z[g][i-1] if i and j else Q(0) for i, j in labels])
            tilt = center([Q(scale * i * j) for i, j in labels])
            even = [(mean + x)/2 for x in signal]
            pair = [[v + sign*t for v, t in zip(even, tilt)] for sign in (-1, 1)]
            for s in pair:
                assert min(s) > 0 and sum(s) == 3*mean
                assert mixed(s) != mixed(even)
            quiet.append([2*x for x in mixed(even)])
            noisy.append(mixed([a+b for a, b in zip(*pair)]))
            assert noisy[g] == quiet[g] == z[g]
            assert max(map(abs, z[g])) <= len(labels)*mean
        for w, i in product(range(2), repeat=2):
            # A nonsingular left list makes the feasible grouped reading unique.
            assert sum(ray[w][g] * noisy[g][i] for g in range(2)) == target[w][i]
            count += 1
        # Sum-coordinate certificate against every 1/4-approximate reconstruction.
        for g in range(2):
            assert sum(z[g]) == 1/(2-delta)
            assert max(map(abs, z[g])) >= 1/(delta*(2-delta))
    return count


def assigned():
    # Three disjoint intervals, one grouped recipient with two actual members.
    count = 0
    for grid in product((0, 1, 2, 3), repeat=6):
        clipped = 0
        paid = [0, 0]
        for left, right in zip(grid[::2], grid[1::2]):
            q = min(2, left + right)
            x = min(left, q)
            y = q - x
            assert 0 <= x <= left and 0 <= y <= right
            clipped += q
            paid[0] += x
            paid[1] += y
        assert sum(paid) == clipped and 2*max(paid) >= clipped
        count += 1
    return count


def cut():
    # All load patterns on three sources and three groups, including zeros.
    count = 0
    for grid in product((0, 1, 2), repeat=9):
        rows = [sum(grid[3*i:3*i+3]) for i in range(3)]
        cols = [sum(grid[g::3]) for g in range(3)]
        slots = sum(x > 0 for x in cols)
        assert (3*min(rows))**2 <= slots*sum(x*x for x in cols)
        count += 1
    return count


if __name__ == "__main__":
    print("ray identities", paired(), "allocation tests", assigned(), "cut tests", cut())
