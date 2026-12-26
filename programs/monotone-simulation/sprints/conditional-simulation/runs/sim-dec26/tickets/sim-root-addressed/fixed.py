"""Check the unary jumps and the stopped-chain argument without a circuit search."""
from itertools import combinations_with_replacement


def clip(m, d, w, u, h):
    return w+u > m+d or (w+u >= m and h)


def unary():
    sparse = dense = reversals = ordered = 0
    for m in range(2, 8):
        for d in range(1, min(4, m)+1):
            for a in combinations_with_replacement(range(m+d), m+d+1):
                sign = [z >= i for i, z in enumerate(a)]
                steady = all(not b or c for c, b in zip(sign, sign[1:]))
                slow = all(b <= c+1 for c, b in zip(a, a[1:]))
                assert not slow or steady
                ordered += steady and not slow
                for k in range(d, m):
                    ref = m-k
                    for w in range(k+1):
                        low = m-w
                        if clip(m, d-1, w, a[low], True):
                            sparse += 1
                            if not sign[ref]:
                                assert not steady
                                assert any(a[i+1] >= a[i]+2 for i in range(ref, low))
                                reversals += 1
                    for w in range(k+d, m+1):
                        high = m+d-w
                        if not clip(m, d-1, w, a[high], False):
                            dense += 1
                            if sign[ref]:
                                assert not steady
                                assert any(a[i+1] >= a[i]+2 for i in range(high, ref))
                                reversals += 1
    return sparse, dense, reversals, ordered


def jump_two():
    tests = jumps = 0
    for m in range(1, 17):
        for w in range(m+1):
            for h in (False, True):
                values = []
                for u in range(m+2):
                    b = clip(m, 1, w, u, h)
                    adj = min(m, max(0, u-1+int(b)))
                    values.append(adj)
                    if m <= w+u <= m+1:
                        assert clip(m, 0, w, adj, h) == h
                        tests += 1
                for i, j in zip(values, values[1:]):
                    assert i <= j <= i+2
                    jumps += j == i+2
    return tests, jumps


def retain(x, m):
    # Monotone deletion chain. Retain the bottom two and top bits.
    # Each other bit survives only if its higher neighbor is present.
    return x & (((x >> 1) | (1 << (m-1)) | 3))


def trace():
    decided = live = long = group = 0
    for m in range(4, 13):
        for x in range(1 << m):
            z = x
            chain = []
            hit = False
            for step in range(m+1):
                # Answer = presence of both low bits or of the top bit.
                # Resolve some inputs early by the top bit or by ruling
                # out both the top bit and one necessary low bit.
                lo = bool(z >> (m-1))
                hi = lo or bool(z & 1)
                h = lo or z & 3 == 3
                assert lo <= h <= hi
                nxt = retain(z, m)
                assert not nxt & ~z
                if not hit and lo != hi:
                    assert h == (bool(nxt >> (m-1)) or nxt & 3 == 3)
                hit |= lo == hi
                chain.append((lo, hi))
                long += step >= 2 and z != nxt
                if step == m:
                    assert z == nxt
                z = nxt
            target = bool(x >> (m-1)) or x & 3 == 3
            for b in (False, True):
                out = b
                for lo, hi in reversed(chain):
                    out = lo or (hi and out)
                assert out == (target if hit else b)
            decided += hit
            live += not hit
            for size in range(m+1):
                y = (z & ((1 << size) - 1)).bit_count()
                assert int(y > 0) >= y - y*(y-1)//2
                group += 1
    return decided, live, long, group


if __name__ == "__main__":
    print("sparse, dense, reversals, ordered but faster", unary())
    print("unit-span diagonals, jumps of two", jump_two())
    print("decided, live, later removals, union inequalities", trace())
