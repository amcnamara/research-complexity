"""Pass a degree cutoff to the published literal printer. See application.md."""
from math import isqrt, lcm

from filling import emit


def cutoff(literal_size, coefficient):
    """Positive integer coefficient and unmarked input size, base two."""
    if type(literal_size) is not int or literal_size < 1:
        raise ValueError("positive integer unmarked size required")
    if type(coefficient) is not int or coefficient < 1:
        raise ValueError("positive integer coefficient required")
    return max(5, coefficient * (literal_size - 1).bit_length())


def factors(k, *, primes_only=False):
    """A covers all possible cycle lengths, D the desired coefficients."""
    if type(k) is not int or k < 5:
        raise ValueError("integer cutoff at least five required")
    A = lcm(*(j for j in range(1, k+1) if j % 2 or j <= k-2))
    if primes_only:
        primes = [j for j in range(2, k+1)
                  if all(j % i for i in range(2, isqrt(j)+1))]
        return A, lcm(4, *primes)
    return A, 2*lcm(*range(1, k+1))


def print_at_cutoff(source, k, stream, *, primes_only=False):
    """Literal output may be large. The caller fixes k before seeing marks."""
    A, D = factors(k, primes_only=primes_only)
    emit(source, A*D, stream)
