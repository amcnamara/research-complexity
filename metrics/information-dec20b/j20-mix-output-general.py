"""Exact finite stress tests for j20-mix-output-general.md. Standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod
from random import Random

rng = Random(20261220)
counts = Counter()


def rows(q, total):
    """Joint (symbol, successor) integer masses with sparse and dense rows."""
    a = [[[0] * q for _ in range(q)] for _ in range(2)]
    for i in range(q):
        for _ in range(total):
            a[rng.randrange(2)][i][rng.randrange(q)] += 1
    return a


def perm(m, signed=False):
    q = len(m)
    return sum(
        prod(m[i][p[i]] for i in range(q))
        * (-1 if signed and sum(p[i] > p[j] for i in range(q)
                               for j in range(i+1, q)) % 2 else 1)
        for p in permutations(range(q))
    )


def word_check(ms):
    n, q = len(ms), len(ms[0])
    states = range(q)
    cuts = range(n+1)
    mass = [[0] * q for _ in cuts]
    starts = [[[0] * q for _ in states] for _ in cuts]
    edges = [[[0] * q for _ in states] for _ in range(n)]
    z = 0
    for path in product(states, repeat=n+1):
        w = prod(m[a][b] for m, a, b in zip(ms, path, path[1:]))
        if not w:
            continue
        z += w
        for i, j in enumerate(path):
            mass[i][j] += w
            starts[i][j][path[0]] += w
        for i, (a, b) in enumerate(zip(path, path[1:])):
            edges[i][a][b] += w
    if not z:
        counts["impossible words"] += 1
        return z
    counts["positive words"] += 1
    u = [[[F(a, v or 1) for a in line] for line, v in zip(start, at)]
         for start, at in zip(starts, mass)]
    energy = F(0)
    for i, edge in enumerate(edges):
        for b in states:
            for j in states:
                assert sum(edge[a][b]*u[i][a][j] for a in states) == starts[i+1][b][j]
            for a in states:
                if edge[a][b]:
                    energy += F(edge[a][b], z) * sum(
                        (x-y)**2 for x, y in zip(u[i][a], u[i+1][b]))
    assert energy == 1-sum(F(v, z)*sum(x*x for x in p)
                           for v, p in zip(mass[-1], u[-1]))
    assert energy <= 1

    joint_mass = factorial(q)*prod(mass[0])
    for at, edge in zip(mass, edges):
        if prod(at):
            joint_mass *= F(perm(edge), prod(at))
        else:
            joint_mass = 0
    assert joint_mass == factorial(q)*prod(perm(m) for m in ms)
    assert joint_mass <= factorial(q)*prod(prod(map(sum, m)) for m in ms)
    counts["positive permutation probability"] += bool(joint_mass)

    # Any rank-deficient approximation at distance delta < 1 would change
    # normalized determinant by at most q * 2^(q-1) * delta by multilinearity.
    delta = F(abs(perm(starts[-1], signed=True)), z**q * q * 2**(q-1))
    if not delta:
        counts["singular"] += 1
        return z
    counts["nonsingular"] += 1
    err = F(0)
    for i, at in enumerate(mass):
        assert min(at) >= delta*z
        for a in states:
            for b in range(a):
                assert sum(abs(x-y) for x, y in zip(u[i][a], u[i][b])) >= delta
    for i, edge in enumerate(edges):
        good = [(a,b) for a in states for b in states
                if sum(abs(x-y) for x, y in zip(u[i][a], u[i+1][b])) < delta/3]
        assert len(good) == len({a for a,_ in good}) == len({b for _,b in good})
        bad = 1-F(sum(edge[a][b] for a,b in good), z)
        err += bad
        pp = F(perm(edge), prod(mass[i]))
        assert pp >= max(1-bad/delta, (delta/(2*q*q))**q)
        assert any(all(edge[i][p[i]] >= delta*z/(2*q*q) for i in states)
                   for p in permutations(states))
        counts["matching steps"] += 1
    assert err * delta**2 <= 9*q*energy
    return z


def tape_check(chain, total, q):
    """Test each of four frozen tapes for the same source, all inputs."""
    n = len(chain)
    r = [[F(sum(map(sum, m)), q*total) for m in a] for a in chain]
    y = [[[F(sum(row), total) / (r[i][b] or 1) for row in m]
          for b, m in enumerate(a)] for i, a in enumerate(chain)]
    v = [sum(r[i][b]*max((s-1)**2 for s in y[i][b]) for b in range(2))
         for i in range(n)]
    floor = F(1, 17)
    for _ in range(4):
        tape = [[[rng.randrange(q) for _ in range(q)] for _ in range(2)]
                for _ in chain]
        for start in range(q):
            first = second = raised = F(0)
            for word in product(range(2), repeat=n):
                prob = prod(r[i][b] for i, b in enumerate(word))
                if not prob:
                    continue
                a = start
                val = lifted = F(1)
                for i, b in enumerate(word):
                    val *= y[i][b][a]
                    lifted *= max(floor, y[i][b][a])
                    a = tape[i][b][a]
                first += prob*val
                second += prob*val**2
                raised += prob*lifted
            assert first == 1
            assert second <= prod(1+u for u in v)
            assert 1 <= raised <= prod(1+4*floor*u for u in v)
            counts["fixed tape rows"] += 1


for q, n in [(2, 5), (3, 4)]:
    for total in [1, 2, 5, 11, 101]:
        for _ in range(6):
            chain = [rows(q, total) for i in range(n)]
            assert sum(word_check(ms) for ms in product(*chain)) == q*total**n
            tape_check(chain, total, q)

# Four cyclic rows are dependent, but diagonal entries require four
# distinct nonnegative rectangles since a crossed corner always vanishes.
cycle = [[int((j-i) % 4 < 2) for j in range(4)] for i in range(4)]
assert not perm(cycle, signed=True) and perm(cycle) == 2
assert all(cycle[i][i] for i in range(4))
assert all(not cycle[i][j]*cycle[j][i] for i in range(4) for j in range(i))
assert word_check([cycle]) == 8
print("cyclic rank control passed", dict(counts))
