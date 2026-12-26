"""Pointwise tests on internal random inputs. Run with assertions enabled."""
from functools import cache


def patches(p):
    # A linear extension on the prefix, recorded as changes to numeric order.
    if p % 2:
        return {}
    i = p - 1 if p % 4 == 0 else p + 1
    return {i: i + 1, i + 1: i}


def placements():
    count = 0
    for p in range(1, 1022):
        change = patches(p)
        u, v = change.get(p, p), change.get(p + 1, p + 1)
        assert u & v not in (u, v)
        for i in change:
            assert i & change[i] not in (i, change[i])
            assert change[change[i]] == i and abs(change[i] - i) == 1
        count += 1
    return count


# Two data coordinates and one ignored coordinate. Evaluate the positive
# predicate separately, including all invalid encodings.
M = 64
mask = (1 << M) - 1
J = sum(1 << z for z in range(M) if any(z >> i & 3 == 3 for i in (0, 2, 4)))
D = M - J.bit_count()
assert D == 27


def correction(f, x):
    result = J
    for z in range(M):
        rails = [z >> i & 3 for i in (0, 2, 4)]
        y = sum((a >> 1) << i for i, a in enumerate(rails[:2]))
        if all(rails) and f >> y & 1 and all(
                a & 1 or x >> i & 1 for i, a in enumerate(rails[:2])):
            result |= 1 << z
    assert (result ^ J).bit_count() >= 2 if f >> x & 1 else result == J
    return result


def test(W, b):
    G = 1 << (32 * W - 1).bit_length()
    H = G * M
    full = (1 << H) - 1
    den = 2 * W
    steps = [1 << i for i in range(H.bit_length() - 1)]
    edges = [(s, full // (1 + (1 << s))) for s in steps]

    def ge(index):
        return full ^ ((1 << max(0, min(H, index))) - 1)

    @cache
    def positive(bits):
        for shift, low in edges:
            assert not (((bits & low) << shift) & ~bits)
        return bits

    @cache
    def principal(prefix, suffixes):
        return sum(suffixes << (i * M) for i in range(G) if i & prefix == prefix)

    @cache
    def odd(a, witness):
        if a < 0 or a > den:
            return full if a < 0 else 0
        if a == 0:
            return positive(ge(M - D))
        if a == den:
            return positive(witness << (H - M))
        L = (a * H + den - 1) // den
        p, r = divmod(L - D, M)
        assert 1 <= p <= G - 3
        order = patches(p)
        u, v = order.get(p, p), order.get(p + 1, p + 1)
        result = ge((p + 2) * M)
        for i, j in order.items():
            if (i >= p + 2) != (j >= p + 2):
                result ^= mask << (j * M)
        result |= witness << (M * u)
        result |= (mask >> r << r) << (M * v)
        w = order.get(p + 2, p + 2)
        wiring = (ge((p + 3) * M) | principal(w, mask) |
                  principal(u, witness) | principal(v, mask >> r << r))
        assert wiring == result
        assert result.bit_count() == H - L + witness.bit_count() - J.bit_count()
        return positive(result)

    @cache
    def table(t, witness):
        if t == 0 or t == 2 * W + 1:
            return (full if t else 0,) * (2 * b + 1)
        j = (t + 1) // 2
        cuts = []
        for k in range(b + 1):
            if k:
                a = k * den - 2 * b * (t // 2)
                cuts.append(positive(ge(a * H // den)))
            cuts.append(odd(k * den + W - (2 * j - 1) * b, witness))
        assert all((left & right) == right for left, right in zip(cuts, cuts[1:]))
        return tuple(cuts)

    rows = 0
    for f in (0, 8, 10, 12, 14, 15):
        data = [correction(f, x) for x in range(4)]
        for x, witness in enumerate(data):
            for t in range(2 * W + 2):
                cuts = table(t, witness)
                if t:
                    assert all(a & c == a for a, c in zip(table(t - 1, witness), cuts))
                for y in (x | 1, x | 2):
                    assert all(a & c == a for a, c in zip(cuts, table(t, data[y])))
                if t % 2 == f >> x & 1:
                    parity = 0
                    for cut in cuts:
                        parity ^= cut
                    ok = (parity if t % 2 else full ^ parity).bit_count()
                    assert den * ok >= H * (W + b)
                    rows += 1
    for func in (positive, odd, table, principal):
        func.cache_clear()
    return rows


if __name__ == "__main__":
    print("prefix positions", placements())
    params = [(W, b) for W in range(2, 12) for b in range(1, W)]
    print("width pairs", len(params), "valid rows", sum(test(*p) for p in params))
