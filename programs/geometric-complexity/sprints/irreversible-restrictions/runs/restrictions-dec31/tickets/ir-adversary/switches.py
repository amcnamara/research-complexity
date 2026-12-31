"""One tied face with independent retained-price variations and three selectors."""

from itertools import combinations, product

from levels import complete, dot, products, rank_mod


def face():
    n, good = 12, 11
    edges = list(combinations(range(n), 2))
    active = (0, 5, 6)
    fixed = sorted(set(range(good)) - set(active))
    signs = [-1 if i in (1, 2) else 1 for i in range(n)]

    def row(weights):
        return [weights.get(e, 0) for e in edges]

    def edge(i, j):
        return tuple(sorted((i, j)))

    # Retain the three mutual interactions at weight one. Adjust fields
    # using a fixed positive neighbor. The first spin controls the majority.
    original = {}
    proposed = {}
    for i, j in combinations(range(good), 2):
        original[i, j] = 10
        if i in fixed and j in fixed:
            proposed[i, j] = 10*signs[i]*signs[j]
        if i in active and j in active:
            proposed[i, j] = 10
    for i in range(5):
        original[i, good] = proposed[i, good] = 6
    for i, t in zip(active, (20, 0, -20)):
        proposed[edge(i, 10)] = t
    w0, w = row(original), row(proposed)
    # K is the span of selectors. W is their joint annihilator.
    selectors = [row({edge(i, 3): 10, edge(i, 1): -10,
                      edge(i, active[(k+1) % 3]): 1})
                 for k, i in enumerate(active)]
    probes = [row({edge(i, 10): 1}) for i in active]
    for u in selectors:
        assert dot(u, w) == dot(u, w0)
        assert all(dot(u, z) == 0 for z in probes)

    # At the tied price all activation patterns of a black box are immaterial.
    # Compare scores of every sign vector modulo simultaneous reversal.
    gradients = [products(x[:10]+(1,)+x[10:], edges)
                 for x in product((-1, 1), repeat=n-1)]
    top = max(dot(w, y) for y in gradients)
    winners = {y for y in gradients if dot(w, y) == top}
    expected = []
    for bits in product((-1, 1), repeat=3):
        x = signs[:good]
        for i, bit in zip(active, bits):
            x[i] = bit
        y = products(complete(tuple(x), 1), edges)
        assert (y in winners) == (list(bits) == sorted(bits, reverse=True))
        # Private scores have a small, nonzero cross term.
        delta = [sum(t*a for t, a in zip(bits, col)) for col in zip(*selectors)]
        for other in product((-1, 1), repeat=3):
            if other == bits:
                continue
            x2 = x.copy()
            for i, bit in zip(active, other):
                x2[i] = bit
            y2 = products(complete(tuple(x2), 1), edges)
            assert dot(delta, y) > dot(delta, y2)
        if y in winners:
            # One common scale for every selector. Unit probes are smaller.
            price = [1000*a+10*b for a, b in zip(w, delta)]
            assert min(dot(price, y)-dot(price, z) for z in gradients if z != y) > 6
            expected.append((1,) + tuple(dot(v, y) for v in probes))
    assert len(winners) == 4 and rank_mod(expected) == 4
    print(len(gradients), "gradients, 8 exposed patterns, 4 actual ties, affine rank 3")


if __name__ == "__main__":
    face()
