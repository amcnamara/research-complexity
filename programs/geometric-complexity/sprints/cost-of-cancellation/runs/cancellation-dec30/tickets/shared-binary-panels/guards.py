"""Exhaust physical permutations including the guard boundary in (47)."""
from itertools import permutations


def readings(s):
    n = len(s)
    m = n//2
    weights = [j for i in range(1, m+1) for j in (i, -i)]
    # Output scale is 32*n, so the first number measures c*lambda.
    marker = s[-2]-s[-1]
    centered = [n*x-sum(s) for x in s]
    error = max(abs(y-marker*b) for y, b in zip(centered, weights))
    return marker, max(0, -32*marker, 32*error-marker)


def test(m):
    l = [j for i in range(1, m+1) for j in (i, -i)]
    trials = 0
    for delta in [0, 1, 2]:
        src = [1000 + 32*y for y in l]
        src[0] += delta
        src[1] -= delta
        x, violation = readings(src)
        assert x > 0 and (violation <= x) and (violation == x) == (delta == 2)
        for dst in permutations(src):
            xp, d = readings(dst)
            if dst != tuple(src):
                assert d > x
                assert not (xp > 0 and d <= xp)
            trials += 1
    return trials


if __name__ == "__main__":
    print("physical relabelings", test(4))
