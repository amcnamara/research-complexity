"""Exhaustive small grids for refinement.md, allowing arbitrary cell deletions."""
from functools import lru_cache
from itertools import product


def isolated(cell, live):
    i, j = cell
    return all(r == i or c == j for r, c in live)


def cuts(n):
    if n == 1:
        return (n,)
    return n//2, n-n//2


def grid(rows, cols):
    return frozenset(product(range(len(rows)), range(len(cols))))


def trim(rows, cols, live):
    ri = sorted({i for i, _ in live})
    cj = sorted({j for _, j in live})
    return (tuple(rows[i] for i in ri), tuple(cols[j] for j in cj),
            frozenset((ri.index(i), cj.index(j)) for i, j in live))


def refine(rows, cols, live):
    """Output instruction type, new grid, or None at a normal wide grid."""
    if min(sum(rows), sum(cols)) <= 2:
        return "finish", None
    if len(rows) < 3:
        large = rows.index(max(rows))
        split = cuts(rows[large])
        assert len(split) == 2
        new_rows = rows[:large] + split + rows[large+1:]
        return "split", (new_rows, cols,
                         frozenset((i, j) for i, j in grid(new_rows, cols)
                                   if (i-int(i > large), j) in live))
    if len(cols) < 3:
        kind, (a, b, state) = refine(cols, rows, frozenset((j, i) for i, j in live))
        return kind, (b, a, frozenset((j, i) for i, j in state))
    centers = [(i, j) for i, j in live if isolated((i, j), live)]
    assert len(centers) <= 1
    if not centers:
        return "block", None
    i, j = centers[0]
    assert live == frozenset((a, b) for a, b in grid(rows, cols) if a == i or b == j)
    if rows[i] == cols[j] == 1:
        return "block", None
    a = cuts(rows[i]) + (sum(rows)-rows[i],)
    b = cuts(cols[j]) + (sum(cols)-cols[j],)
    # Final group on each axis is the concatenated complement.
    return "center", (a, b, grid(a, b) - {(len(a)-1, len(b)-1)})


def area(state):
    rows, cols, live = state
    return sum(rows[i]*cols[j] for i, j in live)


def all_histories(g):
    on_path = set()
    types = set()

    @lru_cache(maxsize=None)
    def visit(state):
        assert state not in on_path
        on_path.add(state)
        rows, cols, live = state
        assert live and max(len(rows), len(cols)) <= 3
        assert min(rows + cols) >= 1
        assert trim(*state) == state
        kind, nxt = refine(*state)
        types.add(kind)
        if kind == "finish":
            out = (0, 0, 0)
        elif kind == "block":
            # A successful block leaves the grid unchanged. For a failed
            # one even allow any cell to be removed, including a singleton.
            options = [visit(trim(rows, cols, live - {cell})) for cell in live]
            x, y, z = (max(values) for values in zip(*options))
            out = (x, y, z+1)
        else:
            assert area(state) == area(nxt)
            x, y, z = visit(nxt)
            out = (x+int(kind == "split"), y+int(kind == "center"), z)
        on_path.remove(state)
        return out

    result = visit(((1 << g,), (1 << g,), frozenset({(0, 0)})))
    assert types == {"finish", "split", "center", "block"}
    x, y, z = result
    assert y <= 38*g and x+y <= 240*g and z <= 2200*g
    size = visit.cache_info().currsize
    visit.cache_clear()
    return size, result


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for g in (2, 3):
        print("Prefix digits, states and worst splits, centers, deletions",
              g, *all_histories(g))
