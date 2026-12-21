"""Exact pilot replacement and first-exit checks, without continuous optimization."""

from fractions import Fraction as F
from itertools import product
from statistics import mean

D = 4
W = 2
WORDS = list(product(range(4), repeat=D))


def channel(j):
    # Ratio at most 3/2 on each answer, hence privacy below 1/2.
    table = {x: F(2 + (x[j] < 2), 5) for x in WORDS}
    for k in reversed(range(D)):
        for x in product(range(4), repeat=k):
            table[x] = mean(table[x + (z,)] for z in range(4))
    return table


def test(x, a, s, f):
    real, baseline, pilot, contrast = [], [], [], []
    for t in range(1, W + 1):
        j = a + t - 1
        base = f[x[:j]]
        delta = f[x[:j+1]] - base
        c = f[x[:j] + ((x[j] - 1) % 4,)] - f[x[:j] + ((x[j] + 1) % 4,)]
        real.append(base + s * c / 5)
        baseline.append(base)
        pilot.append((W - t) * delta + s * c / 5)
        contrast.append(c)
    p = mean(real)
    assert p - f[x[:a]] == mean(pilot)
    assert p - mean(baseline) == s * mean(contrast) / 5
    return p, mean(baseline)


def rare_pilot():
    f = [channel(j) for j in range(D)]
    # Trigger the long second batch only on 16 consecutive pilot ones.
    # Terminal law targets the first or third digit according to this branch.
    for s in (-1, 1):
        costs, counts, initial = [], [], []
        for a in (0, 2):
            trigger_ref, trigger_real = [], []
            for x in WORDS:
                pilot_p, _ = test(x, a, s, f[0])
                ref = f[0][x[:a]]
                trigger_ref.append(ref ** 16)
                trigger_real.append(pilot_p ** 16)
                initial.append((pilot_p - ref) ** 2)
                for prob, count, j in ((ref ** 16, 8, 0),
                                       (1 - ref ** 16, 1, 2)):
                    real, base = test(x, a, s, f[j])
                    costs.append(prob * count * (real - base) ** 2)
                    counts.append(prob * count)
            if a == 0:
                assert len(set(trigger_ref)) == 1
                assert max(trigger_real) > 10 * min(trigger_real)
                print("pilot tilt ratio", s, float(max(trigger_real) / min(trigger_real)))
        # The centered scalar reply probability has variance at most 1/100.
        assert mean(initial) <= F(1, 200)
        assert sum(costs) <= sum(counts) * F(4, 25 * W**2 * 100)
        print("terminal squared difference per user", sum(costs) / sum(counts))


def exit_test():
    # Mass in units of 1/200. A large isolated atom, ties and trailing padding.
    masses = [3, 1, 0, 2, 4, 0, 2, 3, 1, 3, 0, 1, 180]
    tested = 0
    for noise in product([-1, 0, 1], repeat=4):
        def partition(start, size, depth):
            if start >= len(masses):
                return []
            total = sum(masses[start:start+size])
            if depth and (size == 1 or total + noise[depth-1] <= 2):
                return [(start, total)]
            return (partition(start, size // 2, depth + 1) +
                    partition(start + size // 2, size // 2, depth + 1))

        cells = partition(0, 16, 0)
        h = (len(cells)-1).bit_length()
        for cut in range(1, len(masses) + 1):
            k = sum(i < cut for i, _ in cells)
            moved = sum(v for i, v in cells if i < cut)
            assert 0 <= moved - sum(masses[:cut]) <= 3
            pieces = [(k ^ (k & (2*b-1)), b) for b in (1 << j for j in range(h))
                      if k & b]
            calc = 200 if k == 2**h else sum(
                v for i, b in pieces for _, v in cells[i:i+b])
            assert calc == moved
            tested += 1
    print("ordered cuts", tested)


if __name__ == "__main__":
    rare_pilot()
    exit_test()
