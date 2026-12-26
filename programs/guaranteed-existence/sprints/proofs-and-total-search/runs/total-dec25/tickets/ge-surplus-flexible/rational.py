"""Dyadic coefficients and per-map evaluation for the rational variant."""

from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb, factorial, isqrt, perm

from exact import atoms, numerator


def coefficients(n, d):
    """Return integers to divide by 2^(4m). All operations are exact."""
    m = n+d
    log2 = d.bit_length()-1
    radius = isqrt(n*(log2.bit_length()-1))
    # Integrate powers of z in [-1,1] against the Taylor polynomial.
    density = [F(-radius**2, 6*n)**j/factorial(j) for j in range(m+1)]
    powers = [sum(2*c/(r+2*j+1) for j, c in enumerate(density)) if r%2 == 0 else F()
              for r in range(n+m+2)]
    assert powers[0] > 0
    # Average powers of the rational endpoint (d + radius*z)/n.
    endpoint = [sum(comb(j, r)*d**(j-r)*radius**r*powers[r] for r in range(0, j+1, 2))
                / (n**j*powers[0]) for j in range(n+m+2)]
    series = [F(d*(-d)**j, factorial(j)) for j in range(m+1)]
    return [round(2**(4*m)*sum(c*endpoint[j+k+1]/(j+k+1) for j, c in enumerate(series)))
            for k in range(n+1)]


def elementary(counts):
    e = [1]+[0]*len(counts)
    for i, value in enumerate(counts):
        for r in range(i+1, 0, -1):
            e[r] += value*e[r-1]
    return e


def inputs(counts):
    """Correction coefficients on a word via counts, in the scale used by exact.py."""
    n, m = len(counts), sum(counts)
    d = m-n
    assert d >= 4
    out = [0]*(n+1)
    for a, c in enumerate(counts):
        for b in range(c+1):
            remaining = list(counts)
            remaining[a] -= b
            for r, e in enumerate(elementary(remaining)):
                if not e:
                    continue
                # Ordered b copies of a, then one slot per distinct chosen hole.
                value = perm(c, b)*e*factorial(m-r-b)*n**(r+b)*comb(m, n)
                for k in range(n-r+1):
                    s = 2+k%2
                    if b <= k+s:
                        out[k] += value*(-1)**(n+s-r-b)*comb(n-r, k)*comb(k+s, b)
    return out


def atom(word, n, coeff):
    m = len(word)
    counts = tuple(word.count(j) for j in range(n))
    base = F(numerator(word, n), factorial(n)*n**m)
    delta = sum(c*v for c, v in zip(coeff, inputs(counts)))
    return base-F(delta, 2**(4*m)*factorial(m)*n**(m+1))


if __name__ == "__main__":
    for n, d in ((2, 4), (3, 4), (3, 5), (4, 4)):
        m = n+d
        scale, table = atoms(n, d)
        coeff = coefficients(n, d)
        total = F()
        for w in combinations_with_replacement(range(n), m):
            values = table[w]
            counts = [w.count(j) for j in range(n)]
            assert tuple(inputs(counts)) == values[1:]
            mass = atom(w, n, coeff)
            expected = F(values[0], scale)-F(sum(a*b for a, b in zip(coeff, values[1:])),
                                             2**(4*m)*scale)
            assert mass == expected
            ways = factorial(m)
            for c in counts:
                ways //= factorial(c)
            total += mass*ways
        assert total == 1
        print(f"n={n} d={d} count vectors={comb(n+m-1, m)} total={total}")
    n, d = 48, 14
    values = coefficients(n, d)
    weight = atom(tuple(range(n))+(0,)*d, n, values)
    print(f"n={n} d={d} coefficient bits={max(abs(c).bit_length() for c in values)} "
          f"sample denominator bits={weight.denominator.bit_length()}")
