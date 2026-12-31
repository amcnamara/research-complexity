"""Exact deletion test on one small digit table plus a full-grid fallback."""
from fractions import Fraction
from itertools import product
from math import comb

U = 16
TILES = range(U // 4)
PAIRS = range(U // 2)
MASK = {i: 4 for i in range(U * U)}


def add(x, y, c=1):
    for j, v in y.items():
        x[j] = x.get(j, 0) + c * v
        if not x[j]:
            del x[j]


def rank(vectors):
    basis = {}
    for row in vectors:
        x = row.copy()
        while x:
            j = min(x)
            if j not in basis:
                basis[j] = {k: Fraction(v, x[j]) for k, v in x.items()}
                break
            add(x, basis[j], -x[j])
    return len(basis)


def left(pair):
    a, b = pair[0] % 2, pair[0] // 2
    c, d = pair[1] % 2, pair[1] // 2
    return a+d, c+d, a, d, a+b, c-a, b-d


# Second inputs (x, y; 2x, 2y). Each row records coefficients of x, y.
RIGHT = [(1, 2), (1, 0), (0, -1), (1, 0), (0, 2), (1, 1), (2, 2)]
PATTERN = [(1, 0, 0, 1), (0, 0, 1, -1), (0, 1, 0, 1), (1, 0, 1, 0),
           (-1, 1, 0, 0), (0, 0, 0, 1), (1, 0, 0, 0)]


def entry(p, q, leaf, v):
    return {(4*p+2*i+r)*U+2*q+j: v[r]*PATTERN[leaf][2*i+j]
            for i, j, r in product(range(2), repeat=3) if v[r]*PATTERN[leaf][2*i+j]}


def query(a):
    for p in TILES:
        digits = [left((a[4*p+r], a[4*p+2+r])) for r in range(2)]
        for q in PAIRS:
            for leaf, v in enumerate(zip(*digits)):
                yield p, q, leaf, v


def target(a):
    return [{i*U+j: x for i, x in enumerate(a) if x} for j in range(U)]


def main():
    # Check the signed leaf decomposition for all 4^4 row tiles and both outputs.
    for block in product(range(4), repeat=4):
        a = block + (0,)*(U-4)
        for j in range(2):
            answer = {}
            for key in query(a):
                p, q, leaf, _ = key
                if p == q == 0:
                    add(answer, entry(*key), RIGHT[leaf][j])
            assert answer == target(a)[j]

    table = {}
    for p, q, leaf in product(TILES, PAIRS, range(7)):
        values = {left(pair)[leaf] for pair in product(range(4), repeat=2)}
        for v in product(values, repeat=2):
            key = p, q, leaf, v
            table[key] = entry(*key)
            assert all(abs(c) < 4 for c in table[key].values())
    # Store MASK + entry, MASK + each coordinate, and MASK once.
    stored = 1 + len(table) + U**2
    assert stored <= U**3 and stored == 1953
    base = (1, 2, 3, 1) + (0,)*(U-4)
    family = [base] + [base[:i] + (1,) + base[i+1:] for i in range(4, U)]
    assert rank([dict(enumerate(a)) for a in family]) == len(family)
    common = {key for key in query(base) if key[0] == 0}
    full, rest, demands = set(), set(), []
    local = 0
    for a in family:
        keys = set(query(a))
        assert len(keys) == 224 and common <= keys
        # Subtract the surviving mask before elimination, preserving each span.
        before = [MASK] + [table[k] for k in keys]
        after = [MASK] + [table[k] for k in keys-common]
        want = target(a)
        assert rank(before + want) == rank(before) < len(before)
        loss = rank(after + want) - rank(after)
        assert loss == U
        local += loss
        full |= keys
        rest |= keys-common
        demands += want
    assert rank(demands) == U*len(family)
    after = [MASK] + [table[k] for k in rest]
    joint = rank(after + demands) - rank(after)
    assert joint == U
    # The count and column controls from the brief at this dimension.
    h = U//2
    assert comb(U**3, 3*U) > (U**4)**U
    assert U*(U**3)**h < (U**4)**(U-h)
    print(f"storage {stored}, table list 225, deleted {len(common)}, "
          f"distinct lists {len(family)}, union {1+len(full)}, "
          f"sum of losses {local}, joint loss {joint}")


if __name__ == "__main__":
    main()
