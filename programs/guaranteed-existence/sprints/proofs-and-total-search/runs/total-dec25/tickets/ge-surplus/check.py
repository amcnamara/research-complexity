"""Exact checks of the lift on one-hot boards. Run with python3 check.py."""

from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial, prod


def numerator(word, n, *, copy=False):
    """Inclusion-exclusion over injections, scaled by n! n^len(word)."""
    # e[s] counts s-subsets of rows on which this word is injective.
    e = [1] + [0] * n
    for j in range(n):
        for s in range(n, 0, -1):
            e[s] += word.count(j) * e[s - 1]
    m = len(word)
    return sum((-1)**(n-s) * (1 if copy else comb(m-s-1, n-s)) * factorial(n-s) * n**s * e[s]
               for s in range(n + 1))


def centered(masks, perms):
    """Collision at 0, using the same scale, via the two surviving sizes."""
    n = len(masks)
    a = [h.bit_count() for h in masks]
    answer = 0
    for perm in perms:
        g = [n * ((h >> j) & 1) - b for h, j, b in zip(masks, perm, a)]
        answer += prod(g)
        for i, b in enumerate(a):
            answer += b * (2*n*(perm[i] == 0) - 1) * prod(g[:i] + g[i+1:])
    return answer


def check_variance(n):
    for k in range(n+1):
        a = Fraction(k, n)
        for d in (0, 1):
            if not 0 <= k-d <= n-1:
                continue
            r = (2*(n+1)*a-n-2*d)/n
            variance = ((k-d)*(1-a)**2 + (n-1-k+d)*a**2)/(n-1)
            assert 4*variance == n**2 * (1-r*r)/(n*n-1)
            assert 2*a <= 1 + Fraction(1, n+1) + abs(r)


def test(n):
    rows = range(n)
    m = n + 2
    scale = factorial(n) * n**m
    # Row symmetry allows deletion of the last row and a single collision pair.
    weights = {w: numerator(w, n) for w in product(rows, repeat=m)}
    assert sum(weights.values()) == scale
    for w in product(rows, repeat=m-1):
        assert sum(weights[w + (j,)] for j in rows) == n * numerator(w, n)
    # Two deletions leave the uniform permutation law.
    for w in product(rows, repeat=n):
        assert sum(weights[w + (j, k)] for j in rows for k in rows) == (
            n**m if len(set(w)) == n else 0)
    copied = {w: numerator(w, n, copy=True) for w in weights}
    assert sum(copied.values()) == (n+1)*scale
    assert sum(v for w, v in copied.items() if w[:2] == (0, 0)) == 2*scale // n**2
    independent = sum(numerator(w[:-1], n) for w in weights if w[0] == w[-1] == 0)
    assert independent * n**2 == scale
    perms = list(permutations(rows))
    allowed = [tuple(j for j in rows if (h >> j) & 1) for h in range(2**n)]
    full = 2**n - 1
    peak = count = 0
    # The n residual rows can be permuted, so multisets cover every box.
    for hs in combinations_with_replacement(range(2**n), n):
        raw = sum(weights[0, 0, *w] for w in product(*(allowed[h] for h in hs)))
        assert raw == centered(hs, perms)
        # A tensor with every deletion zero may change the two masses.
        # Their signed difference has to remain fixed.
        if n > 1:
            perturb = [int(j == 0) - int(j == 1) for j in rows]

            def box(sets):
                base = sum(weights[0, 0, *w] for w in product(*sets))
                return base + prod(sum(perturb[j] for j in s) for s in sets)

            sets = [allowed[h] for h in hs]
            other = [allowed[full ^ h] for h in hs]
            delta = box(sets) - (-1)**n * box(other)
            assert delta == sum(box(sets[:i] + [rows] + sets[i+1:]) for i in rows)
            k = (n+1)//2
            if hs == (2**k-1,) * n:
                p = Fraction(k, n)
                q = (1-p)**k * (-p)**(n-k) / (p*(1-p))
                assert Fraction(delta, scale) == q/n
        if hs.count(full) >= 2:
            assert raw == 0
        if hs == (1,) * (n-1) + (full,):
            assert Fraction(raw, scale) == Fraction((-1)**(n-1), n**n)
        peak = max(peak, abs(raw))
        count += 1
    if n % 2 == 0:
        half = ((1 << (n//2)) - 1,) * n
        assert abs(centered(half, perms)) * n**2 * 2**n == scale * (1 + 2*n)
    assert peak * n**2 * 2**n <= scale * (1 + 10*n)
    print(f"n={n} maps={len(weights)} boxes={count} peak={Fraction(peak, scale)}")


if __name__ == "__main__":
    for holes in range(2, 65):
        check_variance(holes)
    for holes in range(1, 5):
        test(holes)
