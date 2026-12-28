"""Finite structural checks for the two intersecting groupings.

No decision problem is evaluated. Small numbers exercise the individual
mechanisms separately. They do not instantiate the asymptotic construction.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial, isqrt


def evaluate(coeffs, point, modulus):
    """Low-degree coefficients first, over a small binary polynomial field."""
    limit = 1 << (modulus.bit_length() - 1)
    value = 0
    for c in reversed(coeffs):
        x, y, value = value, point, c
        while y:
            if y & 1:
                value ^= x
            x <<= 1
            if x >= limit:
                x ^= modulus
            y >>= 1
    return value


def independence():
    # F_8 with X^3+X+1, all polynomials of degree < 3.
    # Test the factorial tail with more indicators than coefficients.
    words = [tuple(evaluate(c, i, 0b1011) for i in range(8))
             for c in product(range(8), repeat=3)]
    for names in product(range(8), repeat=3):
        if len(set(names)) == 3:
            triples = {tuple(w[i] for i in names) for w in words}
            assert len(triples) == 8**3
    zero_at_three = sum(not any(z & 1 for z in w[:3]) for w in words)
    assert zero_at_three == len(words) // 8
    sizes = [1, 0, 2, 3, 1, 0, 4, 2]
    counts = [sum(z < b for z, b in zip(w, sizes)) for w in words]
    mean = Fraction(sum(sizes), 8)
    for z in range(1, 4):
        moment = Fraction(sum(comb(c, z) for c in counts), len(counts))
        assert moment <= mean**z / factorial(z)
        for threshold in range(z, 9):
            tail = Fraction(sum(c >= threshold for c in counts), len(counts))
            assert tail * comb(threshold, z) <= moment
    print("descriptions, low three bits zero, success-count histogram",
          len(words), zero_at_three, sorted(Counter(counts).items()))


K, R, J, DEPTH = 4, 4, 2, 2
L, LP = R**DEPTH, (R + J)**DEPTH
M, MP = K * L, K * LP
COEFFS = ((1, 7, 23), (3, 11, 17))


def digits(n, base):
    return [(n // base**k) % base for k in reversed(range(DEPTH))]


def shift(level, u, v, prefix, coeffs):
    name = (u * K + v) * R**level + prefix
    assert 0 <= name < 256
    # F_256 in the binary basis with X^8+X^4+X^3+X^2+1.
    return evaluate(coeffs[level], name, 0b100011101) % J


def image(t, x, coeffs=COEFFS):
    u, tail = divmod(x, L)
    v = (u + t) % K
    prefix, right = 0, v
    for level, digit in enumerate(digits(tail, R)):
        right = right * (R + J) + digit + shift(level, u, v, prefix, coeffs)
        prefix = prefix * R + digit
    return right


def inverse(t, y, coeffs=COEFFS):
    v, tail = divmod(y, LP)
    u, prefix = (v - t) % K, 0
    for level, digit in enumerate(digits(tail, R + J)):
        left = digit - shift(level, u, v, prefix, coeffs)
        if not 0 <= left < R:
            return None
        prefix = prefix * R + left
    return u * L + prefix


def right_passes(t):
    # Return paths use no rows. Emit only the active sites of each pass.
    for wrap in (False, True):
        for b in range(MP):
            if (b // LP < t) == wrap and inverse(t, b) is not None:
                yield b


def routes():
    # Row indexed independently of the physical sweep. Each tuple in the
    # reference list is the actual site on its reader, with its copy tag.
    tagged = set()
    stale_tags = set()
    row_count = 0
    holes = 0
    for t in range(K):
        active = list(right_passes(t))
        assert active == [image(t, x) for x in range(M)]
        holes += sum(inverse(t, y) is None for y in range(MP))
        assert [inverse(t, y) for y in active] == list(range(M))
        layers = [[], [], [], []]
        for i, x, y in product(range(K), range(M), range(M)):
            j = (i + t) % K
            tagged.add(((i, y), (j, x)))
            stale_tags.add(((i, y), (i, x)))  # negative control without the tag rotation
            row_count += 1
            layers[0].append((i, x, y))
            layers[1].append((i, image(t, x), y))
            layers[2].append((j, x, y))
            layers[3].append((j, x, image(t, y)))
        outer = [j for wrap in (False, True) for j in range(K) if (j < t) == wrap]
        sweeps = [product(range(K), range(M), range(M)),
                  product(range(K), active, range(M)),
                  product(outer, range(M), range(M)),
                  product(outer, range(M), active)]
        for sites, sweep in zip(layers, sweeps):
            assert len(sites) == len(set(sites)) and sites == list(sweep)
    assert len(tagged) == row_count == (K * M)**2
    assert len(stale_tags) * K == row_count
    assert holes == (MP - M) * K
    print("rows, rotated and unrotated tag pairs, holes per graph",
          row_count, len(tagged), len(stale_tags), holes)


def protected_read():
    # Check both parities in a small independent block example. The first
    # two original letters are saved once. No report window consumes them.
    width, groups, group, prefix = 8, 4, 64, 2
    for parity, piece in product(range(2), range(width)):
        actual = list(range(prefix))
        raw = []
        far = []
        for block in range(groups):
            start = block * group
            if block % 2 == parity:
                for off in range(group):
                    n = start + off
                    if n >= prefix:
                        actual.append(n)
                    raw.append(n if n >= prefix else None)
            elif block == 0:
                actual.extend(range(prefix, group))
            else:
                actual.extend(range(start, start + piece))
                far.append(start + piece)
                actual.append(far[-1])
                actual.extend(range(start + piece + 1, start + group))
        assert actual == list(range(groups * group))
        assert raw.count(None) == (prefix if parity == 0 else 0)
        assert all(n % group == piece for n in far)
    print("protected read and window cases", width * 2)


def adverse():
    # Only selected values need to vanish. Build nonconstant polynomials.
    # Here use a small integral cube, independently of the asymptotic l.
    size = 2
    zero = []
    for level in range(DEPTH):
        poly = [1]
        for u, t in product(range(size), repeat=2):
            root = (u * K + u + t) * R**level
            coeffs = [0] * (len(poly) + 1)
            for j, c in enumerate(poly):
                coeffs[j] ^= evaluate((0, c), root, 0b100011101)
                coeffs[j + 1] ^= c
            poly = coeffs
        zero.append(poly)
    assert any(image(t, x, zero) != image(t, x, ((0,),) * DEPTH)
               for t in range(K) for x in range(M))
    sites = [set() for _ in range(4)]
    for t, i, u, v in product(range(size), repeat=4):
        x, y = L * u, L * v
        assert image(t, x, zero) == LP * (u + t)
        assert image(t, y, zero) == LP * (v + t)
        j = (i + t) % K
        sites[0].add((i, x, y))
        sites[1].add((i, image(t, x, zero), y))
        sites[2].add((j, x, y))
        sites[3].add((j, x, image(t, y, zero)))
    counts = list(map(len, sites))
    # The last layout uses the same t in i+t and v+t. Its label
    # pairs fill a diagonal band of width size-1 on either side.
    pairs = (2 * size - 1)**2 - size * (size - 1)
    assert counts == [size**3, (2 * size - 1) * size**2,
                      (2 * size - 1) * size**2, pairs * size]
    assert sum(counts) <= 9 * size**3
    print("adverse rows and sites", size**4, counts)


def floors():
    # Work in binary exponents, never constructing Q, the tape or a table.
    cases = 0
    for m in (2**16, 2**18, 2**20):
        for q in (1 << m, 3 << (m - 1), (2 << m) - 1):
            g_log = (m.bit_length() - 1) // 8
            f, h = 19 * m // 20, 5 * q // (2 * m)
            b = isqrt((q * q - 1) // m).bit_length()
            p = 64 << b
            assert m << (2*b-2) < q*q <= m << (2*b)
            assert p <= q
            v_log = 9*q // 16
            k_log = q - 12 - 2 * g_log  # A = 4096
            assert 2*h <= 1 << m and 5*q <= k_log + 2*m*h <= 6*q
            assert 2*(512*p).bit_length() <= b-1 + v_log
            assert (8*q*h).bit_length() + b-1 + v_log < q
            assert 2*v_log - q > 12*(m+1) + 26  # (7)
            upper_log = v_log + (p+1).bit_length()
            good = h - h//32
            assert 6*(q + 3*h + 2*upper_log) + q <= 6*good*f
            assert 2*f*h <= 5*q
            assert 20*(m-f) >= m and 40*(m-f-2*(f+1).bit_length()-2) >= m
            cases += 1
    print("integer parameter cases", cases)


if __name__ == "__main__":
    independence()
    routes()
    protected_read()
    adverse()
    floors()
