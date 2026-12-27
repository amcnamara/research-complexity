"""Run python3 -B slack_checks.py. Tiny grids and actual size probes."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial
from random import Random

from compiler import path, queries, relabel, simple, write_word
from generators import degree, image
from groups import div_up, subset
from slack import Grids, act, mixed, parameters, subrank


def index(grid, axis, g):
    """Inverse of representative on a marked row or column, for test use."""
    pos = grid.positions(g, axis)
    start, rem = divmod(subrank(grid.ell, pos), grid.batch)
    assert not rem
    block = start + sum(div_up(comb(grid.ell, j), grid.batch) for j in range(len(pos)))
    bits = f"{g:0{grid.u*grid.u}b}"
    skip = {(axis*grid.ell+i)*(grid.u+1) for i in range(grid.ell)}
    return block*grid.free + int("".join(c for i, c in enumerate(bits) if i not in skip), 2)


def get(grid, outside, axis, g, gen):
    start = grid.total + (2*outside+axis)*grid.bound*grid.reps
    g2, y = grid.pair(start + index(grid, axis, g)*grid.bound + gen)
    assert g2 == g
    return y


def check_grid(grid, g):
    """Enumerate a single entire grid and check endpoint numbering on it."""
    u = grid.u
    i, a = grid.coordinate(g, 0)
    j, b = grid.coordinate(g, 1)
    root = grid.move(grid.move(g, 0, 0), 1, 0)
    assert root == grid.move(grid.move(g, 1, 0), 0, 0)
    points = {(x, y): grid.move(grid.move(root, 0, x), 1, y)
              for x in range(a) for y in range(b)}
    assert len(set(points.values())) == a*b and points[i, j] == g
    row = [points[0, y] for y in range(b)]
    marked = row + [points[x, 0] for x in range(1, a)]
    for (x, y), z in points.items():
        assert grid.coordinate(z, 0) == (x, a) and grid.coordinate(z, 1) == (y, b)
        assert grid.move(grid.move(z, 0, 0), 1, 0) == root
        assert grid.pair(z) == (z, points[x-1, y] if x and y else z)
        for axis, t in enumerate((x, y)):
            for gen in range(2):
                w = grid.outside(z, axis, gen)
                assert grid.move(w, axis, 0) == grid.outside(grid.move(z, axis, 0), axis, gen)
                if t == 0:
                    assert get(grid, 1, axis, z, gen) == w
                    v = get(grid, 0, axis, z, gen)
                    if (axis == 1 and not x) or gen >= degree(len(marked)):
                        assert v == z
                    else:
                        assert v == marked[image(len(marked), gen, marked.index(z))]
    return a, b


def local_checks():
    """Exercise both projection loads on every Boolean assignment of tiny rectangles."""
    count = 0
    for a, b in product(range(1, 4), repeat=2):
        rect = list(product(range(a), range(b)))
        hubs = [(0, j) for j in range(b)] + [(i, 0) for i in range(1, a)]
        edges = [(h, hubs[image(len(hubs), s, i)])
                 for i, h in enumerate(hubs) for s in range(degree(len(hubs)))]
        T = max(a, b)
        for bits in product((0, 1), repeat=len(rect)):
            f = dict(zip(rect, bits))
            chains = sum(f[i, j] != f[i-1, j] for i, j in rect if i and j)
            ones = sum(f[h] for h in hubs)
            minority = min(ones, len(hubs)-ones)
            compares = sum(f[x] != f[y] for x, y in edges)
            assert minority <= compares  # each hub cycle has length <= 5 here
            for axis in (0, 1):
                W = sum(f[i, j] != f[(0, j) if axis == 0 else (i, 0)] for i, j in rect)
                assert W <= T*chains + 2*T*minority
            count += 1
    return count


def orbit_checks():
    """Raw slots on the orbit of two diagonal ones at u=6. No enumeration of X."""
    grid = Grids(6, 2, 2, 2)
    orbit = [sum(1 << (35-7*i) for i in pair) for pair in combinations(range(6), 2)]
    edges = []
    for g in orbit:
        edges.append(grid.pair(g))
        for axis in range(2):
            if grid.coordinate(g, axis)[0] == 0:
                for outside, gen in product(range(2), repeat=2):
                    edges.append((g, get(grid, outside, axis, g, gen)))
    assert all(x in orbit and y in orbit for x, y in edges)
    weights = Counter(z for x, y in edges if x != y for z in (x, y))
    assert max(weights.values()) <= 2+6*grid.bound
    # Use the smallest possible integer cut over each nonconstant truth table.
    for bits in product((0, 1), repeat=len(orbit)):
        f = dict(zip(orbit, bits))
        cut = sum(f[x] != f[y] for x, y in edges)
        minority = min(sum(bits), len(bits)-sum(bits))
        assert (cut > 0) == (minority > 0)
        assert cut <= (2+6*grid.bound)*minority
    return 1 << len(orbit), min(weights[g] for g in orbit), max(weights.values())


def actual_checks():
    rng = Random(177)
    eta = Fraction(1, 2)
    ell, batch = parameters(eta)
    u = 3*ell
    assert u == 177
    grid = Grids(u, ell, batch)
    plan = mixed(u)
    assert plan.vertices == simple(u).vertices-1 and plan.slots == grid.slots
    assert plan.slots <= (1+eta)*grid.total <= factorial(plan.vertices-2)
    assert mixed(401).vertices == simple(401).vertices
    g = rng.getrandbits(u*u)
    assert grid.coordinate(g, 0)[0] and grid.coordinate(g, 1)[0]
    assert grid.pair(g)[1] != g
    for axis in (0, 1):
        z = grid.move(g, axis, 0)
        w = grid.outside(g, axis, 0)
        assert get(grid, 1, axis, z, 0) == grid.move(w, axis, 0)
        assert get(grid, 0, axis, z, 0) != z
        assert get(grid, 0, axis, z, grid.bound-1) == z
        assert grid.move(z, axis, grid.coordinate(g, axis)[0]) == g
    # Encode a real comparison in every region, nontrivial rank and modulo wrap.
    unit = grid.bound*grid.reps
    ranks = [g, grid.slots+g, factorial(plan.vertices-2)-1]
    for region in range(4):
        axis = region % 2
        ix = index(grid, axis, grid.move(g, axis, 0))
        ranks.append(grid.total + region*unit + ix*grid.bound)
    for rank in ranks:
        v = plan.vertices
        word = write_word(v, rank)
        assert queries(v, path(word), mixed) == (u, *plan.pair(rank % plan.slots))
        assert queries(v, path((2, 1)+word[2:]), mixed) is None
    print(f"u={u} actual mixed plan v={v}, ratio {plan.slots/grid.total:.6f}, "
          f"{len(ranks)} ranks and mates")


def main():
    rng = Random(2800)
    for ell in range(1, 11):
        for j in range(ell+1):
            for ix, positions in enumerate(combinations(range(ell), j)):
                assert subrank(ell, positions) == ix
                assert subset(ell, j, ix) == positions
    shapes = set()
    for ell in (1, 2, 3, 4, 5):
        u = 3*ell
        for t in (2, 3):
            grid = Grids(u, ell, t, 2)
            assert grid.h*t <= (1 << ell) + (ell+1)*t
            for _ in range(24):
                g = rng.getrandbits(u*u)
                p = rng.sample(range(u), u)
                assert act(u, g, p) == relabel(u, g, p)
                shapes.add(check_grid(grid, g))
                for axis in range(2):
                    for ix in (0, grid.reps-1, rng.randrange(grid.reps)):
                        z = grid.representative(axis, ix)
                        assert index(grid, axis, z) == ix
    assert shapes == set(product(range(1, 4), repeat=2))
    print(f"240 grids, {len(shapes)} shapes, {local_checks()} local tables")
    print("two-loop orbit: assignments, singleton low and high", orbit_checks())
    actual_checks()


if __name__ == "__main__":
    main()
