"""Small exact checks of shared weak choices, cancellations, and sampling."""
from fractions import Fraction as Q
from itertools import product


def pos(x):
    return max(x, 0)


def crossings():
    grid = [Q(i, 8) for i in range(9)]
    probes = ties = changing = 0
    for x, y, t in product(grid, repeat=3):
        # Real input z = 2*t-1, binary endpoints tested row by row.
        first = pos(t+1-x-y)
        gap = t-first
        shared = pos(gap)
        for a, other in [(x, y), (y, x)]:
            if a not in (0, 1):
                continue
            probes += 1
            assert (2*a-1)*gap >= 0
            answer = 2*(shared + pos(t-other-2*(1-a)))-a
            assert answer == a*(2*t-1)
        if x+y == 1:
            assert gap == 0
            ties += 1
        # The same signed pair can be inserted in any answer.
        r = max(x, y)
        u = pos(t+1)-1-r
        assert pos(u)-pos(-u)-u == 0
        changing += int(t == r)
    print("intact values, opposite-line ties, inserted ties:", probes, ties, changing)


def masses():
    tested = 0
    for n in range(1, 10):
        for r in {1, n, max(1, n//2)}:
            rho = Q(r, n)
            sums = [Q(0)]*(n+1)
            for sample in product((0, 1), repeat=n):
                p = rho**sum(sample) * (1-rho)**(n-sum(sample))
                hits = 0
                for t in range(1, n+1):
                    hits += sample[t-1]
                    # All rows in a prefix with zero hits, just the sole
                    # sampled member with one hit, none with two or more.
                    sums[t] += p*(t if hits == 0 else int(hits == 1))
            for t in range(1, n+1):
                assert sums[t] == t*(1-rho)**(t-1) <= 1/rho
                tested += 1
    print("expected charges:", tested)


if __name__ == "__main__":
    crossings()
    masses()
