"""Finite sign enumeration with analytic one-dimensional Gaussian tails."""
from itertools import product
from math import erfc, exp, fsum, isclose, log, prod, sqrt


def upper(mu, var, threshold):
    return erfc((threshold - mu) / sqrt(2*var))/2


def check(n, k, variance, boundary):
    # First k normalized Hadamard rows. Verify orthonormality over integers.
    rows = [[(-1)**((i & j).bit_count()) for j in range(n)] for i in range(k)]
    assert all(sum(x*y for x, y in zip(a, b)) == n*(i == j)
               for i, a in enumerate(rows) for j, b in enumerate(rows))
    v, w = variance+2, variance+4
    proj = [tuple(sum(x*y for x, y in zip(word, row))/sqrt(n) for row in rows)
            for word in product((-1, 1), repeat=n)]
    total, restricted, targets = [], [], []
    for u in proj:
        for x in u:
            y = boundary
            original = -(y-x)**2/variance + y*y/(2*v)
            shifted = -w/(2*v*variance)*(y-2*v*x/w)**2+x*x/w
            assert isclose(original, shifted, abs_tol=1e-11)
        second = (v/sqrt(variance*w))**k * exp(sum(x*x for x in u)/w)
        total.append(second)
        restricted.append(second * prod(upper(2*v*x/w, v*variance/w, boundary)
                                        for x in u))
        targets.append(prod(upper(x, variance, boundary) for x in u))
    p = fsum(targets)/len(proj)
    bound = (1+2/variance)**(k/2)
    assert 0 < p < 1
    assert fsum(total) <= len(proj)*bound*(1+1e-12)
    event_var = [s-t*t for s, t in zip(restricted, targets)]
    assert min(event_var) >= -1e-12
    assert fsum(event_var) <= len(proj)*bound
    # A naive conditioning of the proposal and a lost proposal mass
    # would change the unnormalized mean. Here we keep that mass explicit.
    proposal_mass = upper(0, v, boundary)**k
    assert 0 < proposal_mass < 1
    return p, log(bound)


if __name__ == "__main__":
    answers = [check(n, k, variance, threshold)
               for n in (2, 4, 8) for k in range(1, n+1)
               for variance in (0.125, 1, 4) for threshold in (-1, 0, 1, 3)]
    print("moments and event variances", len(answers))
    print("smallest event mass", min(p for p, _ in answers))
