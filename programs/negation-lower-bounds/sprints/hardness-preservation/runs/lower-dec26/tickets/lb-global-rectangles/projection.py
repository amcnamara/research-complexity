"""Check positive lifts and the need to agree on the outside matching."""
from itertools import combinations, permutations, product


def extend(core, size, rows, cols):
    row = {i for i, _ in core}
    col = {j for _, j in core}
    assert all(i < size <= a for i in row for a in rows)
    return core | set(product(row, cols)) | set(product(rows, col)) | set(product(rows, cols))


def check():
    plants = negatives = 0
    for h in range(2, 5):
        for l in range(1, h):
            m = 2*l-1
            inside = range(m)
            outside = range(m, 2*h-1)
            core = set(product(inside, repeat=2))
            choices = list(map(set, combinations(inside, l)))
            negative_core = [set(zip(inside, perm)) for perm in permutations(inside)]
            for images in permutations(outside):
                sigma = dict(zip(outside, images))
                for subset in combinations(outside, h-l):
                    rows = set(subset)
                    cols = {sigma[a] for a in outside if a not in rows}
                    for u, v in product(choices, repeat=2):
                        graph = extend(set(product(u, v)), m, rows, cols)
                        assert graph == set(product(u | rows, v | cols))
                        plants += 1
                    for cut in negative_core:
                        lifted = extend(core - cut, m, rows, cols)
                        assert lifted.isdisjoint(cut | set(sigma.items()))
                        negatives += 1
    # On two dummy positions, changing the outside permutation can let
    # an orientation restore a cell of the original missing permutation.
    restored = extend(set(), 1, {1}, {1})
    assert (1, 1) in restored
    assert restored.isdisjoint({(0, 0), (1, 2), (2, 1)})
    return plants, negatives


if __name__ == "__main__":
    print("lifted plants and negative boards:", check())
