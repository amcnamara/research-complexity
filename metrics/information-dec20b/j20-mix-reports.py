"""Finite controls for j20-mix-reports. Use python3.13 -B."""
from itertools import product
from math import comb

# Distinct-subset dimension and representative traces.
def sums_bound(columns):
    n = len(columns)
    values = [0]
    for w in columns:
        values += [v + w for v in values]
    reps = {}
    for j, s in enumerate(values):
        reps.setdefault(s, j)
    rank = 0
    for mask in range(2**n):
        choices = [j for j in range(2**n) if j & mask == j]
        distinct = len({values[j] for j in choices}) == len(choices)
        if distinct:
            rank = max(rank, mask.bit_count())
        if len({v & mask for v in reps.values()}) == len(choices):
            assert distinct
    assert 2**rank <= len(reps) <= sum(comb(n, i) for i in range(rank + 1))
    return rank


count = 0
for weights in product(range(-2, 3), repeat=5):
    sums_bound(weights)
    count += 1
assert sums_bound((1,)*10) == 1
assert sums_bound(tuple(1 << i for i in range(10))) == 10

# The symmetric part of this fitting matrix is indefinite, but it is
# strictly positive on all nonzero ternary differences.
def quad(a, b, c):
    return 25*(a*a + b*b + c*c) - 36*b*(a+c)


assert all(quad(*v) > 0 for v in product((-1, 0, 1), repeat=3) if any(v))
assert quad(5, 7, 5) < 0

# Clique exposure of disjoint sets X, Y of fixed sizes, before and after
# adding two tiny, legal, injectively weighted perturbations.
n = 6
k = n // 3
scale = 2**160


def perturbed(z):
    return (sum(z) - k) * sum(v << i for i, v in enumerate(z))


def score(x, y, perturb):
    u, v = sum(x), sum(y)
    cross = u*v - sum(a*b for a, b in zip(x, y))
    return scale*(-4*n*((u-k)**2 + (v-k)**2) + cross - k*(u+v) + k*k) + (
        perturbed(x) + perturbed(y) if perturb else 0)


bits = list(product((0, 1), repeat=n))
face = []
for x, y in product(bits, repeat=2):
    tied = sum(x) == sum(y) == k and not any(a*b for a, b in zip(x, y))
    for perturb in (False, True):
        val = score(x, y, perturb)
        assert val <= 0 and (val == 0) == tied
    if tied:
        face.append((x, y))

assert len(face) == 90
checked = 0
for x, y in face:
    for a, b in ((x, y), (y, x)):
        for i in range(n):
            if a[i]:
                continue
            lo, hi = (b[:i] + (t,) + b[i+1:] for t in (0, 1))
            if a is x:
                field = lambda t: score(a, hi, t) - score(a, lo, t)
            else:
                field = lambda t: score(hi, a, t) - score(lo, a, t)
            old, new = field(False), field(True)
            assert old == (2*b[i]-1) * scale * 4*n
            code = new - old + ((2*b[i]-1) << i)
            assert b == tuple((code >> j) & 1 for j in range(n))
            assert abs(new-old) < 2**n
            checked += 1

print(count + 2, "subset-sum tests. Ternary and indefinite tests passed.")
print(len(face), "common maximizers,", checked, "exact perturbed field decodings.")
