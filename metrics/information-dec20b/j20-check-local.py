"""Exact inclusion moments with shared queries, including repeated sets."""
from fractions import Fraction as F
from itertools import product

n = 6
masks = range(1 << n)
models = [[(1 << i) | 3 for i in range(n)],
          [3, 3, 12, 12, 48, 48],
          [(1 << i) | (1 << ((i+1) % n)) | (1 << ((i+2) % n)) for i in range(n)]]
cases = ties = 0
for theta, queries in product([F(1, 2), F(1, 4), F(2, 3)], models):
    cap = max(sum(bool(q & (1 << i)) for q in queries) for i in range(n))
    noise = 1/theta-1
    powers = [theta**(-q.bit_count()) for q in queries]
    mass = [theta**p.bit_count()*(1-theta)**(n-p.bit_count()) for p in masks]
    assert all(q & (1 << i) for i, q in enumerate(queries))
    for v in product((-1, 1), repeat=n):
        sq = mean = 0
        for sample in masks:
            estimate = sum(t*x for q, t, x in zip(queries, powers, v) if q & sample == q)
            mean += mass[sample]*estimate
            sq += mass[sample]*estimate**2
        assert mean == sum(v)
        var = sq - mean**2
        expansion = sum(noise**s.bit_count() *
                        sum(x for q, x in zip(queries, v) if q & s == s)**2
                        for s in masks if s)
        bound = cap*sum((w-1)*x*x for w, x in zip(powers, v))
        assert var == expansion <= bound
        ties += var == bound
        cases += 1
assert ties > 0
print(cases, "exact shared-set checks including", ties, "equalities")

# A distortion that vanishes in TV and costs order n^(3/2)
# in raw count variance. The sample correction caps its contribution.
for power in (6, 10, 16, 24):
    size = 2**power
    error = F(1, 2**(power//2))
    raw = error*size**2/4
    # Outlier report all ones, fair target. Sample rate 1/2.
    # Its centered count minus the sample estimate has variance size/4.
    adjusted = error*2*(F(size, 4)+size)
    assert adjusted <= 3*error*size and adjusted < raw
print("4 rare all-one outlier checks")
