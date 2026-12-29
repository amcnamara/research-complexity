"""Finite controls for neighbourhoods.md. Run with python3, assertions enabled."""
from itertools import product

D, M, U, L, R, BLANK = range(6)
HEADS = D, M, U
BRANCHES = L, R


def clock(n):
    """Recursive reference order, independent of the local rewrite rules."""
    tail = (BLANK,) * n
    yield (D,) + tail
    if n:
        for suffix in clock(n - 1):
            yield (L,) + suffix
        yield (M,) + tail
        for suffix in clock(n - 1):
            yield (R,) + suffix
    yield (U,) + tail


def cell(left, q, right, reverse):
    # A missing neighbour denotes a fixed boundary, not an extra cell.
    if reverse:
        if q == BLANK and left in (M, U):
            return U
        if q == D and left in BRANCHES:
            return BLANK
        if q in BRANCHES and right == D:
            return D if q == L else M
        if q == M:
            return L
        if q == U:
            return D if right is None else R
    else:
        if q == BLANK and left in (D, M):
            return D
        if q == U and left in BRANCHES:
            return BLANK
        if q in BRANCHES and right == U:
            return M if q == L else U
        if q == D:
            return U if right is None else L
        if q == M:
            return R
    return q


def colour(b, half, lane):
    return b if half or lane else 0


def proposals(b, lanes, permutation):
    allowed = (lanes, tuple(permutation[i] for i in lanes))

    def propose(v, reverse=False):
        c, h, a, word, flags = v
        if not reverse:
            tests = [
                word[0] in HEADS + BRANCHES,
                word[-1] in (D, U, BLANK),
                a in allowed[h] and c == colour(b, h, a),
            ]
            tests.extend(
                (p in BRANCHES and q in HEADS + BRANCHES)
                or (p in HEADS + (BLANK,) and q == BLANK)
                for p, q in zip(word, word[1:])
            )
            flags = tuple(0 if ok else 1 - bit for ok, bit in zip(tests, flags, strict=True))

        padded = (None,) + word + (None,)
        result = [cell(*triple, reverse) for triple in zip(padded, padded[1:], padded[2:])]
        if not reverse and h == 0 and word[0] == U:
            h, a, result[0] = 1, permutation[a], D
        if reverse and h == 1 and word[0] == D:
            h, a, result[0] = 0, permutation.index(a), U
        return colour(b, h, a), h, a, tuple(result), flags

    return propose


def universe(n):
    # At cell zero D has code 000, thereafter BLANK has code 000.
    # Permuting symbol codes does not affect exhaustive enumeration.
    return product(range(2), range(2), range(4),
                   product(range(8), repeat=n + 1), product(range(2), repeat=n + 3))


def reference(n, b, lanes, permutation):
    for a in lanes:
        yield [(colour(b, h, j), h, j, w, (0,) * (n + 3))
               for h, j in enumerate((a, permutation[a])) for w in clock(n)]


def check(n, b):
    size = 5 * 2**n - 3
    seen = {}
    exhaustive = 0
    starts = {}
    controls = [
        ((0, 1), (0, 1, 2, 3)), ((0, 1), (1, 0, 2, 3)),
        ((0, 1), (0, 2, 1, 3)), ((0, 1), (1, 2, 0, 3)),
        ((0,), (0, 1, 2, 3)), ((0,), (1, 0, 2, 3)),
    ]
    for lanes, pi in controls:
        f = proposals(b, lanes, pi)
        paths = list(reference(n, b, lanes, pi))
        expected = {x: y for path in paths for x, y in zip(path, path[1:])}
        assert len({x for path in paths for x in path}) == len(lanes) * 2 * size
        assert paths[0][0] == (0, 0, 0, (D,) + (BLANK,) * n, (0,) * (n + 3))
        if n <= 1:
            # Test every source of a possible mutual edge, including bad flags.
            actual = {}
            for x in universe(n):
                exhaustive += 1
                y = f(x)
                if f(y, True) == x:
                    actual[x] = y
            assert actual == expected

        starts[lanes, pi] = paths[0][-1]
        for path in paths:
            assert len(path) == 2 * size
            assert path[-1][0] == b and (path[0][2] == 0 or path[0][0] == b)
            for i, x in enumerate(path):
                assert f(x) == path[min(i + 1, len(path) - 1)]
                assert f(x, True) == path[max(i - 1, 0)]
            for end in (path, path[::-1]):
                # Include the full two proposals at the boundary of the ball.
                view = tuple((x, f(x), f(x, True)) for x in end[:size - 1])
                assert seen.setdefault(end[0], view) == view

    assert starts[controls[0]] != starts[controls[1]]
    assert len(seen) == 5  # two sources and three possible sinks
    return exhaustive


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for depth in (0, 1, 2, 5, 8):
        checked = sum(check(depth, bit) for bit in (0, 1))
        print(f"depth={depth} width={4*depth+10} radius={5*2**depth-5} "
              f"graphs=12 exhaustive_vertices={checked}")
