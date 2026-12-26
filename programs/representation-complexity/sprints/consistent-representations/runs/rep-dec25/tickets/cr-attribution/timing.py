"""Exact checks of the scalar timing controls in partition.md."""
from fractions import Fraction as F


def truncation(tail, cap):
    # Distribution of the number of consecutive successes, clipped at cap.
    return [tail**j * (1 - tail) for j in range(cap)] + [tail**cap]


def moments(q, beta, cap):
    # A success in the second process here means no observed hit.
    sums = [sum(beta**(-k) for k in range(j + 1)) for j in range(cap + 1)]
    first, second = F(0), F(0)
    for n, pn in enumerate(truncation(beta, cap)):
        for misses, pm in enumerate(truncation(1 - q, cap)):
            value = sums[min(n, misses)]
            first += pn * pm * value
            second += pn * pm * value**2
    assert first == (1 - (1 - q)**(cap + 1)) / q
    assert second == sum(
        (1 - q)**max(i, j) / beta**min(i, j)
        for i in range(cap + 1) for j in range(cap + 1)
    )
    return second


def main():
    # WSC 2015 success convention r. Compare the two geometric series.
    for r in [F(3, 8), F(5, 8)]:
        cost = 2 * (1 - r)
        moment = 1 / (4 * (1 - r))
        assert (cost < 1 and moment < 1) == (r == F(5, 8))
    assert 2**2 * F(1, 8) < 1 and F(1, 16) / F(1, 8) < 1  # squared ratios at r*
    cases = 0
    for scale in (4, 8, 32):
        beta = 1 - F(1, 2 * scale)
        for q in (F(1, 4 * scale), 1 - beta, F(1, scale), F(1, 2), F(1)):
            for cap in (1, 4, 12):
                second = moments(q, beta, cap)
                if q > 1 - beta:
                    limit = (2 - q) / (q * (1 - (1 - q) / beta))
                    assert second <= limit <= 4 / q**2
                else:
                    assert second >= cap + 1
                cases += 1
    print(f"{cases} exact truncated inverse checks and geometric ratio checks passed")


if __name__ == "__main__":
    main()
