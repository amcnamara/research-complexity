"""Exact controls for the conditional success and finite mark bounds."""
from fractions import Fraction as F
from itertools import product


def table(n, hit):
    # Uniform input and symmetric observations. The decoder can freely
    # choose both guesses and the mark given both noisy observations.
    count = 0
    for y in product(range(n), repeat=2):
        def conditional(x):
            r, s = [hit if u == v else (1-hit)/(n-1) for u, v in zip(x, y)]
            return r*s
        posterior = [conditional(x) for x in product(range(n), repeat=2)]
        assert sum(posterior) == 1
        for correct, mark in product(posterior, (0, 1)):
            assert mark*correct <= mark*hit**2
            count += 1
    return count


if __name__ == "__main__":
    print("Conditional cells", table(2, F(4, 5)), table(5, F(21, 25)))
    for L in [128, 256, 512]:
        h = F(2, L)
        assert h*h >= F(L*L+L+1, L**4)
        k = F(L+2, L*L)
        q = F(4, 5)+F(1, 5*2**L)
        loss = (1-q*q)/2-4*h-2*k
        assert loss > F(1, 10)
        print("Primary length", L, "false mass exceeds", int(1000*loss), "/ 1000")
