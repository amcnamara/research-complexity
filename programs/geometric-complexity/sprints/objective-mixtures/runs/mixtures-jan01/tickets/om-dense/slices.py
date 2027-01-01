"""Exact small checks of the tied-mask spaces. Standard library, no optimization."""
from itertools import combinations, product
from math import comb


def rank_mod(rows, prime=1009):
    """A nonzero minor modulo a prime is nonzero over the reals."""
    pivots = {}
    for row in rows:
        row = list(row)
        for i in range(len(row)):
            a = row[i]
            if not a:
                continue
            if i not in pivots:
                inv = pow(a, -1, prime)
                pivots[i] = [(x * inv) % prime for x in row]
                break
            row = [(x - a * y) % prime for x, y in zip(row, pivots[i])]
    return len(pivots)


def cube(r, pairs, free):
    k = 3 * r
    u = pairs + free
    assert pairs >= 1 and u <= r and k - (1 + pairs + u) >= r + 2
    words = []
    for y in product((0, 1), repeat=u):
        word = (1,) + y + tuple(1 - b for b in y[:pairs])
        words.append(word + (0,) * (k - len(word)))
    price_pairs = list(combinations(range(k), 2))
    restrictions, padded = [], []
    masks = 0
    for mask in combinations(range(k), r):
        hits = [sum(x[i] for i in mask) for x in words]
        losses = [(h - 1) * (h - 2) // 2 for h in hits]
        if not any(losses):
            restrictions.append([int(i in mask and j in mask) for i, j in price_pairs])
        if 0 not in mask and not any(u < i <= u + pairs for i in mask):
            padded.append(losses)
        masks += 1
    d = 1 + u + comb(u, 2)
    # In the fixed layer, pairs span constants and singles over the reals.
    # The independent loss columns give the opposite bound on nullity.
    assert rank_mod(padded) == d
    assert rank_mod(restrictions) == comb(k, 2) - d
    return masks, len(restrictions), len(padded)


def copies(l, extra):
    """All small literal draws, testing that tight masks determine the form."""
    n = 2 * l + 1 + extra
    words = [(1,) + x + tuple(1 - b for b in x) + (0,)
             for x in product((0, 1), repeat=l)]
    coordinates = [()] + [(i,) for i in range(n)] + list(combinations(range(n), 2))
    choices = (0, -1, *range(1, l + 1))
    count = tight = 0
    for draw in product(choices, repeat=extra):
        selected = [x[:-1] + tuple(x[j] for j in draw) for x in words]
        rows = []
        for size in (1, 2, 3):
            for mask in combinations(range(n), size):
                if all(1 <= sum(x[j] for j in mask) <= 2 for x in selected):
                    rows.append([int(all(i in mask for i in term)) for term in coordinates])
        assert rank_mod(rows) == len(coordinates) - (1 + l + comb(l, 2))
        count += 1
        tight += len(rows)
    return count, tight


if __name__ == "__main__":
    cases = [(r, m, u - m) for r in (3, 4, 5) for u in range(1, r + 1)
             for m in range(1, u + 1) if 1 + m + u <= 2 * r - 2]
    print("layer cases, masks, tight, padded", len(cases),
          *map(sum, zip(*(cube(*args) for args in cases))))
    print("literal draws, tight", *map(sum, zip(*(copies(l, 3) for l in (1, 2, 3)))))
