"""Finite checks of the cut splice. All sides and every pairing on small graphs."""
from itertools import combinations, permutations, product

from check_exchange import ends, pointers


def crossings(edges, keep):
    return ([e for e in edges if e[0] in keep and e[1] not in keep],
            [e for e in edges if e[0] not in keep and e[1] in keep])


def splice(edges, keep, forward, inverse):
    out, into = map(set, crossings(edges, keep))
    result = [(x, y) for x, y in edges if x in keep and y in keep]
    for edge in out:
        enter = forward.get(edge)
        if enter in into and inverse.get(enter) == edge:
            result.append((edge[0], enter[1]))
    return result


def check_small(size):
    vertices = range(size)
    eligible = checked = paired = redirected = 0
    for d in range(2, size-1):
        for rest in combinations(range(1, size), d-1):
            tails = (0,) + rest
            for heads in permutations(range(1, size), d):
                edges = list(zip(tails, heads, strict=True))
                if any(x == y for x, y in edges):
                    continue
                table = pointers(size, edges)
                starts, stops = ends(table)
                if len(starts) != 2:
                    continue
                eligible += 1
                assert len(stops) == 2
                for bits in range(1, 1 << size, 2):
                    keep = {i for i in vertices if bits >> i & 1}
                    if starts | stops <= keep:
                        continue
                    out, into = crossings(edges, keep)
                    if len(out) != len(into):
                        continue
                    checked += 1
                    assert keep & starts == {0} and len(stops & keep) == 1
                    for order in permutations(into):
                        f = dict(zip(out, order, strict=True))
                        g = dict(zip(order, out, strict=True))
                        kept = splice(edges, keep, f, g)
                        assert {x for x, _ in kept} == keep.intersection(tails)
                        assert {y for _, y in kept} == keep.intersection(heads)
                        new = pointers(size, kept)
                        assert ends(new) == ({0}, keep & stops)
                        paired += 1
                        redirected += int(any(x != y for (_, x), (y, _) in f.items()))
    print(f"size={size} graphs={eligible} cuts={checked} pairings={paired} "
          f"pairings across different exterior vertices={redirected}")


def failures():
    keep = {0, 2, 3, 4}
    edges = [(0, 1), (1, 4), (5, 6), (3, 7), (7, 2), (2, 3)]
    assert ends(pointers(8, edges)) == ({0, 5}, {4, 6})
    a, b = (0, 1), (3, 7)
    x, y = (1, 4), (7, 2)
    g = {x: a, y: b}
    for f in ({a: x, b: y}, {a: y, b: x}):
        inverse = {ent: ext for ext, ent in f.items()}
        assert ends(pointers(8, splice(edges, keep, f, inverse))) == ({0}, {4})
    for f in ({a: x}, {a: x, b: x}):
        assert ends(pointers(8, splice(edges, keep, f, g))) == ({0, 2}, {3, 4})


def long_paths(n):
    # Abstract the earlier traversal by its ordinal within each half.
    length = 5 * 2**n - 3
    for bit, swap in product(range(2), repeat=2):
        def word(lane, half, pos):
            return (bit if lane or half else 0, half, lane, pos)

        def partner(edge):
            a, b = edge
            left = 1-a[2]
            return ((b[0] if left else 0, a[1], left, a[3]),
                    (b[0], b[1], 1-b[2], b[3]))

        paths = [[word(lane ^ (half & swap), half, j)
                  for half in range(2) for j in range(length)] for lane in range(2)]
        edges = [e for path in paths for e in zip(path, path[1:])]
        keep = {x for path in paths for x in path if x[2] == 0}
        out, into = crossings(edges, keep)
        assert len(out) == len(into) == swap
        f, g = ({e: partner(e) for e in group} for group in (out, into))
        result = splice(edges, keep, f, g)
        desired = [word(0, h, j) for h in range(2) for j in range(length)]
        assert len(result) == len(desired)-1
        assert set(result) == set(zip(desired, desired[1:]))
        assert (paths[0][-1] != desired[-1]) == bool(swap)
    print(f"half={length} both colours and both joins passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for size in range(4, 7):
        check_small(size)
    failures()
    for n in (0, 3, 10):
        long_paths(n)
