"""Finite controls for the change in interface, without a supplied partition."""

from collections import Counter
from itertools import combinations, permutations, product
from math import isqrt
from pathlib import Path
import sys

from controls_defects import attachments, four_cycles, match, nullity, pack

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "neg-chain-matching"))
from checks import probe, vertices  # noqa: E402


def images(s, cap):
    n = 2*s
    trials = attachments(s, cap)
    c, mat = pack(n, trials)
    cycles = four_cycles(c, mat)
    cells = list(product(range(n), repeat=2))
    checks = vertices(cells)
    flat = [mat[i][j] for i, j in cells]
    p = [probe(c, cells, flat, checks, k) for k in range(n*n)]
    y = [[c.either(cycles[i][j], p[i*n+j]) for j in range(n)] for i in range(n)]
    assert match(c, mat) == match(c, y)
    lost = 0
    for k, (edges, rows, cols) in enumerate(trials):
        new = {(i, j) for i, j in cells if (y[i][j] >> k) & 1}
        internal = edges & set(product(rows, cols))
        assert internal <= new <= edges
        assert nullity(n, internal) <= nullity(n, new) <= nullity(n, edges)
        lost += nullity(n, new) < nullity(n, edges)
    print('probes + four-cycles, side', n, 'trials', len(trials), 'nullity drops', lost)


def tree_list():
    n = 4
    vertices = range(n)
    cells = list(product(vertices, repeat=2))

    def code(edges):
        return sum(1 << (i*n+j) for i, j in edges)

    # Enumerate the two independent assignments, with multiplicity.
    trees = Counter()
    for f in product(vertices, repeat=n-1):
        for g in product(vertices, repeat=n):
            tree = {(0, y) for y in f}
            tree.update((i+1, y) for i, y in enumerate(f))
            tree.update((g[y], y) for y in vertices if y not in f)
            assert len(tree) == 2*n-1 and nullity(n, tree) == 0
            trees[code(tree)] += 1
    hits = []
    for m in range(n+1):
        for rows in combinations(vertices, m):
            for cols in permutations(vertices, m):
                holes = code(zip(rows, cols))
                hits.append(sum(freq for tree, freq in trees.items() if not tree & holes))
    total = sum(trees.values())
    # q=p=4, b=1. Test the unrounded product bound.
    assert min(hits)*4**7 >= total*2**3*3**4
    print('trees', len(trees), 'draws', total, 'blocks', len(hits), 'min hits', min(hits))


def planted():
    for n in range(128, 100001):
        r = (n+1)//4
        p, q = r+1, n-2*r+1
        s = (r-2)//2
        assert (p-1)*(q-1) == n*n//8 and min(p-1, q-1) == r
        assert 2*s+p+q <= n and (s-2)**2 >= min(isqrt(n), r-1)
    n, r = 128, 32
    p, q, s = r+1, n-2*r+1, (r-2)//2
    # Distinct vertex numbers on opposite shores can be paired as leaves.
    # The disjoint diagonal matching consists solely of these forced pairs.
    forced = {(i, i) for i in range(n)}
    pad = set(product(range(p), range(p, p+q)))
    start = p+q
    left, right = range(start, start+s), range(start+s, start+2*s)
    cycle = {(left[i], right[i]) for i in range(s)}
    cycle.update((left[(i+1) % s], right[i]) for i in range(s))
    special = (left[0], right[0])
    extra = sorted(set(product(left[1:], right[1:]))-cycle)[:7]
    H = forced | pad | cycle
    T = (H - {special}) | set(extra)
    assert nullity(n, H) == n*n//8+1
    assert nullity(n, T) == n*n//8+7
    # Compute J directly from common neighbor sets.
    neighbors = [{j for i, j in H if i == x} for x in range(n)]
    J = set()
    for x, y in combinations(range(n), 2):
        common = neighbors[x] & neighbors[y]
        if len(common) >= 2:
            J.update(product((x, y), common))
    assert J == pad and nullity(n, J | forced) == n*n//8
    print('planted side', n, 'ranks', nullity(n, H), nullity(n, T), nullity(n, J | forced))


if __name__ == '__main__':
    tree_list()
    planted()
    images(4, 0)
    images(5, 1)
