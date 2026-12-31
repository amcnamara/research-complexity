"""Exact checks of the triple relations and the interior step in recovery."""
from itertools import combinations, product


def corners(t):
    """Compute the actual binary singles and pairs, including two spare bits."""
    width = t + 1
    bits = range(3 * width + 2)
    coords = [(i,) for i in bits] + list(combinations(bits, 2))
    vectors = {}
    for triple in product(range(width), repeat=3):
        active = {b * width + k for b, k in enumerate(triple)}
        vectors[triple] = tuple(int(active.issuperset(c)) for c in coords)
    return vectors


def representation(triple):
    """Signed unit coefficients on the seven boundary corners of an interior."""
    assert 0 not in triple
    return {c: (-1) ** (c.count(0) - 1)
            for c in product(*[(0, i) for i in triple]) if c != triple}


def add(vectors, weights):
    return tuple(sum(weights[c] * vectors[c][j] for c in weights)
                 for j in range(len(next(iter(vectors.values())))))


def replay():
    relations = coordinates = 0
    for t in range(1, 7):
        v = corners(t)
        for c in v:
            if 0 in c:
                continue
            rep = representation(c)
            assert len(rep) == 7 and sum(rep.values()) == 1
            assert add(v, rep) == v[c]
            relations += 1
            coordinates += len(v[c])

    v = corners(2)
    boundary = [c for c in v if 0 in c]
    interior = [c for c in v if 0 not in c]
    profiles = extrapolations = 0
    for selected in product((False, True), repeat=len(interior)):
        hits = boundary + [c for c, keep in zip(interior, selected) if keep]
        total = add(v, dict.fromkeys(hits, 1))
        size = len(hits)
        for c in interior:
            # From the uniform hit mean x, step to x+(x-c)/size.
            # Clear the denominator size^2 in each weight and coordinate.
            rep = representation(c)
            weights = {a: size + 1 - size * rep.get(a, 0) for a in hits}
            assert min(weights.values()) > 0 and sum(weights.values()) == size**2
            assert add(v, weights) == tuple((size + 1) * s - size * h
                                             for s, h in zip(total, v[c]))
            extrapolations += 1
        profiles += 1
    print(f"{relations} identities, {coordinates} coordinates, "
          f"{profiles} profiles, {extrapolations} positive steps")


if __name__ == "__main__":
    replay()
