"""Exact signed-cube and decision-tree checks. Only the Python standard library."""

from collections import Counter
from itertools import combinations, product
from math import gcd


def bit(n, i, j):
    return 1 << (n*i+j)


def sources(n):
    for a in range(n):
        yield sum(bit(n, a, b) for b in range(n)), 0
        yield 0, sum(bit(n, b, a) for b in range(n))
    for (a, b), (c, d) in product(combinations(range(n), 2), repeat=2):
        p = bit(n, a, c) | bit(n, b, d)
        z = bit(n, a, d) | bit(n, b, c)
        yield p, z
        yield z, p


def accepts(p, z, x):
    return p & x == p and not (z & x)


def nested(n, x):
    rows = [(x >> (n*i)) & ((1 << n)-1) for i in range(n)]
    return all((a & b) in (a, b) for a, b in combinations(rows, 2))


def chips(n):
    # One weight per input. Shared tied inputs are kept once.
    weights = {}
    for i in range(n):
        rest = [r for r in range(n) if r != i]
        for u, v in product(range(1 << (n-1)), repeat=2):
            x = ((1 << n)-1) << (i*n)
            for k, r in enumerate(rest):
                x |= (2*v + ((u >> k) & 1)) << (r*n)
            w = (-1)**(u.bit_count()+v.bit_count())
            if x in weights:
                assert v == (1 << (n-1))-1 and weights[x] == w
            assert nested(n, x)
            weights[x] = w
    assert sum(weights.values()) == (-1)**(n-1)
    return weights


def leaves(n):
    """Return (ones, zeros, source) for each leaf, in zero-based coordinates."""
    def finish(is_row, a, b, losses, wins, p, z):
        # a is the final survivor. b ranges down its opposing list.
        def edge(u, v):
            return bit(n, u, v) if is_row else bit(n, v, u)

        if b < 0:
            line = sum(edge(a, j) for j in range(n))
            yield p, z, (line, 0) if is_row else (0, line)
            return
        e = edge(a, b)
        if e & (p | z):
            assert e & (p if is_row else z)
            yield from finish(is_row, a, b-1, losses, wins, p, z)
            return
        yield from finish(is_row, a, b-1, losses, wins,
                          p | e if is_row else p, z if is_row else z | e)
        other = wins[b]
        later = losses[other]
        assert other < a and b < later
        pos = edge(other, b) | edge(a, later)
        neg = edge(other, later) | e
        if is_row:
            yield p, z | e, (pos, neg)
        else:
            yield p | e, z, (neg, pos)

    def walk(i, j, row_loss, col_loss, p, z):
        if i == n:
            yield from finish(False, j, n-1, col_loss, row_loss, p, z)
        elif j == n:
            yield from finish(True, i, n-1, row_loss, col_loss, p, z)
        else:
            e = bit(n, i, j)
            assert not e & (p | z)
            yield from walk(i, j+1, row_loss, col_loss+(i,), p | e, z)
            yield from walk(i+1, j, row_loss+(j,), col_loss, p, z | e)

    yield from walk(0, 0, (), (), 0, 0)


def subsets(mask):
    x = mask
    while x:
        yield x
        x = (x-1) & mask
    yield 0


def check_tree(n):
    legal = set(sources(n))
    full = (1 << (n*n))-1
    counts = Counter()
    seen = set()
    hit = bytearray(full+1) if n <= 4 else None
    for p, z, tag in leaves(n):
        assert not (p & z) and tag in legal
        assert p & tag[0] == tag[0] and z & tag[1] == tag[1]
        assert (p, z) not in seen
        seen.add((p, z))
        counts[(p | z).bit_count()] += 1
        if hit is not None:
            for free in subsets(full ^ (p | z)):
                hit[p | free] += 1
    assert max(counts) == 3*n-2
    assert sum(count << (n*n-width) for width, count in counts.items()) == full+1
    if hit is not None:
        assert all(c == 1 for c in hit)
        if n == 2:
            assert all((p, z) in seen for p, z in legal if p and z)
    print("tree", n, "leaves", len(seen), "depths", dict(sorted(counts.items())),
          "weighted boards", len(chips(n)))


def grow(basis, vector):
    # Fraction-free elimination. Each row key denotes an input board.
    v = vector.copy()
    while v:
        k = min(v)
        if k not in basis:
            basis[k] = v
            return 1
        w = basis[k]
        a, b = w[k], v[k]
        if a != 1:
            v = {x: a*c for x, c in v.items()}
        for x, c in w.items():
            v[x] = v.get(x, 0) - b*c
            if v[x] == 0:
                del v[x]
        if a != 1 and v:
            d = gcd(*v.values())
            if d > 1:
                v = {x: c//d for x, c in v.items()}
    return 0


def ranks(n):
    full = (1 << (n*n))-1
    D = 3*n-2
    masks = set()
    for p, z in sources(n):
        left = full ^ (p | z)
        for extra in subsets(left):
            width = (p | z | extra).bit_count()
            if width <= D:
                for yes in subsets(extra):
                    masks.add((width, p | yes, z | (extra ^ yes)))
    dual = chips(n)
    for restricted in (False, True):
        boards = {x: 1 for x in range(full+1) if not restricted or nested(n, x)}
        basis = {}
        total = 0
        for limit in (D-1, D):
            for width, p, z in sorted(masks, reverse=True):
                if not (width <= limit if limit < D else width == limit):
                    continue
                total += 1
                v = {p | k: 1 for k in subsets(full ^ (p | z)) if p | k in boards}
                if limit < D:
                    assert sum(dual.get(x, 0) for x in v) == 0
                grow(basis, v)
            rank = len(basis)
            augmented = rank + grow(basis.copy(), boards)
            assert augmented - rank == int(limit < D)
            print("rank", n, "boards", len(boards), "degree", limit, "masks", total,
                  "rank", rank, "augmented", augmented)


if __name__ == "__main__":
    for size in range(1, 4):
        ranks(size)
    for size in range(1, 9):
        check_tree(size)
