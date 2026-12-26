"""Exact checks for the signed slot matrices. No numerical optimization."""

from fractions import Fraction as F
from itertools import permutations
from math import comb, exp, factorial, prod
from random import Random

from range_check import biased, levels


def permanent(rows):
    N = len(rows)
    assert all(len(row) == N for row in rows)
    mean = F(sum(prod(row[j] for row, j in zip(rows, perm))
                 for perm in permutations(range(N))), factorial(N))
    q = [F(sum(x*x for x in row), N) for row in rows]
    columns = [F(sum(x*x for x in col), N) for col in zip(*rows)]
    assert mean**2 <= min(prod(q), prod(columns))

    # Pair successive rows. Compare the two-by-two permanent moments to
    # independent draws with replacement, including the diagonal correction.
    pairs = F(1) if N % 2 == 0 else q[-1]
    for i in range(0, N-1, 2):
        u, v = rows[i:i+2]
        dot = F(sum(a*b for a, b in zip(u, v)), N)
        diag = F(sum((a*b)**2 for a, b in zip(u, v)), N)
        exact = F(sum((u[a]*v[b] + u[b]*v[a])**2 for a, b in permutations(range(N), 2)),
                  4*N*(N-1))
        assert exact == ((q[i]*q[i+1]+dot**2)*N/2 - diag)/(N-1)
        pairs *= exact
    assert mean**2 <= pairs
    return mean


def check(n, d, masks):
    N, t = n+d-2, d-1
    # Entries of the matrices in the proof times n, computed as integers.
    rows = []
    for h in masks:
        size = h.bit_count()
        rows.append([2*size]*t + [2*(n*((h >> j) & 1)-size) for j in range(n)])

    def omit(j):
        return permanent([u[:j] + u[j+1:] for u in rows]) / n**N

    fixed = [omit(t+j) for j in range(n)]
    full = omit(0) if t else 0
    unpinned = sum(fixed)/n
    prediction = 2*fixed[0] - unpinned + F(t, n)*full
    # Test the weighted bound without square roots. Replace e by 3
    # and (a+b)^2 by 2(a^2+b^2) on the right-hand side of (12).
    c = [F(sum(a*a for a in column), N*n*n) for column in zip(*rows)]
    if all(c):
        r2 = sum(c[t:])/n
        dist2 = sum((1-cj)**2/cj for cj in c[t:])/n
        assert unpinned**2 <= 2 * (3*r2/n + dist2) * prod(c)

    raw = levels(masks, n, list(permutations(range(n))))
    assert prediction == F(raw*2**N, factorial(n)*n**N*comb(N, t))


if __name__ == "__main__":
    rng = Random(17)
    for h, extra in [(3, 2), (4, 3), (5, 2)]:
        size = h+extra-2
        full_mask = 2**h-1
        tests = [[rng.randrange(1, full_mask) for _ in range(size)] for _ in range(30)]
        tests += [[k]*size for k in range(full_mask+1)]
        tests += [[k if i % 2 else full_mask ^ k for i in range(size)]
                  for k in range(1, full_mask)]
        for test in tests:
            check(h, extra, test)
        print(f"n={h} d={extra} cases={len(tests)}")
    for h in (64, 256, 1024, 4096):
        t = 3*int(h**0.5)
        k = round(F(h, 2) + F(t, 6))
        normalized = abs(biased(h, t+1, k)[0])
        print(f"n={h} t={t} common box / prediction = "
              f"{float(normalized)/(2*exp(t*t/(6*h))):.8f}")
