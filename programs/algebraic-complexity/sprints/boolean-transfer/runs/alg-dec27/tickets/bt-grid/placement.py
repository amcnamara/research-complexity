"""Numerical checks for (8), exact cover checks for (9). No price oracle."""
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import ceil, cos, fsum, isqrt, log, pi, sin, sqrt
from random import Random

from replay import grid


@cache
def green_placement(side):
    """Use cosine modes as in local.md. Coordinates are in the mode basis."""
    n = side * side
    edges, _ = grid(side)

    def path(j, x):
        scale = sqrt((2 if j else 1) / side)
        return scale * cos(pi*j*(x + 0.5)/side)

    def mode(j, k):
        return [path(j, v // side)*path(k, v % side) for v in range(n)]

    pairs = list(product(range(side), repeat=2))[1:]
    values = [mode(i, j) for i, j in pairs]
    lambdas = [4*(sin(pi*i/(2*side))**2 + sin(pi*j/(2*side))**2)
               for i, j in pairs]
    edges_in_basis = [[(v[a]-v[b])/w for v, w in zip(values, lambdas)]
                      for a, b in edges]
    norm2 = max(fsum(x*x for x in f) for f in edges_in_basis)
    # Test divergence on each singleton and coordinate, hence all indicators
    # by linearity. The output here is in the original vertex basis.
    worst = 0.0
    for a in range(n):
        div = [fsum(((i == a)-(j == a))*f[z]
                    for (i, j), f in zip(edges, edges_in_basis))
               for z in range(n-1)]
        for b in range(n):
            entry = fsum(x*val[b] for x, val in zip(div, values))
            worst = max(worst, abs(entry - ((a == b)-1/n)))
    assert worst < 1e-10 and norm2 <= 8*log(2*side)
    return worst, norm2


def verify_cover(r, k, rng):
    d = r*r
    side = isqrt(4*k-1)+1
    assert side == ceil(2*sqrt(k)) <= r
    starts = list(range(0, r-side+1, side))
    if r % side:
        starts.append(r-side)
    squares = [set((i+s)*r+(j+t) for i, j in product(range(side), repeat=2))
               for s, t in product(starts, repeat=2)]
    assert all(1 <= sum(v in s for s in squares) <= 4 for v in range(d))
    if r <= 4:
        cuts = (set(c) for n in range((k+1)//2, 2*k+1)
                for c in combinations(range(d), n))
    else:
        cuts = (set(rng.sample(range(d), rng.randint((k+1)//2, 2*k)))
                for _ in range(100))
    count = 0
    for cut in cuts:
        overlaps = [len(s & cut) for s in squares]
        assert max(overlaps)*2 <= side*side
        # Unnormalized squared Green component of (9).
        score = sum(a*(1-Fraction(a, side*side)) for a in overlaps)
        assert 4*score >= k
        count += 1
    return count


if __name__ == "__main__":
    rng = Random(271)
    counts = sum(verify_cover(r, k, rng)
                 for r in range(2, 11) for k in range(1, (r*r)//4 + 1))
    errors = [green_placement(side)[0] for side in range(2, 11)]
    print(f"{counts} cuts, sides 2..10, maximum divergence error {max(errors):.3g}")
