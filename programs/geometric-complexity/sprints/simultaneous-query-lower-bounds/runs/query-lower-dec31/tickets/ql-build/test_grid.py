"""Exact tests at a toy scale for (9) and separately at large sizes for (7) and (8)."""
from functools import cache
from itertools import product
from math import comb
from test_signs import alpha, character, tag

# The four-row Walsh minor from the c=4 sign test, with m=j=4.
FOUR = range(4)
ROWS = [(y << 8) | (z << 12) for y, z in product((3, 5), repeat=2)]
COLS = [(1 ^ i) | ((1 ^ j) << 4) | (i << 9) | (j << 13)
        for i, j in product(range(2), repeat=2)]


def terms():
    assert alpha(1)[1] * 2 == -1
    for i, s, a in product(FOUR, FOUR, range(16)):
        if a.bit_count() == 2:
            p, q = divmod(i, 2)
            t = (a << (4*p)) | (a << (8 + 4*q))
            yield i, s, t, COLS[s] ^ t


@cache
def signed_units(z):
    # Coefficients on the sixteen data units of (5). Unlisted slots contain
    # only zero forms for this minor. Work with 8 times the decoded answer.
    lookup = {}
    for i, s, t, h in terms():
        y = sum((character(z, tag(h, 4) ^ tag(h ^ (1 << b), 4)) < 0) << b
                for b in range(16))  # the tag of every coordinate vector is zero
        lookup.setdefault((h, y), []).append((i, s, -character(y, t)))
    assert len(lookup) == len({h for h, _ in lookup})
    out = {}
    for (h, y), form in lookup.items():
        for e in FOUR:
            factor = (character(z, tag(COLS[e], 4) ^ tag(h, 4)) *
                      sum(character(w, COLS[e] ^ h) for w in ROWS))
            for i, s, numerator in form:
                key = (i, s, e)
                out[key] = out.get(key, 0) + factor * numerator
    return lookup.keys(), {key: val for key, val in out.items() if val}


@cache
def integer_units(y):
    # f=3. All binary responses use the same all-positive word.
    assert min(y) > -8 and max(y) < 8
    calls = []
    for b in range(4):
        bits = [(v >> b) & 1 for v in y]
        z = sum((1 - bit) << i for i, bit in enumerate(bits))
        calls.append((z, 2**b if b != 3 else -8))
    calls.append((0, sum(weight for _, weight in calls)))
    total = {}
    labels = set()
    for z, weight in calls:
        keys, outputs = signed_units(z)
        labels.update(keys)
        for key, val in outputs.items():
            total[key] = total.get(key, 0) + weight * val
    assert len(labels) <= 5 * 96  # the used part after removing zero forms
    return {key: val for key, val in total.items() if val}, len(labels)


def example():
    # u=8. Two outer rows, two outer columns. The entire grid alphabet fits in
    # six base-four digits. A toy signed stage mixes rows and columns separately.
    # This stage tests the interface, without claiming the asymptotic space cap.
    H = ((1, 1), (1, -1))
    queries = [(0,)*8, (4095,)*8, (0, 4095, 63, 64, 4095, 0, 64, 63)]
    queries += [tuple((i == p) * v for i in range(8)) for p in range(8)
                for v in (1, 3, 4, 1024, 4095)]
    queries += [tuple((r * 337 + i * 1297) % 4096 for i in range(8)) for r in range(13)]
    seen = set()
    big = 0
    for x in queries:
        result = {}
        count = 0
        for b, p, q in product(range(6), range(2), range(2)):
            # Address is a signed combination of the two row digits.
            y = tuple(sum(H[p][r] * ((x[4*r+i] >> (2*b)) & 3) for r in range(2))
                      for i in FOUR)
            seen.update(y)
            decoded, size = integer_units(y)
            count += size
            for (i, s, f), val in decoded.items():
                for r, k, e in product(range(2), repeat=3):
                    # D_l(r,k) = H[p,r] H[q,k], v_l(e) = 4^b H[q,e]/4.
                    key = (4*r+i, 4*k+s, 4*e+f)
                    coef = H[p][r] * H[q][k] * 4**b * H[q][e]
                    result[key] = result.get(key, 0) + coef * val
        big = max(count, big)
        for r, k, e in product(range(8), repeat=3):
            # Scale is 8 for the Walsh inverse and alpha, 2 for averaging
            # the signs into bits and 4 for the toy outer decoder.
            assert result.get((r, k, e), 0) == 64 * x[r] * (k == e)
    assert min(seen) == -3 and max(seen) == 6
    print("toy inputs, unit coefficients, largest union after deleting zeros",
          len(queries), 512 * len(queries), big)


def sizes(power):
    # u = 2^lambda, lambda = 2^power. Use D/2 instead of the actual j in
    # upper bounds on tile count. No dictionary is instantiated at these sizes.
    lam = 1 << power
    u = 1 << lam
    n = lam // (512 * power)
    c = 32 * (2*n-1).bit_length()
    m = n*n
    D = 1 << (2*n*c)
    assert n >= 2 and D**4 <= u
    R, K, N, t, depth = 1, 1, 1, 4*lam, 0
    while t >= 65536:
        d, w = (2*t-1).bit_length(), t // 64
        M = w + 2*d
        rows = (1 << w) - 2*M - 2
        assert 0 < rows and (t * rows << M) < (1 << (t//2))
        assert comb(2*d, d) >= 2*t and 16*d < w
        R *= rows
        K *= comb(M, w) << w
        N *= sum(comb(M, p) << (2*(M-p)) for p in range(2*d+1))
        t //= 2
        depth += 1
    assert R**8 <= u and K*K <= u and R*K <= N <= 2*R*K
    assert R*m <= u and K*D <= u
    copies = (-(-u // (R*m))) * (-(-u // (K*(D//2)))) * N
    assert copies * D**2 < u**3
    cost = copies * (t+2) * D
    assert cost*m <= 16*(t+2)*u**2
    print("power, n, depth, storage slack in bits, floor of 10^4 * cost * m / ((f+2) u^2)",
          power, n, depth, 3*lam - (copies*D**2).bit_length(), 10000*copies*D*m // u**2)


if __name__ == "__main__":
    example()
    for k in (14, 15, 16, 18, 20):
        sizes(k)
