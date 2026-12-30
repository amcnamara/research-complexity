"""Exact finite checks for proof.md. Standard library only, no randomness."""

from fractions import Fraction
from itertools import product


def check_copy(k, patterns, digits, q, c, mass, y):
    """Scatter each live scalar to all its destinations, reversing (3)."""
    n, m = len(patterns), len(digits)
    jump = [k**u for u in range(n)]
    incoming = [[] for _ in range(m)]
    accumulated = [[0] * (k + 1) for _ in range(m)]
    paid = 0

    def check_signs(z, value):
        live = mass > 0 and digits[z][q] == c
        bound = (n + 1) * mass if live else 0
        for slack in (bound + value, bound - value):
            assert slack >= 0 and (slack > 0) == live

    for z, address in enumerate(digits):
        for h in range(k):
            if h == c:
                continue
            target = z + (h - c) * jump[q] if address[q] == c else None
            value = 0 if target is None else y[target]
            check_signs(z, value)
            paid += 2
            if target is None:
                continue
            for u, digit in enumerate(address):
                if digit != c:
                    continue
                w = z + (h - c) * jump[u]
                if digits[w][q] != c:
                    # Count a column's structural inputs even at zero value.
                    incoming[w].append((z, h, u))
                for a, coeff in enumerate(patterns[u]):
                    accumulated[w][a] += coeff * value

    forced = set()
    for w, address in enumerate(digits):
        if address[q] != c:
            z = w + (c - address[q]) * jump[q]
            assert incoming[w] == [(z, address[q], q)]
            assert accumulated[w][0] == y[w]
            forced.add(w)
        for a, coeff in enumerate(patterns[q]):
            residual = coeff * y[w] - accumulated[w][a]
            if address[q] != c:
                assert residual == 0
            check_signs(w, residual)
            paid += 2
    assert paid == 4 * k * m
    assert len(forced) * k == (k - 1) * m
    return forced


def check_block(k):
    patterns = [(1, *u) for u in product(range(2), repeat=k)]
    n = len(patterns)
    m = k**n
    digits = [tuple((z // k**u) % k for u in range(n)) for z in range(m)]
    tests = [(0, [0] * m), (1, [1] * m), (12, [(w * 5 + 2) % 13 for w in range(m)])]
    if k == 2:
        tests.extend((1, [int(w == j) for w in range(m)]) for j in range(m))
    for q in range(n):
        for mass, y in tests:
            forced = [check_copy(k, patterns, digits, q, c, mass, y) for c in (0, 1)]
            assert len(forced[0] | forced[1]) == m
            # Either single copy leaves an entire slice with residual freedom.
            assert all(len(s) < m for s in forced)
    print(f"k={k}, m={m}: {2*n*len(tests)} copies, every column covered")

    # All bits zero, mass one. Change the first mixed entry in both
    # orientations. At address zero there are no incoming c=0 terms.
    assert all(digit == 0 for digit in digits[0])
    forced_zero = check_copy(k, patterns, digits, 0, 0, 1, [0]*m)
    forced_one = check_copy(k, patterns, digits, 0, 1, 1, [0]*m)
    assert 0 not in forced_zero and 0 in forced_one
    for c in (0, 1):
        bound = (n + 1) * int(digits[0][0] == c)
        assert (-bound <= 1 <= bound) == (c == 0)
    print(f"k={k}: one-copy spurious mixed entry excluded by second copy")


def check_covariance(k):
    """Count all masks with exact multiplicities, without enumerating k^N words."""
    signs = list(product((-1, 1), repeat=k))
    n = len(signs)
    outer = [[a * b for a in u for b in u] for u in signs]
    gram = [0] * (k * k)
    diagonal = [n * int(i == j) for i in range(k) for j in range(k)]
    previous = total = weighted_error = bad = 0
    for j in range(1 << n):
        mask = j ^ (j >> 1)
        if j:
            changed = mask ^ previous
            delta = 1 if changed & mask else -1
            row = outer[changed.bit_length() - 1]
            gram = [a + delta * b for a, b in zip(gram, row)]
        previous = mask
        weight = (k - 1) ** (n - mask.bit_count())
        # Error scaled by (k*N)^2.
        error = sum((k * x - y) ** 2 for x, y in zip(gram, diagonal))
        total += weight
        weighted_error += weight * error
        bad += weight * (4 * error > n * n)
    assert total == k**n
    mean_error = Fraction(weighted_error, total * (k * n) ** 2)
    assert mean_error == Fraction(k - 1, n)
    assert bad * n <= total * 4 * k**2 * (k - 1)
    print(f"k={k}: {1 << n} masks, mean squared error {mean_error}, good {total-bad}/{total}")


def check_isotropic_example():
    # A concrete address for k=16. Four triples have even parity.
    # It omits every prescription violating any of these four checks.
    k = 16
    mask = [u for u in product((-1, 1), repeat=k)
            if all(u[i] * u[i+1] * u[i+2] == 1 for i in range(0, 12, 3))]
    assert len(mask) * k == 2**k
    for i in range(k):
        for j in range(k):
            assert k * sum(u[i] * u[j] for u in mask) == (2**k) * (i == j)
    print(f"k={k}: exact second moment I/{k} on {len(mask)} patterns")


def check_width_and_rank():
    # Include the guard boxes, loss, selector-bank bounds and all masses.
    k = 24
    n = 2**k
    # Lower bound m >= k^12 suffices, avoiding integers of size k^N.
    m = k**12
    p = m
    d = m * m
    display = p + 2*m + p*(p-1)//2 + 2*p*m + d
    other = 2*display + 1 + 2*p*m + p + 1
    assert 16*p*d + 2*p*m*n//k + other <= 17*p*d
    delta = Fraction(4 * k**2 * (k - 1), n)
    assert 16 * delta + Fraction(2*n, m*k) <= Fraction(1, 4)
    assert 4 * (1 - delta - Fraction(1, k)) >= 1
    print(f"k={k}: width and rank margins pass with m reduced to k^12")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the assertions.")
    for size in (2, 3):
        check_block(size)
    for size in (2, 3, 4):
        check_covariance(size)
    check_isotropic_example()
    check_width_and_rank()
