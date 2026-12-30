"""Exact arithmetic checks of folded edges and perspective coefficients."""
from fractions import Fraction as F
from itertools import product


def test_slope(m, a, b):
    gaps = [a+(2*i+1)*b for i in range(m)]
    s = 1 if sum(g > 0 for g in gaps) >= m//2 else -1
    times = set()
    for i, g in enumerate(gaps):
        if s*g <= 0:
            continue
        t = F(s*((2*i+1)*a-b), g)
        assert t not in times
        times.add(t)
        x = s*b + t*a
        y = -s*a + t*b
        assert y < 0 and x + (2*i+1)*y == 0
        # Integer objective values after clearing the common denominator.
        scaled = [j*(x*g).numerator+j*j*(y*g).numerator for j in range(m+1)]
        assert (x*g).denominator == (y*g).denominator == 1
        best = max(scaled) if g > 0 else min(scaled)
        assert [j for j in range(m+1) if scaled[j] == best] == [i, i+1]
    assert len(times) >= m//2
    return len(times)


def test_weights(m):
    # Three slice supports coincide at the chosen score.
    c = m*m + m + 1
    for j in range(m+1):
        w = c-j-j*j, j, j*j
        assert sum(w) == c and min(w) >= 0
        # Score along the indicated price line, modulo the common translation.
        vals = [6*j*i-3*i*i for i in range(m+1)]
        assert max(vals) == 3*j*j and vals.index(max(vals)) == j
        assert sum(7*a for a in w) == 7*c


if __name__ == "__main__":
    lines = crossings = 0
    for p in range(1, 7):
        m = 2**p
        test_weights(m)
        for a, b in product(range(-7, 8), repeat=2):
            if (a, b) != (0, 0):
                crossings += test_slope(m, a, b)
                lines += 1
        # Hit the case of a zero slope difference at each index.
        for i in range(m):
            crossings += test_slope(m, -2*i-1, 1)
            lines += 1
    print("line tests", lines, "distinct crossings summed over lines", crossings)
