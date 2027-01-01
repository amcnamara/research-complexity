"""Exact guard and deletion tests on the ties, using the direct word profiles."""

from fractions import Fraction as Q
from tie import d, target, masks, words, zero, star


def check(m, theta):
    u = Q(1, m+1)
    e = u/(m-theta)
    assert m >= 2 and 0 < theta <= 1
    # A column label here specifies precisely one marker per vertex.
    # Using the same relevant bits for the marked columns is allowed.
    z = {(star, 0): u}
    for i in range(1, m+1):
        z[star, i] = -e
        z[zero, i] = u+e
    M = sum(z.get((star, i), 0) for i in range(m+1))
    assert M == -theta*e
    assert sum(z.values()) == 1 and len(z) == 2*m+1
    assert sum(w < 0 for w in z.values()) == m
    assert all(M-theta*z[star, i] == 0 and M+z[zero, i] >= 0 for i in range(1, m+1))
    assert all(z[star, i]+z.get((zero, i), 0) == u for i in range(m+1))
    assert M+u >= 0
    assert 2-sum(z[zero, i] for i in range(1, m+1))/m >= 0
    gap = theta/(2*m-theta)
    assert all(target(star, a) == 1 and target(zero, a) == 0 for a in masks)
    assert -M == gap * sum(abs(c) for (x, _), c in z.items() if x == star)

    checked = 0
    for i in range(m+1):
        for x in words:
            p = int(x == star)
            gate = int(x == zero and i > 0)
            pos = [p + int(x == zero and i == j) for j in range(1, m+1)]
            neg = [p - theta*int(x == star and i == j) for j in range(1, m+1)]
            lower = sum(neg)/m
            assert min(pos + neg) >= 0
            assert Q(sum(pos), m) - Q(gate, m) == p
            assert (1-theta/m)*p <= lower <= p
            paid = lower*2*m/(2*m-theta)
            assert abs(paid-p) <= gap*p
            if (x, i) != (star, 0):
                assert lower*m/(m-theta) == p
            for j in range(1, m+1):
                if (x, i) != (star, j):
                    assert neg[j-1] == p
                if (x, i) != (zero, j):
                    assert pos[j-1] == p
            checked += 1
    print("m", m, "theta", theta, "relative gap", gap, "support", len(z),
          "column checks", checked)


if __name__ == "__main__":
    for m in (2, 7, d-1, 31):
        for theta in (Q(1), Q(1, 3), Q(1, 10**9)):
            check(m, theta)
