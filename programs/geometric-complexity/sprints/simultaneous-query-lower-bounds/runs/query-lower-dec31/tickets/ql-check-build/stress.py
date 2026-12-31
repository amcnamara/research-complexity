"""Independent exact checks of the full-grid interface. No parent code imported.

Small dimensions exercise the signed tensor, a nonorthogonal minor, repeated
addresses and padding. The asymptotic size check is separate.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import comb, isqrt, prod


# Local variables in the arrays printed in grid.md. Each row is a product.
TERMS = (
    ("ab", "hf", "j"),
    ("ac", "i", "j-l"),
    ("ad", "h-g", "k"),
    ("ae", "ig", "kl"),
    ("-a", "hi", "jk"),
)
LEFT = ("abc", " de")
RIGHT = ("fg", "h ", "i ")
LAST = ("jk", "lo")


def factor(word):
    return {a: -1 if "-" + a in word else 1 for a in word if a != "-"}


FACTORS = tuple(tuple(map(factor, term)) for term in TERMS)


def local():
    actual = Counter()
    for left, right, last in FACTORS:
        for a, b, c in product(left, right, last):
            actual[a + b + c] += left[a] * right[b] * last[c]
    for r, s, k in product(range(2), range(3), range(2)):
        triple = LEFT[r][s] + RIGHT[s][k] + LAST[k][r]
        if " " not in triple:
            actual[triple] -= 1
    errors = {abc: val for abc, val in actual.items() if val}
    assert errors == dict(bfj=1, cil=-1, dgk=-1, eil=1, egk=1, egl=1)
    for a, b, c in errors:
        weight = 2 * ((b in RIGHT[0]) - (a == "a")) + (c in LAST[1]) - (b == "g")
        assert weight > 0


def stage():
    """Three factors, two middle 1s and one digit 2 (indices zero-based).

    p for the all-first row is (1,0), for every single flip (1,1),
    and zero for multiple flips. The q vectors are pairwise bases.
    """
    q = ((1, 0), (0, 1), (1, 1))
    middle = [(pos, letter) for pos in range(3) for letter in (1, 2)]
    for path in product(range(5), repeat=3):
        if path.count(4) > 2:
            continue

        def entry(which, letters):
            return prod(FACTORS[p][which].get(a, 0) for p, a in zip(path, letters, strict=True))

        data, output = {}, {}
        for k, (pos, letter) in enumerate(middle):
            sigma = [letter if i == pos else 0 for i in range(3)]
            a = entry(0, (LEFT[0][s] for s in sigma))
            b = entry(0, (LEFT[i == pos][s] for i, s in enumerate(sigma)))
            data[0, k], data[1, k] = a, b - a
            i, j = (t for t in range(3) if t != pos)
            det = q[i][0] * q[j][1] - q[i][1] * q[j][0]
            assert abs(det) == 1
            weights = {i: (q[j][1] - 2 * q[j][0]) // det, j: (2 * q[i][0] - q[i][1]) // det}
            output[k] = sum(
                weights[t] * entry(1, (RIGHT[s][idx == t] for idx, s in enumerate(sigma)))
                for t in (i, j)
            )

        # Each path's third form acts on the signed binary digit matrix.
        addr = Counter()
        for t, pos in product(range(3), (-1, 0, 1, 2)):
            coeff = entry(2, (LAST[idx == t][idx == pos] for idx in range(3)))
            for bit in range(2):
                addr[bit, 0] += coeff * q[t][bit]
                if pos >= 0:
                    addr[bit, 1] += coeff * q[t][bit]
        yield (
            tuple((r, k, d) for (r, k), d in data.items() if d),
            tuple((e, v) for e, v in output.items() if v),
            tuple((b, r, d) for (b, r), d in addr.items() if d),
        )


def address(form, pair):
    assert all(abs(a) < 4 for a in pair)
    return sum(d * (-1 if pair[r] < 0 else 1) * ((abs(pair[r]) >> b) & 1) for b, r, d in form)


def validate_stage(paths):
    assert len(paths) == 124
    for pair in product(range(-3, 4), repeat=2):
        actual = Counter()
        for data, out, form in paths:
            y = address(form, pair)
            assert abs(y) <= 32
            for r, k, d in data:
                for e, v in out:
                    actual[r, k, e] += y * d * v
        for r, k, e in product(range(2), range(6), range(6)):
            assert actual[r, k, e] == pair[r] * (k == e)
    print("Local errors weighted. Pruned stage: 124 paths, 49 inputs, 3528 coefficients.")


# Four input signs, three outputs. r=2, c=8. The three columns share
# a contributing h, and the inverse of the minor is not its transpose.
def dot(a, b):
    return (a & b).bit_count() % 2


def shift(i, mask):
    p, q = divmod(i, 2)
    return mask << (8 * p) | mask << (16 + 8 * q)


def split(g):
    return tuple((g >> (8 * i)) & 255 for i in range(4))


@cache
def tag(g):
    x, y = split(g)[:2], split(g)[2:]
    return sum(
        (sum(dot(x[p], 1 << b) * (y[q] >> (b + 1)).bit_count() for b in range(8)) % 2)
        << (2 * p + q)
        for p, q in product(range(2), repeat=2)
    )


@cache
def gradient(byte):
    # Prefix and suffix parities for the two sides of the strict triangle.
    return (
        sum(dot(byte, (1 << b) - 1) << b for b in range(8)),
        sum(dot(byte, 255 ^ ((1 << (b + 1)) - 1)) << b for b in range(8)),
    )


def lookup(h, z):
    g = split(h)
    y = 0
    for p, q in product(range(2), repeat=2):
        if z & (1 << (2 * p + q)):
            y ^= gradient(g[p])[0] << (16 + 8 * q)
            y ^= gradient(g[2 + q])[1] << (8 * p)
    return y


def bank():
    rows = [(a << 16) | (b << 24) for a, b in ((7, 15), (11, 15), (31, 11))]
    cols = [0, shift(0, 3) ^ shift(1, 5), shift(0, 3) ^ shift(2, 6)]
    inverse2 = ((0, 1, 1), (1, 0, -1), (1, -1, 0))
    for j, s in product(range(3), repeat=2):
        assert sum(inverse2[j][w] * (-1) ** dot(rows[w], cols[s]) for w in range(3)) == 2 * (j == s)

    slots = defaultdict(list)
    for i, s, mask in product(range(4), range(3), range(256)):
        if mask.bit_count() in (2, 6):
            t = shift(i, mask)
            assert tag(t) == 1 << i
            # 8 times the interpolation weights at nodes 1 and 3.
            slots[cols[s] ^ t].append((i, s, t, -3 if mask.bit_count() == 2 else 1))
    assert len(slots[shift(0, 3)]) >= 3

    # Construct all reachable nontrivial labelled forms before seeing a request.
    forms, decoders = {}, []
    for z in range(16):
        decoder = {}
        for h, entries in slots.items():
            y = lookup(h, z)
            label = (h, y)
            forms[label] = tuple((i, s, d * (-1) ** dot(y, t)) for i, s, t, d in entries)
            decoder[label] = tuple(
                (-1) ** dot(z, tag(h) ^ tag(cols[j]))
                * sum(inverse2[j][w] * (-1) ** dot(rows[w], h) for w in range(3))
                for j in range(3)
            )
        decoders.append(decoder)
    print("Inner nonzero slots", len(slots), "reachable labels", len(forms))
    return forms, decoders


def check_requests(paths, forms, decoders):
    # Each z selects a single y for every retained h. Merge labels across
    # *all* calls before decoding. Scale is 8 (weights) * 2 (minor) * 2 (bits).
    @cache
    def decode(values, omit=False):
        assert all(-64 < v < 64 for v in values)
        calls = [] if omit else [(0, -1)]  # 1 + 2 + ... + 32 - 64
        for b in range(7):
            z = sum((1 - ((v % 128 >> b) & 1)) << i for i, v in enumerate(values))
            calls.append((z, 1 << b if b < 6 else -64))
        merged = {}
        for word, weight in calls:
            for label, row in decoders[word].items():
                coeff = merged.setdefault(label, [0, 0, 0])
                for j in range(3):
                    coeff[j] += weight * row[j]
        assert len(merged) <= 8 * len(decoders[0])
        actual = Counter()
        for label, out in merged.items():
            for i, s, d in forms[label]:
                for j in range(3):
                    actual[i, s, j] += out[j] * d
        if not omit:
            for i, s, j in product(range(4), range(3), range(3)):
                assert actual[i, s, j] == 32 * values[i] * (s == j)
        return len(merged), tuple((i, s, j, a) for (i, s, j), a in actual.items() if a)

    # Fixed two-row stage before the pruned product. Its two signed
    # addresses are b0+b1 and b0-2*b1. Inverse numerators have scale 3.
    u = 19
    bits = (u**4 - 1).bit_length()
    bank_paths = [
        (b, z, d, path)
        for b in range(bits)
        for z, d in ((1, (2, 1)), (-2, (1, -1)))
        for path in paths
    ]
    upper = u**4 - 1
    tests = [
        (
            0,
            upper,
            1,
            2,
            3,
            4,
            7,
            8,
            15,
            16,
            255,
            256,
            1023,
            1024,
            32767,
            32768,
            65535,
            65536,
            upper - 1,
        ),
        (upper,) * u,
        (0,) * (u - 1) + (upper,),
    ]
    assert len(bank_paths) == 4216 and len(tests[0]) == u
    for a in tests:
        actual, seen = Counter(), set()
        size = 0
        for start in range(0, u, 16):
            x = a[start : start + 16] + (0,) * max(0, start + 16 - u)
            for b, z, d, (data, out, form) in bank_paths:
                low = [(v >> b) & 1 for v in x]
                vector = [low[i] + z * low[8 + i] for i in range(8)]
                values = tuple(address(form, (vector[i], vector[4 + i])) for i in range(4))
                seen.update(values)
                count, answer = decode(values)
                for left in range(0, u, 18):
                    # Labels of distinct tiles and paths are disjoint. The
                    # union is charged once before any output is considered.
                    size += count
                    for i, s, j, coeff in answer:
                        for r, k, scale in data:
                            col = left + 3 * k + s
                            if col >= u:
                                continue
                            for e, v in out:
                                target = left + 3 * e + j
                                if target >= u:
                                    continue
                                for p in range(2):
                                    row = start + 8 * p + 4 * r + i
                                    if row < u:
                                        actual[row, col, target] += (coeff * scale * v * d[p]) << b
        assert size <= 4 * len(bank_paths) * 8 * len(decoders[0])
        for r, k, e in product(range(u), repeat=3):
            assert actual[r, k, e] == 96 * a[r] * (k == e)
        print("Units", u**3, "signed range", (min(seen), max(seen)), "union", size)
        if a == tests[0]:
            assert min(seen) < 0 < max(seen)
            # Mutant: omit the shared all-positive correction. In units of
            # the decoded address the error is +1/2 on every row.
            _, terms = decode((0, 0, 0, 0), omit=True)
            assert len(terms) == 12 and all(s == j and v == 16 for _, s, j, v in terms)
            print("Without positive reference: 12 incorrect coefficients at zero.")


def boundary_tests():
    # Choose the least u with u^4 > 2^(t0-1). No floating point logs.
    for k, offset in product((16, 17, 18, 20), (-1, 0, 1)):
        t0 = (1 << k) + offset
        u = isqrt(isqrt(1 << (t0 - 1))) + 1
        assert (u**4 - 1).bit_length() == t0
        t, R, K, N, levels = t0, 1, 1, 1, 0
        while t >= 65536:
            d, w = (2 * t - 1).bit_length(), t // 64
            M = w + 2 * d
            rt = (1 << w) - 2 * M - 2
            assert 16 * d < w and M * 32 <= t and rt > 0
            assert (t * rt << M) < (1 << (t // 2))
            assert comb(2 * d, d) >= 2 * t
            R *= rt
            K *= comb(M, w) << w
            N *= sum(comb(M, p) << (2 * (M - p)) for p in range(2 * d + 1))
            levels += 1
            t //= 2
        assert 2 * N <= 3 * R * K
        assert R**32 <= 1 << t0 and K**8 <= 1 << t0
        # Enclose log2 u between floor_log and floor_log+1 and test every possible floor n.
        floor_log = u.bit_length() - 1
        lo = floor_log // (512 * floor_log.bit_length())
        hi = (floor_log + 1) // (512 * (floor_log.bit_length() - 1))
        assert 2 <= lo <= hi
        for n in range(lo, hi + 1):
            c = 32 * (2 * n - 1).bit_length()
            D = 1 << (2 * n * c)
            m = n * n
            assert D**4 <= u and R * m <= u and K * D <= u
            # The smallest permitted j maximizes the number of tiles.
            copies = (-(-u // (R * m))) * (-(-u // (K * (D // 2)))) * N
            assert copies * D**2 < u**3
            assert copies * (t + 2) * D * m <= 12 * (t + 2) * u**2
        print("Input bits", t0, "depth", levels, "terminal bits", t, "n interval", (lo, hi))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to keep checks enabled.")
    local()
    paths = tuple(stage())
    validate_stage(paths)
    check_requests(paths, *bank())
    boundary_tests()
