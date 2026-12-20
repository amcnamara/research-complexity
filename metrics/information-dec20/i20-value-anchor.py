"""Exact weighted restrictions on singular target rows."""
from fractions import Fraction as F
from itertools import product
from math import prod

N = 3
words = list(product((0, 1), repeat=N))
base = ((1, 0), (F(1, 3), F(2, 3)))
extra = ((F(2, 3), F(1, 3)), (0, 1))


def target(x, z, path=None):
    return prod((extra if i == path else base)[u][v]
                for i, (u, v) in enumerate(zip(x, z)))


def experiment(x, shifts):
    flags = [[0, 0] for _ in range(N)]
    actual = [[0, 0] for _ in range(N)]
    first = [[0, 0] for _ in range(N)]
    completed = dict.fromkeys(words, 0)
    a = singles = fractional = 0
    for seed in words:
        # Uniform marginal for each path with coupled outputs.
        out = [tuple(v ^ (shifts[j] & (1 if i == j else shifts[i]))
                     for i, v in enumerate(seed)) for j in range(N)]
        ps = [min(1, len(words)*target(x, z, j)) for j, z in enumerate(out)]
        fractional += sum(0 < p < 1 for p in ps)
        for bits in words:
            mass = F(1, len(words))*prod(p if b else 1-p for p, b in zip(ps, bits))
            if not any(bits) or not mass:
                continue
            j = bits.index(1)
            a += mass
            singles += (sum(bits) == 1)
            for i in range(N):
                v = out[i][i]
                actual[i][v] += mass
                flags[i][v] += bits[i]*mass
                if i == j:
                    first[i][v] += mass
            for v in (0, 1):
                z = out[j][:j]+(v,)+out[j][j+1:]
                completed[z] += mass*base[x[j]][v]
    assert a and sum(completed.values()) == a
    assert all(completed[z] <= N*target(x, z) for z in words)
    for i in range(N):
        overlap = sum(min(F(1, len(words)), target(x, z, i)) for z in words)
        assert sum(flags[i]) == overlap
        assert sum(actual[i]) == a
        for v in (0, 1):
            assert flags[i][v] <= min(actual[i][v]/a, extra[x[i]][v])
    return singles, fractional, sum(sum(first[i]) < sum(flags[i]) for i in range(N))


def bias():
    # One path returns its deterministic target, the other its opposite,
    # swapping on a fair seed. Restricting to path zero loses path one.
    flags = [(1, 0), (0, 1)]
    assert sum(f[1] for f in flags if f[0]) == 0
    assert sum(f[1] for f in flags if any(f)) == 1


if __name__ == "__main__":
    bias()
    tests = [experiment(x, s) for x, s in product(words, repeat=2)]
    print("rows, singleton patterns, fractional flags, anchor-only losses",
          len(tests), *map(sum, zip(*tests)))
