"""Check the two mixed telescopes using exact log-prime coefficients."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2, prod
from pathlib import Path
from runpy import run_path

prior = run_path(str(Path(__file__).with_name("i20-value-feedback.py")))
combine, cmi, entropy = (prior[k] for k in ("combine", "cmi", "entropy"))


def amount(vector):
    return sum(w * log2(p) for p, w in vector.items())


def H(law, columns):
    masses = defaultdict(F)
    for row, p in law:
        masses[tuple(row[i] for i in columns)] += p
    return entropy(masses.values())


def normal(law):
    total = sum(p for _, p in law)
    return [(row, p/total) for row, p in law]


def check(law, n):
    # Record columns are X^n,Y^n,C,T,M,Z^n. The next law retains only
    # one coordinate, the paired history U and the second message V.
    q = []
    for (x, y, seed, t, m, z), weight in law:
        for i in range(n):
            u = (i, seed, t, x[:i], y[i+1:])
            q.append(((x[i], y[i], u, m, z[i]), weight/n))
    X, Y, C, J, M, Z = [0], [1], [2], [2, 3], [4], [5]
    x, y, u, v, z = [0], [1], [2], [3], [4]
    sx = combine((n, H(q, x)), (-1, H(law, X)))
    sy = combine((n, H(q, y)), (-1, H(law, Y)))
    # Entropy expansion in (6) without the common cross entropy n*ell.
    full = combine((-1, H(law, X+Y)), (1, cmi(law, X, J, Y)),
                   (1, cmi(law, Y, M, X+J)), (1, cmi(law, X, Z, Y+J+M)))
    a = combine((1, H(law, Y+J)), (-1, H(law, X+J)))
    h = combine((1, H(law, X+J+M)), (-1, H(law, Y+J+M)))
    k = combine((1, H(law, X+Y+J+M+Z)), (-1, H(law, Y+J+M+Z)))
    assert full == combine((-1, H(law, Y)), (1, a), (1, h), (-1, k))
    assert a == combine((n, H(q, y+u)), (-n, H(q, x+u)))
    assert h == combine((n, H(q, x+u+v)), (-n, H(q, y+u+v)))
    d1 = combine((n, cmi(q, y, u, [])), (-n, cmi(q, x, u, [])))
    d2 = combine((n, cmi(q, x, v, u)), (-n, cmi(q, y, v, u)))
    assert d1 == combine((1, cmi(law, Y, J, [])), (-1, cmi(law, X, J, [])),
                         (1, sy), (-1, sx))
    assert d2 == combine((1, cmi(law, X, M, J)), (-1, cmi(law, Y, M, J)))
    defects = [cmi(q, x, u, y), cmi(q, y, v, x+u), cmi(q, x, z, y+u+v)]
    last = combine((n, H(q, x+y+u+v+z)), (-n, H(q, y+u+v+z)))
    assert full == combine((-n, H(q, x+y)), *((n, d) for d in defects),
                           (1, sy), (1, last), (-1, k))
    return defects, d1, cmi(law, C, Y, [])


def seed_control(n):
    # Fair bits Y, uniform seed, no messages. The target all zeros
    # is matched only for Y = seed, exactly the law below after tilting.
    tilted = [(((0,)*n, y, y, 0, 0, (0,)*n), F(1, 2**n))
              for y in product(range(2), repeat=n)]
    defects, d1, seed = check(tilted, n)
    assert not any(defects) and d1 == seed == {2: n}


def mixed_control():
    # Binary symmetric observation. Input type (2,1), uniform prior
    # within type. Feedback and forward each carry one bit.
    n = 3
    words = list(product(range(2), repeat=n))
    atoms = []
    report = defaultdict(F)
    for x, y, seed in product(words, words, range(2)):
        if sum(x) != 1:
            continue
        t = seed ^ int(sum(y) > 1)
        m = x[seed] ^ (t & x[2])
        z = (m ^ y[1], seed ^ y[0], t ^ (m & y[2]))
        w = F(1, 6) * prod(F(3 if i == j else 1, 4) for i, j in zip(x, y))
        atoms.append(((x, y, seed, t, m, z), w))
        report[x, z] += w
    tilted = []
    for row, w in atoms:
        x, z = row[0], row[-1]
        # Uniform target at every input. Lift the minimum mass.
        tilted.append((row, w * min(1, F(1, 24)/report[x, z])))
    defects, _, seed = check(normal(tilted), n)
    assert all(defects) and seed, [amount(d) for d in defects]
    print("tilted atoms", len(tilted), "overlap", sum(p for _, p in tilted))
    print("site defects in bits (rounded)", [round(amount(d), 7) for d in defects])


def race_control():
    # Integrate the exact exponential residuals and compare to (9).
    grid = [(F(i, 6), F(j, 6), F(6-i-j, 6))
            for i in range(7) for j in range(7-i)]
    count = 0
    for D, E, N, w in product(grid, grid, [1, 2, 4], range(3)):
        if not (D[w] and E[w]):
            continue
        ratio = D[w] / E[w]
        excess = sum(max(0, ratio*e-d) for d, e in zip(D, E))
        assert N/(N + excess) >= N/(N + ratio) >= F(1, 2)*min(1, N/ratio)
        count += 1
    print("race cases", count)


if __name__ == "__main__":
    for length in range(1, 7):
        seed_control(length)
    mixed_control()
    race_control()
