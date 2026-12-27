"""Check the local exchange proof on small triple classes with three outside colors."""
from itertools import product


def independent(columns):
    span = {0}
    for col in columns:
        if col in span:
            return False
        span |= {z ^ col for z in span}
    return True


def witness(r, parts, colors):
    z = sum(parts) - r
    # Column indices are contiguous by pair class.
    pools = [list(range(sum(parts[:i]), sum(parts[:i+1]))) for i in range(3)]
    groups = [[pool[i] for pool in pools] for i in range(z)]
    unused = [pool[z:] for pool in pools]
    moves = [0, 0]
    for group in groups:
        c = colors[group[0]]
        if any(colors[v] != c for v in group):
            continue
        spare = next(((a, j) for a, pool in enumerate(unused)
                      for j, v in enumerate(pool) if colors[v] != c), None)
        if spare is not None:
            a, j = spare
            group[a], unused[a][j] = unused[a][j], group[a]
            moves[0] += 1
        else:
            other = next(g for g in groups if sum(colors[v] != c for v in g) >= 2)
            a = next(i for i, v in enumerate(other) if colors[v] != c)
            group[a], other[a] = other[a], group[a]
            moves[1] += 1
    columns = {}
    for i, group in enumerate(groups):
        assert len({colors[v] for v in group}) > 1
        for v, a in zip(group, (1, 2, 3)):
            columns[v] = a << (2 * i)
    for i, v in enumerate(v for pool in unused for v in pool):
        columns[v] = 1 << (2 * z + i)
    assert len(columns) == len(colors) and max(columns.values()) < 1 << r
    for i in range(3):
        assert independent(columns[v] for v in columns if v not in pools[i])
        assert independent(columns[v] for v in columns if colors[v] == i)
    return moves


if __name__ == "__main__":
    cases = spare = swap = 0
    for r in range(2, 6):
        for parts in product(range(1, r), repeat=3):
            if not 0 < sum(parts) - r <= min(parts):
                continue
            for colors in product(range(3), repeat=sum(parts)):
                if max(colors.count(i) for i in range(3)) <= r:
                    x, y = witness(r, parts, colors)
                    cases += 1
                    spare += x
                    swap += y
    assert spare and swap
    print("valid inputs:", cases, "spare moves:", spare, "group swaps:", swap)
