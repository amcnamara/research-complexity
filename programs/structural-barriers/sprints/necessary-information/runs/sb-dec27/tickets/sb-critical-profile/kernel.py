"""Integer tests of both tails, exact identities and the parameter losses."""

from itertools import product
from math import isqrt
from pathlib import Path
from runpy import run_path


def matrices(n, h, d, base):
    # theta = 1/base. Every translation-invariant row is indexed by x XOR y.
    q = 1 << n
    den = q * base**n

    def chi(j, y):
        return (-1)**((j & y).bit_count())

    def transform(f):
        return [sum(chi(j, y)*v for y, v in enumerate(f)) for j in range(q)]

    full = [q*base**(n-i.bit_count()) for i in range(q)]
    eig = [(base+1)**(n-j.bit_count())*(base-1)**j.bit_count() for j in range(q)]
    assert transform(full) == [q*e for e in eig]
    high = [e if j.bit_count() > h else 0 for j, e in enumerate(eig)]
    projected = transform(high)
    tail = [v if i.bit_count() > d else 0 for i, v in enumerate(full)]
    local = [x-y for x, y in zip(full, tail)]
    estimate = [x-y for x, y in zip(projected, tail)]
    assert q*sum(x*x for x in high) == sum(x*x for x in projected)
    assert sum(x*x for x in estimate) <= 2*sum(
        x*x+y*y for x, y in zip(projected, tail))
    for row in (local, estimate, projected, tail):
        assert all(row[i] == row[(1 << i.bit_count())-1] for i in range(q))
    return den, local, estimate, projected


def adverse():
    # g is the tensor fourth power of 1_{00} - 1_{11}. Its minimum
    # character degree is 4, and its support has minimum distance 2.
    den, local, corrected, projected = matrices(8, 3, 1, 2)
    g = {sum(3 << (2*i) for i in range(4) if (j >> i) & 1):
         (-1)**j.bit_count() for j in range(16)}
    assert all(sum((-1)**(x & j).bit_count()*v for x, v in g.items()) == 0
               for j in range(256) if j.bit_count() <= 3)
    for x, sign in g.items():
        def evaluate(row):
            return sign*sum(row[x ^ y]*v for y, v in g.items())
        assert evaluate(local) == evaluate(corrected) == den
        assert evaluate(projected)*256 == den*81
        assert 2*evaluate(projected) < den
    print("without subtraction, threshold errors on isolated support", len(g))


def moments(weights):
    # Every affine form on the low cube, with both choices of constant.
    # At rate 1/2 this gives pairwise independent inclusion indicators.
    q = len(weights)
    actual = sum(weights)
    estimates = []
    for mask in range(q):
        selected = sum(z for y, z in enumerate(weights) if (y & mask).bit_count() % 2)
        estimates.extend((2*selected, 2*(actual-selected)))
    assert sum(estimates) == 2*q*actual
    assert sum((z-actual)**2 for z in estimates) == 2*q*sum(z*z for z in weights)


def signed():
    source = Path(__file__).resolve().parents[1]/"sb-scrambled-rows"/"words.py"
    parent = run_path(str(source))
    a, n, q, w = (parent[key] for key in ("a", "n", "q", "w"))
    bit = parent["bit"]
    tables = tuple(parent["rows"](side, 22) for side in (0, 1))
    assert a == 8 and n == 7 and w == 64
    parent["profile"](*tables, 22)
    # One additional test bit, one data coordinate and the distance
    # polynomial each use at most one low digit besides parity. Thus
    # every signed component has character degree at least n-3.
    den, local, corrected, projected = matrices(n, n-4, 2, 8)
    sampled = [y for y in range(q) if parent["sampled"](y)]
    assert len(sampled)*4 == q*3
    components = differences = errors = recovered = 0
    literal = {}
    dense_exceptions = dense_errors = 0
    records = {}
    for x, side in product(range(q), range(2)):
        endpoint = tables[side][x]
        mask = 1 | (1 << (1+x % (w-1)))
        sign = 2*side-1
        keep = keep_dense = True
        for j in range(w):
            def value(y, pair):
                return (1-(x ^ y).bit_count())*sum(
                    (2*i-1)*bit(v, j) for i, v in enumerate(pair)
                    if (v ^ endpoint) & mask == 0)
            g = [value(y, (tables[0][y], tables[1][y])) for y in range(q)]
            lhs, rhs, uncorrected = (sum(row[x ^ y]*v for y, v in enumerate(g))
                                     for row in (local, corrected, projected))
            assert lhs == rhs
            assert int(2*sign*lhs > den) == bit(endpoint, j)
            differences += lhs != uncorrected
            if x < 8 and j == 0:
                moments([corrected[x ^ y]*v for y, v in enumerate(g)])
            # A second deterministic control keeps all but one row.
            alt = q*(rhs-corrected[x]*g[0])
            keep_dense &= 8*abs(alt-(q-1)*rhs) <= (q-1)*den
            dense_errors += int(2*sign*alt > (q-1)*den) != bit(endpoint, j)
            sampled4 = 4*sum(corrected[x ^ y]*g[y] for y in sampled)
            # The construction marks an entire word on one excessive error.
            keep &= 8*abs(sampled4-3*rhs) <= 3*den
            errors += int(2*sign*sampled4 > 3*den) != bit(endpoint, j)
            components += 1
        dense_exceptions += int(not keep_dense)
        if not keep:
            literal[x, side] = endpoint
        else:
            records[x, side] = (mask, mask & endpoint)
    sample = {y: (tables[0][y], tables[1][y]) for y in sampled}
    assert records and differences
    for (x, side), (mask, pattern) in records.items():
        out = 0
        for j in range(w):
            accumulator = 0
            for y, pair in sample.items():
                v = sum((2*i-1)*bit(row, j) for i, row in enumerate(pair)
                        if row & mask == pattern)
                accumulator += corrected[x ^ y]*(1-(x ^ y).bit_count())*v
            out |= int(8*(2*side-1)*accumulator > 3*den) << j
        assert out == tables[side][x]
        recovered += w
    assert recovered + len(literal)*w == components
    print("signed sums, different uncorrected sums, sample errors before exceptions",
          components, differences, errors)
    print("sampled pairs, literal words, bits from sample", len(sample), len(literal), recovered)
    print("all but one row, literal words, errors before exceptions",
          q-1, dense_exceptions, dense_errors)


def losses(e):
    # Exact critical Delta for e an even square. Use log base 2 instead
    # of ln to round up, theta = 512 Delta/a and d = 8 a theta^2.
    a = 1 << e
    delta = isqrt(a*e)
    assert delta**2 == a*e
    k, b = a//2-delta, 40*e
    n = a-b
    numerator = 512*delta
    s = 32
    d = 8*512**2*e
    t = 100*d*e
    h = k-b-t-s-2
    assert 0 < h < n and 2*numerator < a
    assert 8*a*(n-2*(h+1)) <= n*numerator
    assert a*8*(151+s)*e <= numerator**2
    assert (2*numerator)**(s+1)*a**10 <= a**(s+1)
    assert (s+4)*e+3 < 2*a
    assert 2*((2*e+1)*t+20*e) < a*a
    assert t//3 > 1+d*(e+1)  # (3/4)^3 < 1/2
    assert 5**3 < 2*4**3  # (5/4)^3 < 2
    assert 2*e+(100*e+2)//3 < 50*e
    R = d*e*e
    g = ((a//(R*e)).bit_length()-1)//3
    assert (1 << (3*g))*R*e <= a < (1 << (3*g+3))*R*e
    # Separately, the lower construction uses b = 3e and r = e.
    p = a-3*e+e
    assert (p-2*k)**2 * a >= 3*delta**2*p
    print("log2 a, radius, floor log2 of unrounded grouping scale", e, d, g)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for exponent in (100, 144, 196, 256, 400, 1600, 4096):
        losses(exponent)
    adverse()
    signed()
