"""Exhaustive small tests of the error shift on the Boolean lattice."""
from collections import Counter
from itertools import permutations
from fractions import Fraction as F
from math import ceil


def instance(n, special):
    # At special vertices the target is even weight, elsewhere odd weight.
    b = n + 1
    r = b // 2
    cube = range(1 << n)
    top = (1 << n) - 1
    edges = [(v, v | (1 << i)) for v in cube for i in range(n) if not v >> i & 1]
    truth = [(v.bit_count() + (v in special)) % 2 for v in cube]
    # Count path occurrences by enumerating coordinate orders directly.
    # Only the check enumerates orders. A real draw decodes one tuple.
    paths = Counter()
    if 0 in special:
        for k in range(b):
            for seq in permutations(range(n), k):
                v = 0
                for i in seq:
                    v |= 1 << i
                    if v not in special:
                        break
                else:
                    paths[v] += 1

    def err(k, x):
        # x=None is the unshifted error layer.
        score = []
        for y in cube:
            w = y.bit_count()
            if y not in special:
                s = w
            elif w < k or y == x:
                s = w + 1
            elif w == k or (x is not None and w == k+1 and x & y == x):
                s = w
            else:
                s = w - 1
            assert 0 <= s <= n
            score.append(s)
        assert all(score[a] <= score[z] for a, z in edges)
        return [v for v in cube if score[v] % 2 != truth[v]]

    # All masses in integer units of 1 / b^(n+2).
    total, base, unit = b**(n+2), b**(n+1)-1, b
    errors = Counter()
    spent = 0
    for k in range(b):
        reserved = b**k * unit if k < n else 0
        assert reserved <= base
        rest = base + unit*(k == 0)
        used = 0
        if k < n:
            for x in paths:
                if x.bit_count() != k:
                    continue
                weight = paths[x] * unit
                used += weight
                for y in err(k, x):
                    errors[y] += weight
        assert used <= reserved
        for y in err(k, None):
            errors[y] += rest - used
        spent += rest
    assert spent == total
    for v in cube:
        want = base*(v in special) + unit*paths[top]*(v == top)
        assert errors[v] == want

    t = F(unit, total)
    u0 = F(r, 3*(r-1))
    ut = r / (3*(r-1+t))
    scale = int(8*r/t)
    p = F(ceil(scale*ut), scale)
    assert scale & (scale-1) == 0 and ut <= p < u0
    assert u0 - p > 5*t/(24*r)
    if paths[top]:
        # An alternating maximal chain makes the strict improvement impossible.
        assert max(errors.values(), default=0) * b >= total
    else:
        assert max(errors.values(), default=0) * b < total
        assert min(p * (1-F(2*errors[v], total)) for v in cube) >= F(1, 3)
    return bool(paths[top]), len(paths) - int(bool(paths[top]))


if __name__ == "__main__":
    result = Counter()
    shifts = 0
    for mask in range(256):
        bad, count = instance(3, {v for v in range(8) if mask >> v & 1})
        result[3, bad] += 1
        shifts += count
    full = set(range(128))
    for k in range(8):
        layer = {v for v in full if v.bit_count() == k}
        for special in (full - layer, full - layer | {min(layer)}):
            bad, count = instance(7, special)
            result[7, bad] += 1
            shifts += count
    print("Cases by arity and existence of a full path", sorted(result.items()))
    print("Distinct shifted branches checked across cases", shifts)
