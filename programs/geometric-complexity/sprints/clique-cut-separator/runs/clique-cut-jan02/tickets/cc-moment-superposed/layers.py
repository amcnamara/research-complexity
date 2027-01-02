"""Rational controls for the sparse positive dependencies in layers.md."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial
from random import Random


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**i * a * determinant([row[:i]+row[i+1:] for row in rows[1:]])
               for i, a in enumerate(rows[0]) if a)


def split(pads, k):
    # Construct a witness only. The circuit supplies every bounded candidate.
    rhs = [Q(1)]*k
    diff = [[int(i in pad)-int(i in pads[0]) for i in range(k)] for pad in pads[1:]]
    while any(rhs):
        live = [i for i, v in enumerate(rhs) if v]
        for n in range(1, len(pads)+1):
            result = None
            for cols in combinations(live, n):
                for rows in combinations(diff, n-1):
                    v = [(-1)**i*determinant([[row[c] for c in cols if c != skipped]
                                               for row in rows])
                         for i, skipped in enumerate(cols)]
                    if max(v) < 0:
                        v = [-a for a in v]
                    if min(v) <= 0:
                        continue
                    if not any(sum(row[c]*a for c, a in zip(cols, v)) for row in diff):
                        result = dict(zip(cols, v))
                        break
                if result:
                    break
            if result:
                break
        assert result and max(result.values()) <= factorial(len(pads)-1)
        scale = min(rhs[i]/a for i, a in result.items())
        for i, a in result.items():
            rhs[i] -= scale*a
        levels = {sum(a for i, a in result.items() if i in pad) for pad in pads}
        assert len(levels) == 1
        yield result, levels.pop(), scale


def replay(pads, rng):
    k, r = 15, 3
    samples = []
    for j, pad in enumerate(pads):
        remaining = sorted(set(range(k))-pad)
        rng.shuffle(remaining)
        for c in range(2):
            a, b, d, e = remaining[4*c:4*c+4]
            # Two outcomes of one component, equal conditional probabilities.
            mass = 1 << (j*23+c*17)
            samples.extend([(pad | {a, b, x}, mass) for x in (d, e)])
    matrix = [[sum(w for row, w in samples if x in row and y in row)
               for y in range(k)] for x in range(k)]
    budgets = [Q(0) for _ in samples]
    amplitude, bin_count, pieces = 0, 0, 0
    for vec, offset, scale in split(pads, k):
        pieces += 1
        amplitude = max(amplitude, *vec.values())
        observable = [sum(a*matrix[v][x] for v, a in vec.items())-offset*matrix[x][x]
                      for x in range(k)]
        counts = [sum(a for i, a in vec.items() if i in row)-offset for row, _ in samples]
        assert min(counts) >= 0
        for j, f in enumerate(counts):
            budgets[j] += scale*f
        assert observable == [sum(f*w for f, (row, w) in zip(counts, samples) if x in row)
                              for x in range(k)]
        # Each label is local in at most one copy per layer.
        m = len(vec)*len(pads)
        lows = []
        for h in sorted(a for a in observable if a):
            if not lows or h > 2*m*lows[-1]:
                lows.append(h)
        assert len(lows) <= m
        bin_count = max(bin_count, len(lows))
    assert all(z == r for z in budgets) and pieces <= k
    return amplitude, bin_count, pieces


if __name__ == "__main__":
    rng = Random(197)
    fixed = [{0, 1}, {2, 3}, {2, 4}, {3, 4}]
    data = [replay(fixed, rng)]
    assert data[0][0] == 2
    for n in range(2, 7):
        for _ in range(12):
            data.append(replay([set(rng.sample(range(15), 2)) for _ in range(n)], rng))
    print("Layouts, max coefficient, bins and pieces", len(data), *(max(t) for t in zip(*data)))
