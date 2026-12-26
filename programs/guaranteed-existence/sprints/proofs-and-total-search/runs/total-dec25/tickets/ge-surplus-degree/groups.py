"""Compile a grouped identity and evaluate every Boolean board in the small cases."""

from collections import Counter
from itertools import combinations, product
from math import ceil, comb, factorial, prod
from width import atoms


def times(*factors):
    """Lists of (sign, positive cells, negative cells), written as two bit sets."""
    for choice in product(*factors):
        s, p, q = 1, 0, 0
        for c, x, y in choice:
            s, p, q = s*c, p | x, q | y
        if not p & q:
            yield s, p, q


def grouped(n, b):
    groups = [tuple(range(a, min(n, a+b))) for a in range(0, n, b)]
    one = [(1, 0, 0)]

    def cell(i, j):
        return 1 << (i*n+j)

    def miss(i, holes):
        return [(1, 0, sum(cell(i, j) for j in holes))]

    def hit(i, holes):
        if len(holes) == 1:
            return [(1, cell(i, holes[0]), 0)]
        return one+[(-1, 0, miss(i, holes)[0][2])]

    def first(i, holes):
        return [(1, cell(i, j), miss(i, holes[:t])[0][2]) for t, j in enumerate(holes)]

    def overflow(rows, holes):
        assert len(rows) == len(holes)+1
        if len(holes) == 1:
            yield from times(*(hit(i, holes) for i in rows))
            return
        a = len(holes)//2
        sides = (holes[:a], holes[a:])
        for word in product(range(2), repeat=len(rows)):
            chosen = 0 if word.count(0) > a else 1
            keep = [i for i, j in zip(rows, word) if j == chosen][:len(sides[chosen])+1]
            factors = [miss(i, sides[0]) for i, j in zip(rows, word) if j == 1]
            factors.extend(hit(i, sides[j]) for i, j in zip(rows, word) if i not in keep)
            yield from times(overflow(keep, sides[chosen]), *factors)

    def visit(word):
        i = len(word)
        previous = [hit(k, groups[j]) for k, j in enumerate(word)]
        yield from times(*previous, miss(i, range(n)))
        for a, h in combinations(range(len(groups)), 2):
            yield from times(*previous, [(-1, 0, 0)], miss(i, range(groups[a][0])),
                             first(i, groups[a]), first(i, groups[h]))
        for a, holes in enumerate(groups):
            if word.count(a) < len(holes):
                yield from visit(word+(a,))
            else:
                rows = [k for k, h in enumerate(word) if h == a]+[i]
                yield from times(overflow(rows, holes), *(previous[k] for k in range(i)
                                                         if word[k] != a))

    return visit(())


def check(n, b, mu):
    m, N = n+1, n*(n+1)
    masks = Counter()
    empties = [((1 << n)-1) << (i*n) for i in range(m)]
    lines = empties+[sum(1 << (k*n+j) for k in range(m)) for j in range(n)]
    width = entries = 0
    for c, p, q in grouped(n, b):
        assert abs(c) == 1 and not p & q
        assert any(q & e == e for e in empties) or any((p & l).bit_count() >= 2 for l in lines)
        width = max(width, (p | q).bit_count())
        entries += 1
        masks[p, q] += c
    assert width <= n*(b+1)
    masks = {key: c for key, c in masks.items() if c}
    boards = [0]*(1 << N)
    for (p, q), c in masks.items():
        allowed = ((1 << N)-1) ^ (p | q)
        z = allowed
        while True:
            boards[p | z] += c
            if z == 0:
                break
            z = (z-1) & allowed
    assert min(boards) == max(boards) == 1

    # Verify the exact count and absence of cancellation in the signed test.
    weights = {sum(1 << ((i-1)*n+j) for j, i in enumerate(word) if i): val
               for word, val in mu.items()}
    pairing = [c*sum(v for z, v in weights.items() if z & p == p and not z & q)
               for (p, q), c in masks.items()]
    k = ceil(n/b)
    volume = prod(factorial(min(n-a, b)) for a in range(0, n, b))
    assert all(v == 0 or v == volume for v in pairing)
    assert sum(pairing) == factorial(n)
    assert sum(v != 0 for v in pairing) == factorial(n)//volume <= k**n
    cost = sum(map(abs, masks.values()))
    assert len(masks) <= cost <= entries
    if b == 1:
        count = sum(factorial(n)//factorial(a) for a in range(n+1))
        assert entries == (1+comb(n, 2))*count+sum(i*factorial(n)//factorial(n-i)
                                                   for i in range(n+1))
    print(f"n={n} b={b} degree={width} boards={len(boards)} entries={entries} "
          f"support={len(masks)} mass={cost} peak={max(map(abs, masks.values()))}")


if __name__ == "__main__":
    for n in range(1, 5):
        mu = atoms(n+1, n)
        for b in range(1, n+1):
            check(n, b, mu)
