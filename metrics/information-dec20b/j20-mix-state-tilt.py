"""Small exact stress tests. Python 3.13, no dependencies."""

from fractions import Fraction
from itertools import product
from random import Random

# The test tree uses nine binary leaves and fan-in three, keeping at most
# two non-default factors per node. Read matrices in chronological order.
Q = 3
N = 9
I = tuple(int(i == j) for i in range(Q) for j in range(Q))


def matrix(f):
    return tuple(int(f[i] == j) for i in range(Q) for j in range(Q))


def mul(a, b):
    return tuple(sum(a[Q*i+t]*b[Q*t+j] for t in range(Q))
                 for i in range(Q) for j in range(Q))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def ordered(items):
    out = I
    for v in items:
        out = mul(out, v)
    return out


def node(child, true, default):
    actual = ordered(true)
    full = ordered(child)
    dropped = ordered(sub(v, w) for v, w in zip(child, default))
    approx = sub(full, dropped)
    defect = sum(v*v for v in dropped)
    missed = all(v != w for v, w in zip(true, default))
    return approx, actual, defect, missed


def tree(inputs, defaults):
    first = [node(inputs[i:i+3], inputs[i:i+3], defaults[i:i+3])
             for i in range(0, N, 3)]
    a, t, e, bad = zip(*first)
    p, exact, cost, fail = node(a, t, defaults[N:])
    defect = cost+sum(e)
    if not fail and not any(bad):
        assert p == exact and not defect
    if not defect:
        assert p == exact
    assert exact == ordered(inputs)
    return p, exact, defect


def degree_and_mass(values):
    coefficients = values[:]
    for i in range(len(values).bit_length()-1):
        for x in range(len(values)):
            if x >> i & 1:
                coefficients[x] -= coefficients[x ^ (1 << i)]
    degree = max((x.bit_count() for x, c in enumerate(coefficients) if c), default=0)
    return degree, sum(map(abs, coefficients))


def stress():
    rng = Random(93)
    maps = [matrix(f) for f in product(range(Q), repeat=Q)]
    cycle, swap = matrix((1, 2, 0)), matrix((1, 0, 2))
    assert mul(swap, cycle) != mul(cycle, swap)
    trials = nonzero_defects = wrong = escaped = 0
    attained_degree = max_score_degree = 0
    for sample in range(16):
        choices = [(cycle, swap)]*N if sample < 8 else [
            (rng.choice(maps), rng.choice(maps)) for _ in range(N)]
        defaults = [rng.choice(maps) for _ in range(N+3)]
        rows = []
        for word in range(1 << N):
            inputs = [v[word >> i & 1] for i, v in enumerate(choices)]
            p, t, e = tree(inputs, defaults)
            # Terminal costs 0, 1, 2. A defect costs an additional 16.
            cost = p[1]**2+2*p[2]**2+16*e
            if not e:
                assert cost == t[1]+2*t[2]
            else:
                assert cost >= 16
            rows.append((p, cost, e))
            trials += 1
            nonzero_defects += bool(e)
            wrong += p != t
            escaped += e != 0 and p == t
        for j in range(Q*Q):
            deg, size = degree_and_mass([p[j] for p, _, _ in rows])
            assert deg <= 4
            assert size <= (3**3 * (3**3 * 3**2)**2)
            attained_degree = max(attained_degree, deg)
        assert degree_and_mass([c-16*e for _, c, e in rows])[0] <= 8
        score_degree = degree_and_mass([c for _, c, _ in rows])[0]
        assert score_degree <= 2*3*2
        max_score_degree = max(max_score_degree, score_degree)
    assert wrong and escaped and attained_degree == 4
    return trials, nonzero_defects, wrong, escaped, max_score_degree


def binary_control():
    # Over eight leaves r=1, b=2: the residual square can reach degree four.
    cycle, swap = matrix((1, 2, 0)), matrix((1, 0, 2))
    records = []
    for word in range(256):
        data = [swap if word >> i & 1 else cycle for i in range(8)]
        level = [(a, a, cycle) for a in data]
        cost = 0
        while len(level) > 1:
            next_level = []
            for start in range(0, len(level), 2):
                child, true, default = zip(*level[start:start+2])
                val, target, e, _ = node(child, true, default)
                cost += e
                next_level.append((val, target, ordered(default)))
            level = next_level
        val, target, _ = level[0]
        assert target == ordered(data)
        if not cost:
            assert val == target
        records.append((val, cost))
    for j in range(Q*Q):
        assert degree_and_mass([a[j] for a, _ in records])[0] <= 1
    assert degree_and_mass([v for _, v in records])[0] == 4
    return sum(not v for _, v in records)


def rare():
    # One accepted word. Freeze defaults at its actual subtrees.
    reject = matrix((1, 1, 1))
    weights = []
    for word in range(1 << N):
        inputs = [reject if word >> i & 1 else I for i in range(N)]
        p, t, e = tree(inputs, [I]*(N+3))
        assert (t[0] == 1) == (word == 0)
        # Multiples of log two give exact rational visible weights.
        weights.append(Fraction(1, 2**(16*(p[1]**2+p[2]**2+e))))
    assert weights[0] == 1 and sum(weights[1:]) <= Fraction(511, 2**16)
    assert 1 - 1/sum(weights) < Fraction(1, 32)
    return len(weights)


def tapes():
    # At each position choose one of two deterministic maps with a fair coin.
    a, b = matrix((1, 2, 0)), matrix((1, 0, 2))
    c = matrix((0, 0, 2))
    choices = ((a, b), (b, c))
    for x in product((0, 1), repeat=4):
        mean = [tuple(Fraction(i+j, 2) for i, j in zip(*choices[v])) for v in x]
        terms = [ordered(choices[v][bit] for v, bit in zip(x, tape))
                 for tape in product((0, 1), repeat=4)]
        assert ordered(mean) == tuple(Fraction(sum(col), 16) for col in zip(*terms))


if __name__ == "__main__":
    print("trials, defects, wrong roots, defects with correct roots, score degree", stress())
    print("binary clean words", binary_control(), "of 256")
    print("rare words", rare())
    tapes()
    print("16 exact averaged transition products")
