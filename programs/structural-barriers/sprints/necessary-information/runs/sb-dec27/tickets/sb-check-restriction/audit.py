"""Exact checks for restriction views, adaptive scores and the block comparison."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def dot(x, y):
    return (x & y).bit_count() % 2


def views():
    # One output row, j=0. The slots and labels both number three.
    rows = range(1 << 9)
    slots = range(3)
    queries = (1, 2)
    columns = [sum(1 << (3*u + g) for u in slots) for g in range(3)]
    diag, _, side = columns
    lookup = {}
    for u, g in product(slots, queries):
        normal = (7 ^ (1 << g)) << (3*u)
        # Read the parity of diagonal + side for label 1, side for label 2.
        test = side ^ (diag if g == 1 else 0)
        assert dot(test, normal) == 0
        points = [z for z in rows if not dot(z, normal)]
        codes = [bytes(dot(z, r) for z in points) for r in rows]
        assert set(Counter(codes).values()) == {2}
        lookup[u, g] = codes
        for r in rows:
            assert codes[r] == codes[r ^ normal]
            assert codes[r][points.index(test)] == dot(test, r)
            assert dot(diag, r) != dot(diag, r ^ normal)
    # Two views at the same slot with different labels recover the row.
    for u in slots:
        assert len(set(zip(lookup[u, 1], lookup[u, 2]))) == len(rows)

    samples = list(product(queries, repeat=3))
    # For a sampled label vector, check one residual for all three views.
    checks = 0
    for labels in samples:
        moves = [(7 ^ (1 << g)) << (3*u) for u, g in enumerate(labels)]
        for r in rows:
            projection = r & diag
            residual = r ^ sum(move for move in moves if move & projection)
            assert not residual & diag
            for u, g in enumerate(labels):
                original = residual ^ sum(m for m in moves if m & projection)
                assert original == r
                assert lookup[u, g][original] == lookup[u, g][original ^ moves[u]]
                checks += 1

    # Two messages guess the bit returned by the test. A fixed message,
    # a message chosen for the population and one chosen for the sample
    # lead to three different comparisons of the color classes.
    means = []
    for color in (0, 1):
        fiber = [r for r in rows if dot(r, diag) == color]
        fixed = [Q(), Q()]
        adaptive = sampled = Q()
        for r in fiber:
            def score(m, g):
                return int(m == dot(r, side ^ (diag if g == 1 else 0)))
            population = [Q(sum(score(m, g) for g in queries), 2) for m in (0, 1)]
            for m in (0, 1):
                fixed[m] += population[m]
            adaptive += max(population)
            for labels in samples:
                sampled += Q(max(sum(score(m, g) for g in labels) for m in (0, 1)),
                             len(slots)*len(samples))
        means.append(tuple(x/len(fiber) for x in (*fixed, adaptive, sampled)))
    assert means == [(Q(1, 2), Q(1, 2), 1, 1),
                     (Q(1, 2), Q(1, 2), Q(1, 2), Q(3, 4))]
    print("One-view completions 2, joint completions 1, comparisons", checks)
    print("Means by color (fixed 0, fixed 1, population max, sample max)",
          [tuple(map(str, row)) for row in means])


def blocks():
    # Two blocks of three. Every deterministic first bit and every hidden
    # block. Directly count observations under planted and all-miss laws.
    b = 3
    words = list(product(range(b), repeat=2))
    peak = Q()
    backgrounds = 0
    for mask in range(1 << len(words)):
        variation = Q()
        for t in (0, 1):
            plant, miss, joint = Counter(), Counter(), Counter()
            for a, x in enumerate(words):
                bit = (mask >> a) & 1
                for y in words:
                    if y[1-t] == x[1-t]:
                        continue
                    if y[t] == x[t]:
                        plant[bit, y] += 1
                        joint[bit, y[1-t]] += 1
                    else:
                        miss[bit, y] += 1
            norm = sum(plant.values())
            assert sum(miss.values()) == (b-1)*norm
            direct = sum(abs(Q(plant[z], norm)-Q(miss[z], (b-1)*norm))
                         for z in (plant.keys() | miss.keys())) / 2
            posterior = Q()
            for (bit, other), n in joint.items():
                backgrounds += 1
                for v in range(b):
                    y = (v, other) if t == 0 else (other, v)
                    p = Q(plant[bit, y], n)
                    assert Q(miss[bit, y], n*(b-1)) == (1-p)/(b-1)
                    posterior += Q(n, 2*norm)*abs(p-Q(1, b))
            assert direct == Q(b, b-1)*posterior
            variation += direct/2
        peak = max(peak, variation)
    print("Encoders", 1 << len(words), "backgrounds", backgrounds,
          "largest average distance", peak)


def constants():
    assert Q(7, 8)**9 < Q(1, 3) < Q(7, 8)**8
    assert Q(2, 4095) < Q(1, 1024)
    # For the bound a*v <= 3/32 + 11/4*v^2 it suffices that a^2/11 <= 3/32.
    assert Q(4096, 4095)**2 / 11 <= Q(3, 32)
    ceiling = Q(1, 32) + 8*Q(1, 256) + Q(3, 32) + Q(11, 4)*Q(65, 2048)
    assert ceiling < Q(1, 4)
    assert Q(1, 4096) + Q(1, 64) < Q(1, 12)
    print("Probe error", Q(7, 8)**9, "reference bias ceiling", ceiling)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    views()
    blocks()
    constants()
