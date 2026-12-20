"""Integer enclosures for the reveal-density converse. No floating point."""

from functools import lru_cache

S = 10**18


def mantissa_log(num, den):
    """Enclose S*ln(num/den) for a ratio in [1,2]."""
    assert den <= num <= 2 * den
    a, b = num - den, num + den
    x, y = a, b
    low = 0
    for j in range(21):
        low += 2 * S * x // ((2 * j + 1) * y)
        x *= a * a
        y *= b * b
    # 21 downward roundings and geometric tail below one scaled unit.
    assert 2 * S * 9 < 8 * 43 * 3**43
    return low, low + 22


LN2_LO, LN2_HI = mantissa_log(2, 1)


@lru_cache(None)
def log_bounds(k):
    """Enclose S*log2(k). Allow 0 only for products 0*log2(0)."""
    if not k:
        return 0, 0
    shift = k.bit_length() - 1
    lo, hi = mantissa_log(k, 1 << shift)
    return shift * S + lo * S // LN2_HI, shift * S + hi * S // LN2_LO + 1


def check(n=60000):
    assert n % 6 == 0
    m = n // 3
    l_lo, l_hi = log_bounds(3)
    slope = base = 0
    for k in range(m, n + 1):
        # Values below are scaled by n*S until the quotient.
        if 2 * k <= n:
            b_lo = (2*m*S - k*l_hi + k*log_bounds(k)[0]
                    - m*log_bounds(m)[1] - (k-m)*log_bounds(k-m)[1])
            width_lo = width_hi = (n - k) * S
        else:
            b_lo = m * S
            a_lo = (2*m*S - k*l_hi + k*log_bounds(k)[0]
                    - m*log_bounds(m)[1] - (k-m)*log_bounds(k-m)[1])
            a_hi = (2*m*S - k*l_lo + k*log_bounds(k)[1]
                    - m*log_bounds(m)[0] - (k-m)*log_bounds(k-m)[0])
            width_lo = (n - k + m) * S - a_hi
            width_hi = (n - k + m) * S - a_lo
        assert b_lo > 0 and 0 < width_lo <= width_hi
        if k < n:  # Left endpoints for an increasing integrand.
            base += (l_lo - S) * b_lo // width_hi
        if k > m:  # Right endpoints for an increasing integrand.
            slope += (l_hi - S) * n * S // width_lo + 1
    rate = 2*m * (2*S - l_hi) + base
    assert slope < n*S
    assert rate * 100000 > 58631 * n*S
    print("Rate lower bound in millionths:", rate * 10**6 // (n*S))
    print("Slope upper bound in millionths:", slope * 10**6 // (n*S) + 1)


if __name__ == "__main__":
    check()
