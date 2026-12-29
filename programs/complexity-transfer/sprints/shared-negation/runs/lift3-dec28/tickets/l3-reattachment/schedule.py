"""Check rounding, movement, embedding and grid inequalities on finite inputs."""


def groups(left, right, width):
    """Aligned group indices meeting (left,right], with zero padding."""
    return left // width, (right - 1) // width


def bounds(left, right, width):
    a, b = groups(left, right, width)
    return a * width, (b + 1) * width


def inside(a, b):
    return b[0] <= a[0] and a[1] <= b[1]


def renewal():
    checks = 0
    for s in range(2, 17):
        big = s * s
        broad, fine = 16 * big, 8 * s
        for r in range(big):
            for k in range(1, big + 1):
                strip = (r - broad, r + broad + k)
                center = (r - fine, r + fine + k)
                a, b = bounds(*center, s)
                assert inside((a - 8 * big, b + 8 * big), strip)
                prev = bounds(r - broad, r + broad, s)
                q, v = groups(r + broad, r + broad + k + s, big)
                assert 1 <= v - q + 1 <= 3
                assert prev[1] >= q * big
                assert inside(bounds(*strip, s), (prev[0], (v + 1) * big))
                for left, right in (strip, center):
                    lo, hi = groups(left, right, s)
                    for e in range(2):
                        nxt = groups(left + e, right + e - 1, s)
                        assert inside(nxt, (lo, hi))
                        assert nxt[0] - lo <= 1 and hi - nxt[1] <= 1
                fresh = min(k, s)
                i, j = groups(r + fine, r + fine + fresh, s)
                assert 1 <= j - i + 1 <= 2
                assert inside((i, j), groups(*center, s))
                checks += 1
    print(checks, "rank phases and remaining block lengths")


def suffix():
    checks = 0
    for power in range(23, 65):
        for delta in (0, 1, 31, 63):
            v = 2 ** (power - 4) + delta
            p = 16 * v
            small_p = 16 * (v // 64)
            small_m = 16 * small_p
            a = p // 256
            b = p - (a - 1) - 7 - small_m
            for g in range(23, power + 1):
                little = g - 7
                assert 16 <= little <= small_p.bit_length() - 1
                assert 15 * p + a - 1 + 7 + b == 16 * p - small_m
                assert a + b + small_m + 2 * little <= p + 2 * g
                assert 16 * p - 15 * a - 1 - small_m >= 14 * p
                assert b >= p // 2
                for nullity in range(little, 7 * little + 1):
                    assert g <= 7 + nullity <= 7 * g
                    checks += 1
    print(checks, "smaller order, width and nullity checks")


def grids():
    cases = 0
    for p in range(32, 129, 8):
        for g in range(2, min(17, p // 2)):
            for y in range(p, p + g):
                for r in range(y + 1):
                    d = y - r
                    qpos = max(0, p - r) // g * g
                    assert qpos <= d < qpos + 2 * g
                    assert p - r <= qpos + g
                    assert d - max(0, qpos - g) < 3 * g
                    for q in range(0, p + 1, g):
                        if p - r < q + 3 * g:
                            assert d - max(0, q - g) < 5 * g
                        else:
                            last = (p - r - g) // g * g
                            assert last >= q + 2 * g
                            assert g <= p - r - last < 2 * g
                        cases += 1
    print(cases, "direct and complementary dimension cases")


if __name__ == "__main__":
    renewal()
    suffix()
    grids()
