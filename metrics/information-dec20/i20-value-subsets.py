"""Exact finite checks of the two posterior identities and erasure controls."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def posterior_checks(n=4):
    full = (1 << n)-1
    states = range(1 << n)
    nrec = comparisons = changed = 0
    for pin in [0] + [1 << i for i in range(n)]:
        records = defaultdict(list)

        def record(x, mask):
            # One coupled message, including a parity involving every site.
            msg = (x.bit_count() % 2, int((x & 3) == 3))
            return msg, mask, x & (full ^ mask), x & pin

        for x, mask in product(states, repeat=2):
            records[record(x, mask)].append(x)
        nrec += len(records)

        def marg(row, j):
            return F(sum((x >> j) & 1 for x in row), len(row))

        for (_, mask, _, _), row in records.items():
            means = [marg(row, j) for j in range(n)]
            # Check every deterministic choice of positions in the cell.
            cap = 0
            for i, j in product(range(n), repeat=2):
                both = F(sum((x >> i) & (x >> j) & 1 for x in row), len(row))
                cap += abs(both - means[i]*means[j])
            for subset in states:
                mu = sum(means[j] for j in range(n) if subset >> j & 1)
                var = sum(((x & subset).bit_count()-mu)**2 for x in row)/len(row)
                assert var <= cap
            for x, i in product(row, range(n)):
                alt = records[record(x, mask ^ (1 << i))]
                cavity = records[record(x, mask | (1 << i))]
                assert marg(row, i) == (marg(cavity, i) if mask >> i & 1 else (x >> i & 1))
                refine = [v for v in row if ((v ^ x) >> i & 1) == 0]
                assert refine == [v for v in alt if ((v ^ x) >> i & 1) == 0]
                left = right = 0
                for j in range(n):
                    old = means[j]
                    new = marg(alt, j)
                    mid = marg(refine, j)
                    left += abs(old-new)
                    right += abs(old-mid)+abs(new-mid)
                assert left <= right
                changed += left > 0
                comparisons += 1
    print("records, selectors, paired resamplings, nonzero",
          nrec, nrec*(1 << n), comparisons, changed)


def correlated(q, rho):
    # The old independent hit pair and the new pair with smaller
    # marginals have exactly the same probability of path success.
    old = (1-rho+rho*q)**2
    a = q-F(1, 1000)
    c = (old-(1-rho+rho*a)**2)/rho**2
    w = [a*a+c, a*(1-a)-c, a*(1-a)-c, (1-a)**2+c]
    assert min(w) > 0 and sum(w) == 1 and w[0]+w[1] == a
    assert (1-rho)**2+2*rho*(1-rho)*a+rho**2*w[0] == old
    print("rho, joint success, covariance", rho, old, c)


if __name__ == "__main__":
    posterior_checks()
    for rho in [F(1, 2), F(1)]:
        correlated(F(4, 5), rho)
