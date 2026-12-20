"""Exact overlap checks on sparse product demands and concentrated mixtures."""
from fractions import Fraction as F
from itertools import product
from math import prod


def overlap(p, q):
    return sum(min(x, y) for x, y in zip(p, q))


def trials(k, t, rare):
    a = 1/t
    B = a**k/t
    r = (F(2, 3)-rare, F(1, 3), rare, F(0))
    words = list(product(range(4), repeat=k))
    ref = [prod(r[i] for i in w) for w in words]
    q = [(m + (r[w[0]] if len(set(w)) == 1 else 0))/2 for m, w in zip(ref, words)]
    assert sum(q) == 1
    f = [y if y <= B*m else 0 for m, y in zip(ref, q)]
    group = [tuple(i == 1 for i in w) for w in words]
    avg = {}
    for c in set(group):
        avg[c] = (sum(y for y, g in zip(f, group) if g == c)
                  / sum(y for y, g in zip(ref, group) if g == c))
    f0 = [avg[g]*m for g, m in zip(group, ref)]
    assert sum(f0) == sum(f)
    # Exact slot probabilities need not have the same support.
    pool = [r, (0, 0, 0, 1), (F(1, 2), 0, F(1, 2), 0),
            (0, F(1, 4), 0, F(3, 4)), (F(3, 4), F(1, 4), 0, 0)]
    h = t/(k*a**(k-1))
    for j in range(len(pool)**2):
        rows = [pool[(j//5+i*(j % 5)) % 5] for i in range(k)]
        actual = [prod(row[i] for row, i in zip(rows, w)) for w in words]
        rho = [[p/v if v and p <= a*v else F(0) for p, v in zip(row, r)]
               for row in rows]
        trimmed = [prod(row[i] for row, i in zip(rho, w))*v for w, v in zip(words, ref)]
        rounded = [prod((row[i]//h)*h for row, i in zip(rho, w))*v
                   for w, v in zip(words, ref)]
        assert overlap(q, actual)-overlap(f, trimmed) <= (k+1)*t
        assert all(0 <= x-y <= t*v for x, y, v in zip(trimmed, rounded, ref))
        test = [y > z for y, z in zip(rounded, f0)]
        true = sum(trimmed)-overlap(f0, trimmed)
        measured = sum(x-z for x, z, keep in zip(trimmed, f0, test) if keep)
        assert 0 <= true-measured <= t
    return sum(q) > sum(f)


changes = sum(trials(k, t, rare) for k, t, rare in
              product((1, 2, 3, 4), (F(1, 3), F(1, 80)), (F(1, 32), F(1, 2**160))))
assert changes > 0
print(400, "product tests with", changes, "supply laws strictly truncated")
