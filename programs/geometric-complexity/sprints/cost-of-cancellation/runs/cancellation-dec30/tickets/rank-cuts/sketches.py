"""Check common independence and both price interpolations over the rationals."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def residual(basis, x):
    for y in basis:
        c = F(dot(x, y), dot(y, y))
        if c:
            x = [a - c*b for a, b in zip(x, y)]
    return x


def orthogonal(rows):
    basis = []
    for row in rows:
        x = residual(basis, row)
        if any(x):
            basis.append(x)
    return basis


def experiment(seed, mode):
    rng = Random(seed)
    # Six pairs of labels. Encode a single with a repeated index.
    groups = [(2*i, 2*i+1) for i in range(6)]
    nuisance = [{(i, i), (i, j), (j, j)} for i, j in groups]
    nuisance += [set(product(a, b)) for a, b in combinations(groups[3:], 2)]
    cells = [set(product(a, b)) for a in groups[:3] for b in groups[3:]]
    labels = [(i, j) for j in range(12) for i in range(j+1)]
    rng.shuffle(labels)
    # Each kernel has an orthogonal basis with disjoint supports.
    pairs = list(zip(labels[::2], labels[1::2]))
    if mode == "coordinate":
        kernels = [[{x[side]: 1} for x in pairs] for side in range(2)]
    else:
        left = [{a: 1, b: 2} for a, b in pairs]
        right = [{a: 2, b: -1} for a, b in pairs]
        if mode == "overlap":
            right[:13] = left[:13]
        kernels = [left, right]

    def evaluate(kernel, support):
        return [sum(v.get(key, 0) for key in support) for v in kernel]

    z = [orthogonal(evaluate(k, s) for s in nuisance) for k in kernels]
    b = [[evaluate(k, s) for s in cells] for k in kernels]
    work = [rows.copy() for rows in z]
    kept = []
    weight = F(0)
    for j in range(len(cells)):
        # Divide by four for the normalized cell and by each basis norm squared.
        weight += min(sum(F(c*c, 4 * sum(t*t for t in vec.values()))
                          for c, vec in zip(values[j], kernel))
                      for values, kernel in zip(b, kernels))
        vectors = [residual(base, values[j]) for base, values in zip(work, b)]
        if all(map(any, vectors)):
            kept.append(j)
            for base, x in zip(work, vectors):
                base.append(x)
    assert weight <= 2 * len(kept) + sum(map(len, z))
    for base, values in zip(z, b):
        for j in kept:
            rows = [values[i] for i in kept if i != j]
            x = residual(orthogonal(base + rows), values[j])
            price = [F(c, dot(x, values[j])) for c in x]
            assert all(dot(price, y) == 0 for y in base)
            assert all(dot(price, values[i]) == (i == j) for i in kept)
    return len(kept)


if __name__ == "__main__":
    # A reading along (1,1) sees the first coordinate, but cannot independently
    # price it with the second coordinate required to receive price zero.
    assert any([1]) and not any(residual([[1]], [1]))
    for kind in ("coordinate", "rotated", "overlap"):
        counts = [experiment(i, kind) for i in range(8)]
        print(kind, "retained out of nine", counts, "unit prices", 2*sum(counts))
