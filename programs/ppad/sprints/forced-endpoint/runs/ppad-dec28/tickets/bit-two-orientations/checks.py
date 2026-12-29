"""Small finite controls for the ordinary orientation certificates."""

from itertools import combinations, product
from math import comb, log2


def mobius(values, prime):
    a = list(values)
    step = 1
    while step < len(a):
        for i in range(len(a)):
            if i & step:
                a[i] = (a[i] - a[i ^ step]) % prime
        step *= 2
    return a


def nonzero(values):
    return sum(x != 0 for x in values)


def corner():
    tested = tight = 0
    for prime, n in [(2, 4), (3, 3), (5, 2)]:
        for vals in product(range(prime), repeat=2**n):
            if not vals[0]:
                continue
            prod = nonzero(vals) * nonzero(mobius(vals, prime))
            assert prod >= 2**n
            tested += 1
            tight += prod == 2**n
    # Without the corner hypothesis, a single high monomial may suffice.
    point = [0] * 15 + [1]
    assert nonzero(mobius(point, 3)) * nonzero(point) == 1
    print("corner functions", tested, "tight", tight)


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length() - 1
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def inverse(rows):
    n = len(rows)
    a = [x | (1 << (n + i)) for i, x in enumerate(rows)]
    for k in range(n):
        j = next((j for j in range(k, n) if (a[j] >> k) & 1), None)
        if j is None:
            return None
        a[k], a[j] = a[j], a[k]
        for i in range(n):
            if i != k and (a[i] >> k) & 1:
                a[i] ^= a[k]
    return [x >> n for x in a]


def image(rows, x):
    return sum(((x & r).bit_count() & 1) << i for i, r in enumerate(rows))


def layouts():
    matrices = projections = traps = 0
    # Two slots of two bits, all linear layouts and all transformed samples.
    for a in product(range(1, 16), repeat=4):
        b = inverse(a)
        if b is None:
            continue
        matrices += 1
        assert all(image(b, image(a, x)) == x for x in range(16))
        for slot in (0, 2):
            mask = 3 << slot
            good = []
            for j, k in combinations(range(4), 2):
                cols = (1 << j) + (1 << k)
                forward = rank((a[j] & mask, a[k] & mask)) == 2
                backward = rank((b[slot] & cols, b[slot + 1] & cols)) == 2
                traps += forward and not backward
                if forward and backward:
                    good.append(cols)
            assert good
            cols = good[0]
            # For each possible transformed sample freeze its ones.
            for y in range(16):
                zero = 15 ^ y
                lower = (zero & cols).bit_count()
                dim = rank((b[slot] & zero, b[slot + 1] & zero))
                assert dim >= lower
                projections += 1
    assert matrices == 20160 and traps
    print("linear layouts", matrices, "projections", projections, "one-minor traps", traps)


def field_mul(a, b):
    # Polynomial basis modulo X^6 + X + 1.
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & 64:
            a ^= 67
        b >>= 1
    return result


def sample():
    # Scaled example only. Test every linear form on the resulting list.
    assert all(len({field_mul(a, b) for b in range(64)}) == 64 for a in range(1, 64))
    bits = 8
    out = []
    for u, v in product(range(64), repeat=2):
        val = v
        x = 0
        for i in range(bits):
            x |= (val & 1) << i
            val = field_mul(val, u)
        out.append(x)
    totals = [sum((-1) ** ((y & x).bit_count()) for x in out) for y in range(1, 2**bits)]
    assert max(map(abs, totals)) * 64 <= (bits - 1) * len(out)
    print("sample parities", len(totals), "largest absolute sign sum", max(map(abs, totals)),
          "out of", len(out))


def edges(n, t, exceptional):
    size = 2**n
    good = [x for x in range(size) if x not in exceptional]
    expected = {sum(z << (n * i) for i, z in enumerate(reversed(w)))
                for w in product(good, repeat=t)}
    names = [0] + sorted(expected)
    assert len(names) % 2 == 0
    pred, succ = list(range(size**t)), list(range(size**t))
    for x, y in zip(names[::2], names[1::2]):
        succ[x], pred[y] = y, x
    assert pred[0] == 0 and succ[0] and pred[succ[0]] == 0
    failures = {x for x in range(size**t)
                if pred[succ[x]] != x or (x and succ[pred[x]] != x)}
    endpoints = {x for x in range(1, size**t)
                 if (pred[succ[x]] == x) != (succ[pred[x]] == x)}
    assert failures == endpoints == expected
    return sorted(expected)


def graphs_and_profiles():
    graphs = answers = tests = bad = mixed = 0
    for n in range(1, 5):
        for count in range(1, min(5, 2**n), 2):
            for rest in combinations(range(1, 2**n), count - 1):
                for t in range(1, 4):
                    w = edges(n, t, {0, *rest})
                    graphs += 1
                    answers += len(w)
    # A toy majority with one exceptional first-slot name.
    # With n=2, t=2, the first slot is zero, the second is uniform.
    w = edges(2, 2, {0})
    profiles = set()
    for table in product((0, 1), repeat=16):
        values = {table[i] for i in w}
        a = table[w[0]]
        b = int(sum(table[:4]) > 2)
        profiles.add((a, b))
        assert a in values
        if b not in values:
            assert sum(v == b for v in table[:4]) >= 2
            bad += 1
        tests += 1
        mixed += len(values) == 2
    assert len(profiles) == 4 and bad > 0
    print("ranked products", graphs, "answers", answers, "tables", tests, "mixed", mixed,
          "false majority labels", bad)


def budgets():
    total = 0
    for n in (256, 512, 1024, 4096, 16384):
        for t in list(range(1, 65)) + [2**j for j in range(7, 201, 7)]:
            d = 8 * ((8*t - 1).bit_length())
            if 8*d > n:
                continue
            # Compare exact rational tail bounds by cross multiplication.
            assert 4**d * (8*t)**2 <= 5**d
            assert 4/n + 4/128 + 2*(t-1)/(8*t)**2 < 1/2
            assert 4 * (n//4) == n
            total += 1
    for e in (1, 2, 5, 11):
        # Work on exact powers of two to avoid manufacturing giant payloads.
        log_m = 16 * (e + 4)
        n = (log_m + 1)**2
        assert n >= 64 * (log_m + 3)
        assert n/4 - (e+1)*log_m - log2((256*n)**2+1) > e * log_m
    print("tail bounds", total, "padding exponents", 4)


def extra_layouts():
    estimates = 0
    for beta, n, t in product(range(5), (2**14, 2**18, 2**24), (1, 2, 16, 512)):
        d = 8 * ((8*t*n**(beta+2) - 1).bit_length())
        if 8*d > n:
            continue
        r = n.bit_length() - 1
        assert (4**d) * (8*t*n**(beta+2))**2 <= 5**d
        assert r * (1 << r) < 16 * n**(beta + 4)
        estimates += 1
    masks = points = 0
    for n in range(1, 5):
        all_ones = (1 << n) - 1
        for size in range(1, min(5, 2**n), 2):
            for tail in combinations(range(1, 2**n), size - 1):
                z = (0, *tail)
                masks += 1
                for x in range(2**n):
                    u = x ^ all_ones
                    # One monomial per exceptional point in a single layout.
                    combined = sum(((x & i) == i and (u & (all_ones ^ i)) == (all_ones ^ i))
                                   for i in z)
                    shifted = sum((x ^ (all_ones ^ i)) == all_ones for i in z)
                    assert combined == shifted == int(x in z)
                    points += 1
    print("layout estimates", estimates, "auxiliary masks", masks, "values", points)


def layer_and_copy():
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        n = (1 << (4*p).bit_length()) - 1
        assert comb(n, p) % 2 == 1
        counts = [comb(2*p-1-d, p-d) % p for d in range(p+1)]
        assert counts[0] and counts[-1] == 1 and not any(counts[1:-1])
        assert comb(n, p) >= (2**p) * comb(2*p-1, p)
    # The parity example is genuinely mixed. A non-source reverse failure
    # and a forward failure with opposite low bits must both occur.
    s, pred = list(range(8)), list(range(8))
    for x, y in ((0, 1), (2, 3)):
        s[x], pred[y] = y, x
    w = {x for x in range(8) if pred[s[x]] != x or (x and s[pred[x]] != x)}
    assert w == {1, 2, 3} and {x & 1 for x in w} == {0, 1}
    for k in range(1, 11):
        for x in range(1 << k):
            for i in range(k):
                assert (x.bit_count() ^ (x ^ (1 << i)).bit_count()) & 1
    print("layer primes", 8, "mixed frame", sorted(w), "payload lengths", 10)


if __name__ == "__main__":
    corner()
    layouts()
    sample()
    graphs_and_profiles()
    budgets()
    extra_layouts()
    layer_and_copy()
