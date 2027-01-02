"""Exact local checks for the completion argument. No asymptotic inference."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def check_resampling(k, h):
    """Compare every full orientation mass with the auxiliary experiments."""
    q = F(1, 13)
    a, b = q, q / (2*h + 1)
    ref = (1-2*q, q, q)
    heads = ((1-a)*(1-b)/(1-a*b), a*(1-b)/(1-a*b), (1-a)*b/(1-a*b))
    tails = tuple(2*x-y for x, y in zip(ref, heads))
    assert min(tails) >= 0 and sum(tails) == sum(heads) == 1
    total = diag = 0
    for word in product(range(3), repeat=k):
        weight = prod(ref[i] for i in word)
        simulated = sum(prod((heads if j else tails)[i] for i, j in zip(word, coins))
                        for coins in product(range(2), repeat=k)) / (2**k)
        assert weight == simulated
        total += weight
        diag += weight / (2 ** sum(x != 0 for x in word))
    assert total == 1 and diag == (1-q)**k
    return 3**k


def check_diagonals(k):
    count = 0
    for j in range(k+1):
        for l in range(j+1):
            rows = list(combinations(range(j), l))
            for x in rows:
                for y in rows:
                    # A cross selects x on the left and the complement of y on the right.
                    assert len(x) + j - len(y) == j
                    assert bool(set(x) - set(y)) == (x != y)
                    count += 1
    assert count == sum(comb(2*j, j) for j in range(k+1))
    return count


def folds(word):
    v = [0]
    for i, bit in enumerate(reversed(word)):
        v.append((2*bit-1) * (2**i + v[-1]))
    return v[::-1]


def check_reflections(n):
    """Reconstruct one affine test on every prefix and suffix with three products."""
    cases = 0
    for j in range(1, n):
        for word in product((0, 1), repeat=n):
            v = folds(word)
            z = v[j]
            affine = sum((i+2)*v[i] + (i+3)*v[i]**2 + word[i] for i in range(n))
            p = b = 0
            offset, sign = 0, 1
            for i in reversed(range(j)):
                s = 2*word[i]-1
                offset, sign = s * (2**(n-1-i) + offset), s * sign
                p += (i+2)*offset + (i+3)*offset**2 + word[i]
                b += (i+2)*sign + 2*(i+3)*offset*sign
            rest = sum((i+2)*v[i] + (i+3)*v[i]**2 + word[i] for i in range(j, n))
            rest += z*z*sum(i+3 for i in range(j))
            assert affine == p + b*z + rest
            # In a different split use the prefix-product expansion.
            odd, even = word[1::2], word[::2]
            assert v[0] == sum(2**(n-i)
                               * prod(2*t-1 for t in odd[:i//2])
                               * prod(2*t-1 for t in even[:(i+1)//2])
                               for i in range(1, n+1))
            cases += 1
    return cases


if __name__ == "__main__":
    print("orientation laws", sum(check_resampling(4, h) for h in (1, 3, 37)))
    print("diagonal pairs", check_diagonals(8))
    print("prefix equations", check_reflections(9))
