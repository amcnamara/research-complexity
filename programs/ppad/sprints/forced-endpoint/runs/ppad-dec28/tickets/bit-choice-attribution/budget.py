"""Integer checks of the width, map and copy inequalities for fixed families."""

def price(m, r, mu):
    h = 1
    scale = 64 * 4 ** (r - 1)
    while True:
        k = 2 * r * mu * (1 + (m + h - 1) // h)
        q = 1 << h
        if q >= scale * k:
            assert m <= q * h <= q * q
            assert q < 4 * scale * k
            return q
        h += 1


def test(m, r):
    # a and l are the two rounded logarithms. No sampling of matrices.
    a, l = r.bit_length(), m.bit_length()
    mu = 1 << (4 * a - 1).bit_length()
    assert 4 * a <= mu < 8 * a
    H = m * r // (2 * a) + 1
    assert 2 * a * H > m * r
    assert r * r * (1 << (2 * a)) <= 1 << mu
    if r > 1:
        assert H > (r // 2) * ((m - 1) // mu)
        # Theorem 1, alphabet size 2^mu, t=r.
        assert (r - 1) << (mu * ((H + r - 2) // (r - 1))) >= (1 << m)
    q = price(m, r, mu)
    rows = H * q * q
    if m >= 256 and r <= 2 * l:
        # A loose constant in the stated order estimate for this range.
        assert rows * l * l <= (1 << 32) * m ** 3 * r ** 3 * a * 16 ** r


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    cases = 0
    for m in [*range(2, 260), 511, 512, 1023, 1024, 4096, 1 << 16, 1 << 20]:
        for r in range(1, min(2 * m.bit_length(), 1 << m) + 1):
            test(m, r)
            cases += 1
    print("width/cap pairs", cases)
