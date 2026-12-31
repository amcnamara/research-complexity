"""Separately build all factors repaying the shared ordinal corrections."""
from itertools import product

d, t, overhead = 2, 3, 5
reference = (2, 0, 1)
times = range(t)
bits = range(d)
masks = range(1 << d)


def bit(A, i):
    return (A >> i) & 1


def departures(masks0, fixed):
    return [int(bool((x ^ reference[h]) & fixed[h])) for h, x in enumerate(masks0)]


def left(A, k, W, fixed):
    a = departures(A, fixed)
    out = {}
    for h, x in enumerate(A):
        later = (d+overhead)*sum(k[g]*a[g] for g in range(h+1, len(A)))
        assert all(v >= later + (d+overhead)*k[h] for v in W[h])
        if not a[h]:
            for i in bits:
                if bit(fixed[h], i):
                    out["first", h, i] = W[h][i] - later - overhead*k[h]
                    out["other", h, i] = W[h][i]
                else:
                    out["free", h, i, bit(x, i)] = W[h][i] - k[h]
            continue
        j = sum(a[:h])
        advance = (d+overhead)*k[h]
        out["gap", h, j] = advance
        for g in range(h):
            out["left", h, j, g] = 2*advance*(1-a[g])
            out["right", h, j, g] = 2*advance*a[g]
        base = sum(v*bit((x ^ reference[h]) & fixed[h], i) for i, v in enumerate(W[h]))
        for i in bits:
            if not bit(fixed[h], i):
                out["raw", h, i, bit(x, i)] = W[h][i]
        for same in (False, True):
            out["fixed", h, j, same] = base - later - advance*same
            for i in bits:
                out["current", h, j, same, i, bit(x, i)] = W[h][i] - k[h]*same
        for i in bits:
            out["return", h, j, i, bit(x, i)] = k[h]
    assert min(out.values()) >= 0
    return out


def right(B, fixed):
    b = departures(B, fixed)
    decoded = [x for h, x in enumerate(B) if b[h]] + [0]*t
    out = {}
    for h, x in enumerate(B):
        diff = [i for i in bits if bit((x ^ reference[h]) & fixed[h], i)]
        for i in bits:
            if not bit(fixed[h], i):
                out["free", h, i, 1-bit(x, i)] = 1
                if not b[h]:
                    out["raw", h, i, 1-bit(x, i)] = 1
        for i in diff:
            out["first" if diff[0] == i else "other", h, i] = 1
        l = sum(b[:h])
        for j in range(h+1):
            out["gap", h, j] = abs(j-l) - int(j != l)
            for g in range(h):
                out["left", h, j, g] = int(j >= l)*b[g]
                out["right", h, j, g] = int(j < l)*(1-b[g])
            if not b[h]:
                out["fixed", h, j, j == l] = 1
            for i in bits:
                if b[h]:
                    out["current", h, j, j == l, i, 1-bit(x, i)] = 1
                if not b[h] or j != l:
                    out["return", h, j, i, bit(decoded[j], i)] = 1
    assert min(out.values()) >= 0
    return out, decoded


def check(fixed):
    columns = [(B, *right(B, fixed)) for B in product(masks, repeat=t)]
    cases = 0
    for h in times:
        for A in product(masks, repeat=h+1):
            # Stage-specific, bit-specific positive weights at or above the bound.
            for scale in (1, 3):
                a = departures(A, fixed)
                k = [scale**(h-g) for g in range(h+1)]
                W = [[(d+overhead)*t*scale**(h-g) + (scale-1)*bit(x, i)
                      for i in bits] for g, x in enumerate(A)]
                L = left(A, k, W, fixed)
                for B, R, decoded in columns:
                    total = sum(v*bit(A[g] ^ B[g], i) for g in range(h+1)
                                for i, v in enumerate(W[g]))
                    reserve = 0
                    for g in range(h+1):
                        C = (decoded[sum(a[:g])] if a[g] else
                             (B[g] & ~fixed[g]) | (reference[g] & fixed[g]))
                        j = sum(a[:g])
                        l = sum(departures(B[:g], fixed))
                        different = bool((B[g] ^ reference[g]) & fixed[g])
                        charged = (not different or j != l) if a[g] else different
                        if not charged:
                            assert B[g] == C
                        reserve += k[g] * ((A[g] ^ C).bit_count() + overhead*charged)
                    paid = sum(v * R.get(tag, 0) for tag, v in L.items())
                    assert paid + reserve == total, (A, B, paid, reserve, total)
                    cases += 1
    return cases


def main():
    print("Exact prefix budgets:", sum(check(f) for f in product(masks, repeat=t)))


if __name__ == "__main__":
    main()
