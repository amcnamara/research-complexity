"""Evaluation by occupancy counts, without enumerating maps or masks."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement
from math import comb, factorial, perm, prod

from boundary import numerator
from projection import integral_coeff, parts


def counts_table(counts, K):
    """Bivariate coefficients for e_i(f) (sum f_j^2)^l, up to l=K."""
    state = {(0, 0): F(1)}
    for c in counts:
        after = {}
        for (i, l), weight in state.items():
            for u in range(min(1, c)+1):
                for z in range(min((c-u)//2, K-l)+1):
                    key = i+u, l+z
                    value = weight*perm(c, u+2*z)/factorial(z)
                    after[key] = after.get(key, 0)+value
        state = after
    return state


@cache
def basis(n, d, p, a):
    K = 2*p-1
    assert 2*K <= d and 1 <= K <= n
    # Powers of sum f_j^2 / n, completing the degree with v^2.
    guard = [0]*(K+1)
    for j in range(p, K+1):
        for x in range(j+1):
            for y in range(K-j+1):
                guard[x+y] += (comb(K, j)*comb(j, x)*comb(K-j, y)
                               * (-1)**(j-x+y)*2**(K-j-y))
    # Expand e_(n-k)(f-v) and integrate. The omitted v factors supply
    # exactly the degree needed to reach m after the two expansions.
    ordinary = [F(0)]*(n+1)
    for k in range(K):
        c = integral_coeff(d, k, a)
        for i in range(n-k+1):
            ordinary[i] += c*comb(n-i, k)*(-1)**(n-k-i)
    return guard, ordinary


def atom(counts, p, a):
    n, m, K = len(counts), sum(counts), 2*p-1
    guard, ordinary = basis(n, m-n, p, a)
    base = F(numerator(counts, F(1)), factorial(m)*n**m)
    delta = F(0)
    for (i, l), coeff in counts_table(counts, K).items():
        b = m-i-2*l
        value = coeff*factorial(l)*factorial(b)/(factorial(m)*n**b)
        delta += guard[l]*ordinary[i]*value / n**l
    return base-comb(m, n)*delta


if __name__ == "__main__":
    for n, d, p in ((2, 4, 1), (3, 6, 2), (3, 8, 2), (4, 6, 2)):
        m, a = n+d, F(d, n+d)
        expanded = [(integral_coeff(d, k, a), upper)
                    for k, (_, upper, _) in enumerate(parts(n, d, p)) if k < 2*p-1]
        size = 0
        for word in combinations_with_replacement(range(n), m):
            c = tuple(word.count(i) for i in range(n))
            cnt = prod(map(factorial, c))
            expected = F(numerator(c, F(1)), factorial(m)*n**m)
            expected -= comb(m, n)*sum(w*poly.get(c, 0) for w, poly in expanded)*cnt/factorial(m)
            assert expected == atom(c, p, a)
            size += 1
        print(f"n={n} d={d} p={p} vectors={size}")
    counts = (4, 3, 3, 2)*8
    result = atom(counts, 5, F(2, 3))
    print(f"n=32 d=64 p=5 numerator bits={abs(result.numerator).bit_length()} "
          f"denominator bits={result.denominator.bit_length()}")
