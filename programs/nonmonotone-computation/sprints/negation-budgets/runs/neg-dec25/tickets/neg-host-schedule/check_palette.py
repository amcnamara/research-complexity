"""Exercise the concrete word, split and edge enumerations."""
from collections import Counter
from itertools import product

from palette import counts, image, layout, move, seed_edges, seed_pairs, split_edges


def matching(s, h, z, c):
    colors = s * 9**h
    for u in range(s * z**2):
        base = u * (2 * colors - 1)
        yield base + c, image(s, h, z, u, c) * (2 * colors - 1) + c
        for j in range(colors - 1):
            link = base + colors + j
            port = base + j + (j >= c)
            yield link, port
            yield port, link


def check_block(s, h, z):
    pairs, edges = counts(s, h, z)
    graph = set(split_edges(s, h, z))
    assert len(graph) == edges
    used = set()
    for c in range(s * 9**h):
        chosen = list(matching(s, h, z, c))
        assert len(chosen) == pairs
        for side in (0, 1):
            assert {x[side] for x in chosen} == set(range(pairs))
        used.update(chosen)
    assert used == graph
    # Distinct words can realize identical moves, especially at z=1.
    for u in range(s * z**2):
        targets = {image(s, h, z, u, c) for c in range(s * 9**h)}
        for b in range(h + 1):
            for w in range(9**b):
                x, y = move(w, b, z, *divmod(u // s, z))
                assert all((x * z + y) * s + t in targets for t in range(s))


def main():
    tiny = list(product(range(1, 4), range(2), range(1, 5))) + [(1, 2, 1), (2, 2, 2)]
    for params in tiny:
        check_block(*params)
    sizes = set(range(1, 513))
    # Include exact activation points and both neighboring capacities.
    for s, h, z in tiny:
        threshold = counts(s, h, z)[1] << (s + h + 1)
        for e in (threshold - 1, threshold, threshold + 1):
            blocks = {(a, b): k for a, b, k in layout(e)}
            assert (blocks.get((s, h), 0) >= z) == (e >= threshold)
            assert sum(counts(a, b, k)[1] for (a, b), k in blocks.items()) <= e
            if e <= 50000:
                sizes.add(e)
    for e in sorted(sizes):
        pairs = seed_pairs(e)
        graph = list(seed_edges(e))
        assert len(set(graph)) == len(graph) == e
        for side in (0, 1):
            degrees = Counter(x[side] for x in graph)
            assert set(degrees) == set(range(pairs))
            assert max(degrees.values()) <= 3
    print(len(tiny), "blocks with all-color coverage,", len(sizes), "exact seed lengths")


if __name__ == "__main__":
    main()
