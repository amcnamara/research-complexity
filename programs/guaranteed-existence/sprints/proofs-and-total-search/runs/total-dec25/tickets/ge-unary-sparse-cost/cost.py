"""Enumerate the switched CNF with its weights and verify its local algebra."""
from collections import Counter
from functools import cache
from itertools import product

from slice import ports


def gates(n, blocks=512):
    """Variable names begin at one, with 0 and -1 denoting constants zero and one."""
    m = 1 << (8*n-1).bit_length()
    name = 2*n*n+1
    old = [-1]*(n+1)
    for i in range(n+1):
        new = list(range(2*n*i+1, 2*n*(i+1)+1))
        left = old if i == n else [-1]*n+old
        right = [-1]*n if i == n else [j for j in new for _ in range(2)]
        left += [0]*(m-len(left))
        right += [0]*(m-len(right))
        for _ in range(blocks):
            for row in ports(m):
                after = list(range(name, name+m))
                name += m
                for a, b, c, d in row:
                    yield (left[a], left[b]), (after[c], after[d]), 1 << i
                left = after
        for x, y in zip(left, right, strict=True):
            yield (x,), (y,), 1 << i
        old = new


@cache
def table(shape, half):
    """Local truth table and all two-bit preimages. Check on every local word."""
    width = sum(x == 1 for x in shape)
    coeff = {}
    expected = []
    for decoded in product(range(2), repeat=width):
        it = iter(decoded)
        row = [next(it) if x == 1 else -x for x in shape]
        diff = sum(row[:half])-sum(row[half:])
        expected.append(diff)
        if diff:
            for first in product(range(2), repeat=width):
                mask = tuple(c for a, b in zip(first, decoded) for c in (a, a ^ b))
                assert mask not in coeff
                coeff[mask] = diff
    for word in product(range(2), repeat=2*width):
        key = sum((a ^ b) << (width-1-i)
                  for i, (a, b) in enumerate(zip(word[::2], word[1::2])))
        assert coeff.get(word, 0) == expected[key]
    assert all(abs(c) in (1, 2) for c in coeff.values())
    return tuple(coeff.items())


def patterns(plus, minus):
    names = tuple(x for x in plus+minus if x > 0)
    assert len(names) == len(set(names))
    shape = tuple(min(x, 1) for x in plus+minus)
    return tuple(j for x in names for j in (2*x-1, 2*x)), table(shape, len(plus))


def proof(n, blocks=512):
    """Yield one signed integer and a clause (positive index means positive literal)."""
    for plus, minus, scalar in gates(n, blocks):
        labels, entries = patterns(plus, minus)
        for bits, diff in entries:
            yield scalar*diff, tuple(-j if b else j for j, b in zip(labels, bits))


def check(n, blocks):
    sums, occ = Counter(), Counter()
    count = mass = hi = 0
    for plus, minus, scalar in gates(n, blocks):
        labels, entries = patterns(plus, minus)
        assert 0 < len(labels) <= 8
        count += len(entries)
        mass += scalar*sum(abs(diff) for _, diff in entries)
        hi = max(hi, scalar*max(abs(diff) for _, diff in entries))
        for j in labels:
            occ[j] += len(entries)
        for x in plus:
            sums[x] += scalar
        for x in minus:
            sums[x] -= scalar
    assert sums[-1] == 1 and all(not v for j, v in sums.items() if j > 0)
    m = 1 << (8*n-1).bit_length()
    nvars = 2*(2*n*n+(n+1)*blocks*m*(2*m.bit_length()-3))
    assert len(occ) == max(occ) == nvars and max(occ.values()) <= 3*160
    assert hi <= 2**(n+1)
    print("n, blocks, variables, clauses, peak occurrence, mass, max coefficient",
          n, blocks, nvars, count, max(occ.values()), mass, hi)
    if blocks < 10:
        cols = {}
        for c, clause in proof(n, blocks):
            key = tuple(sorted(clause))
            assert key not in cols
            cols[key] = c
        assert len(cols) == count and sum(map(abs, cols.values())) == mass


if __name__ == "__main__":
    for scale in (1, 2, 3):
        check(scale, 2)
    check(1, 512)
    print("distinct local truth tables", table.cache_info().currsize)
