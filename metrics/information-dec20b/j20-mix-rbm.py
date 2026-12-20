"""Finite controls for j20-mix-rbm. Run with python3.13 -B. No packages."""

from functools import reduce
from math import exp, log, log1p
from operator import xor
from random import Random


def geometry(n):
    q = 1 << ((n + 1).bit_length() - 1)
    b = q - 1
    colors = [reduce(xor, (i + 1 for i in range(b) if x >> i & 1), 0)
              for x in range(1 << n)]
    centers = [x for x, col in enumerate(colors) if col < 3]
    assert len(centers) * q == 3 << n
    for x, col in enumerate(colors):
        near = [x] + [x ^ (1 << i) for i in range(b)]
        assert sorted(colors[y] for y in near) == list(range(q))
    return b, colors, centers


def affine_values(n, b, c, K, shares):
    """Expand in *visible* bits, then enumerate the affine form by subset sums."""
    bias = 10*K
    weights = []
    for i in range(n):
        penalty = shares[c ^ (1 << i)] - 10*K if i < b else -12*K
        if c >> i & 1:
            bias += penalty
            weights.append(-penalty)
        else:
            weights.append(penalty)
    out = [bias]
    for w in weights:
        out += [v + w for v in out]
    return out


def exact(n, rng):
    b, colors, centers = geometry(n)
    # Multiples of six remove denominators even at both boundaries.
    K = 600
    f = [rng.choice((-K, K, 6 * rng.randint(-100, 100))) for _ in colors]
    shares = [(2*K + v)//2 if col < 3 else (12*K + v)//3
              for v, col in zip(f, colors)]
    total = [0] * len(f)
    counts = [0] * len(f)
    for c in centers:
        for x, u in enumerate(affine_values(n, b, c, K, shares)):
            d = x ^ c
            inside = d >> b == 0 and d.bit_count() <= 1
            assert (u > 0) == inside and 2*abs(u) >= K
            total[x] += max(0, u)
            counts[x] += inside
    assert set(counts) == {3} and total == [12*K + v for v in f]
    return len(centers)*len(f)


def correction(n):
    b, colors, centers = geometry(n)
    K = 2*log(4*len(centers)*n)
    target = [-(K-1) if x.bit_count() % 2 == 0 else 0 for x in range(1 << n)]
    fit = target[:]
    old = 1.0
    for step in range(6):
        shares = [(2*K + v)/2 if col < 3 else (12*K + v)/3
                  for v, col in zip(fit, colors)]
        errors = [0.] * len(colors)
        actual = [0.] * len(colors)
        for c in centers:
            for x, u in enumerate(affine_values(n, b, c, K, shares)):
                leak = log1p(exp(-abs(u)))
                errors[x] += leak
                actual[x] += max(0, u) + leak
        updated = [v - e for v, e in zip(target, errors)]
        assert all(v-1 <= z <= v for v, z in zip(target, updated))
        delta = max(abs(z - t) for z, t in zip(updated, fit))
        assert delta <= old / 4 + 1e-13
        old = delta
        fit = updated
    assert max(abs(a-12*K-v) for a, v in zip(actual, target)) < 2e-11


if __name__ == "__main__":
    rng = Random(121209)
    checks = sum(exact(n, rng) for n in range(3, 13))
    for n in range(3, 10):
        correction(n)
    print(f"{checks} integer unit/word checks, 10 geometries, 7 numerical corrections")
