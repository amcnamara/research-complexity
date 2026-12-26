"""Reproduce finite controls in masks.md with the Python standard library."""
from itertools import product
from math import ceil, exp, fsum, lgamma, log, sqrt
from random import Random


def windows(bins, k):
    n = len(bins)
    return [sum((bins + bins)[j:j+k]) for j in range(n)]


def algebra():
    u, v, n = 29, [0, 1, 7, 4, 11], 4
    tested = 0
    for labels in product(range(n), repeat=len(v)):
        bins = [sum(w for j, w in zip(labels, v) if j == b) for b in range(n)]
        for k, ell in product(range(1, n + 1), range(n + 1)):
            base = sum(windows(bins, k))
            with_target = sum(u + s for s in windows(bins, ell))
            assert base == k * sum(v)
            assert k * with_target - ell * base == n * k * u
            tested += 1
    print("exact decoder checks", tested)


def probability(h, z):
    """Probability of a threshold crossing and information in that one bit."""
    if not z:
        return 0., 0.
    w = exp(-z + (h - 1) * log(z) - lgamma(h))
    if z >= h:
        mass = q = w
        for j in range(h - 1, 0, -1):
            mass *= j / z
            q += mass
            if mass <= 1e-16 * q:
                break
        p = 1 - q
    else:
        mass = p = w * (z / h)
        j = h
        while mass > 1e-16 * p:
            j += 1
            mass *= z / j
            p += mass
        q = 1 - p
    info = w / min(p, q) * w / max(p, q) if min(p, q) > 0 else 0.
    return p, info


def stress(A):
    gen = Random(1901 + A)
    L, h = ceil(sqrt(A)), 2 * A
    worst = 0.
    for v in ([1] * (3*A), [1] * (8*A), [i % 5 / 4 for i in range(8*A)]):
        for _ in range(20):
            bins = [0.] * L
            for w in v:
                bins[gen.randrange(L)] += w
            for u in (0, A/3, A):
                # Necessary crossing conditions under simultaneous frequency
                # errors up to 1/8. Include every permitted crossing width.
                p = [probability(h, u + sum(bins[:k]))[0] for k in range(L + 1)]
                candidates = [k for k in range(1, L + 1)
                              if p[k] >= 3/8 and p[k-1] <= 5/8]
                assert candidates
                for k in candidates:
                    if not u:
                        assert 8 * k >= L
                    for q in windows(bins, k):
                        worst = max(worst, abs(q + u - h) / sqrt(A))
    # Midpoint quadrature on [A/2, 9A]. Keep the smaller tail separately.
    width = 8.5 * A / 4096
    area = width * fsum(probability(h, A/2 + (j + .5) * width)[1]
                        for j in range(4096))
    print(A, f"{worst:.4f}", f"{area * sqrt(A):.5f}")
    assert worst < 18 and 1 < area * sqrt(A) < 2
    # Even allowing arbitrary real thresholds, the two excluded intervals
    # cannot cover the search range. Test integer thresholds on a wider grid.
    for b in range(1, 10 * A + 1):
        assert any(all((u + s - b) * (u + 1 + s - b) > 0 and
                       min(abs(u + s - b), abs(u + 1 + s - b)) >= A/16
                       for s in [0, 4 * A]) for u in range(A//4, A))


if __name__ == "__main__":
    algebra()
    print("A largest_shift_error_over_sqrt_A sqrt_A_times_area")
    for a in [64, 128, 256, 512]:
        stress(a)
