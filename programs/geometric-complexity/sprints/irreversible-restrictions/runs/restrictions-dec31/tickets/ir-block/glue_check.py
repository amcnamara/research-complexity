"""Finite signed tests of the common input, guards, and an inactive crossing."""
from fractions import Fraction as F
from itertools import product
from random import Random


def H(x):
    return max(x, 0)


def clamp(x, d):
    return x-H(x-d)+H(-x-d)


def trial(t, s, x, z, scales):
    peaks = [H(t-abs(s-4*i*t)) for i in range(len(x))]
    assert sum(p > 0 for p in peaks) <= 1
    local = [clamp(a, p) for a, p in zip(x, peaks)]
    g = sum(c*a for c, a in zip(scales, local))
    q = H(g)
    wrong, moved = 0, 0
    for i, (p, c) in enumerate(zip(peaks, scales)):
        b = F(p, 4)+clamp(z[i], p)
        lam = (-1)**i
        old = b+lam*H(local[i])
        d = sum(peaks)-p
        unguarded = b+lam*(q-(g if c < 0 else 0))/abs(c)
        changed = unguarded-max(map(abs, scales))/abs(c)*d
        assert H(changed) == H(old)
        if old > 0:
            assert d == 0 and changed == old
        wrong += H(unguarded) != H(old)
        moved += changed != old
    return wrong, moved


def inactive():
    # min(f,f-g) on the two generators of a cone and their sum.
    def value(a, b):
        return H(a-H(a-b))
    assert value(1, 0) == value(0, 1) == 0 and value(1, 1) == 1
    # The interpolation inequality is equivalent to finding no positive
    # value at a generator or on its crossing with an opposite-sign generator.
    cases = 0
    for f, g, a, b in product(range(-3, 4), repeat=4):
        if a <= 0 or b >= 0:
            continue
        low = max(F(0), F(f, a))
        high = min(F(1), F(g, b))
        assert (low <= high) == (f <= H(a) and g <= H(b) and -b*f+a*g <= 0)
        cases += 1
    return cases


def overlap():
    # Opposite outgoing coefficients. Both intended outputs can be positive.
    used = 0
    for x, a, b in product(range(-3, 4), repeat=3):
        q = H(x)
        desired = (H(a+H(x)), H(b-H(-x)))
        assert (H(a+q), H(b+x-q)) == desired
        used += all(desired)
    return used


if __name__ == "__main__":
    rng = Random(617)
    stats = []
    for n in (2, 3, 5, 8, 13):
        for _ in range(120):
            t = rng.randint(1, 10)
            s = 4*rng.randrange(n)*t+rng.randint(-t, t)
            x = [rng.randint(-12, 12) for _ in range(n)]
            z = [rng.randint(-12, 12) for _ in range(n)]
            scales = [F(rng.choice((-7, -2, 1, 4)), rng.randint(1, 5))
                      for _ in range(n)]
            stats.append(trial(t, s, x, z, scales))
    print("trials, wrong without guard, changed gaps", len(stats),
          *map(sum, zip(*stats)))
    print("opposite-ray cases, positive overlaps", inactive(), overlap())
