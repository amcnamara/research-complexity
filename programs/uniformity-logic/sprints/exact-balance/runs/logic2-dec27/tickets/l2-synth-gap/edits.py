"""Exact finite tests of edits to numerical reports, without any path simulation."""
from fractions import Fraction as F
from itertools import product
from math import ceil, isqrt
from random import Random
from rows import inverse, sign


def extreme(qmax, bit):
    lo, hi = F(0), F(1)
    for q in range(2, qmax+1):
        d = q-1 if bit else 0
        lo, hi = max(lo, F(d-1, q)), min(hi, F(d+2, q))
        assert lo <= hi
    return lo


def force(raw, i):
    # raw is the difference of two pairs of numerical estimates.
    n = len(raw)
    v = [sign(t, i)*x for t, x in enumerate(raw)]
    positive = max(sum(v), 0)
    changed = 0
    for t in sorted(range(n), key=lambda j: -v[j]):
        if sum(v) <= 0:
            break
        assert v[t] > 0
        s = sign(t, i)
        replacement = [extreme(4+(t+j) % 3, c == -s)
                       for j, c in enumerate((1, -1, -1, 1))]
        a, b, c, d = replacement
        v[t] = s*(a-b-c+d)
        assert v[t] <= -1
        changed += 1
    out = [sign(t, i)*x for t, x in enumerate(v)]
    assert sum(v) <= 0 and changed <= ceil(positive)
    assert inverse(out)[i] <= 0
    return [min(1, max(0, x)) for x in inverse(out)]


def check_fit():
    count = 0
    rng = Random(79)
    for n, trials in [(2, 100), (4, 20)]:
        grid = [F(j, n) for j in range(n+1)]
        for _ in range(trials):
            def signed():
                return [F(rng.randrange(-8, 9), 4) for _ in range(n)]

            rank, power1, power2 = signed(), signed(), signed()
            frequencies = [(i, rng.choice(grid)) for i in range(n)]
            frequencies.extend((rng.randrange(n), rng.choice(grid)) for _ in range(n))
            original = list(map(inverse, (rank, power1, power2)))
            scores = [max(0, *(v[r] for v in original)) +
                      F(sum(j == r for j, _ in frequencies), n) for r in range(n)]
            i = min(range(n), key=scores.__getitem__)
            assert scores[i]*n <= sum(scores)
            d, q1, q2 = [force(row, i) for row in (rank, power1, power2)]
            a = [rng.choice(grid) for _ in range(n)]
            tau = rng.choice(grid)
            maps = [(j, 0 if i == j else y) for j, y in frequencies]

            def loss(v):
                direct = sum(abs(v[j]-y) for j, y in maps)/(2*n)
                local = []
                for j in range(n):
                    q = min(1, q1[j]+q2[j])
                    interval = max(0, q-v[j]**3, v[j]**3-q-tau)
                    local.append(abs(a[j]*v[j]-d[j])+interval)
                return direct+max(local)

            vals = [(loss(v), v[i]) for v in product(grid, repeat=n)]
            best = min(x for x, _ in vals)
            assert all(coord == 0 for x, coord in vals if x == best)
            count += 1
    return count


def check():
    assert all(extreme(q, 0) == 0 and extreme(q, 1) >= F(1, 2) for q in range(4, 80))
    assert extreme(2, 1) == 0
    lengths = 0
    for d in range(2, 12):
        n = 2**d
        for t in range(n):
            m = 8*n+t
            for q in range(2, 1+isqrt((m+1)//2)):
                length = 2*m+2*q*q-1
                assert 16*n <= length < 27*n
                assert 1 << (length.bit_length()-5) == n
                assert (length-2*q*q+1)//2-8*n == t
                lengths += 1
    cases = 0
    for v in product([F(i, 2) for i in range(-4, 5)], repeat=4):
        for i in (0, 3):
            assert force(v, i)[i] == 0
            cases += 1
    print("length reversals, signed edits, exact minima", lengths, cases, check_fit())


if __name__ == "__main__":
    check()
