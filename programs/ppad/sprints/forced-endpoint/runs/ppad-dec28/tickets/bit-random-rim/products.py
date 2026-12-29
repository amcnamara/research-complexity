"""Check the honest product restrictions and the common query experiment."""
from itertools import combinations, product
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]
PARENT = HERE.parent / 'bit-recoded-rim'
BASE = 'ec5fe6f210eba371b7b05dde9d4431155740303f'
for name in ('recipes.py', 'cover.py'):
    path = PARENT / name
    assert path.read_bytes() == subprocess.check_output(
        ['git', 'show', BASE+':'+str(path.relative_to(ROOT))], cwd=ROOT)
sys.dont_write_bytecode = True
sys.path.insert(0, str(PARENT))
from recipes import Family, NEGATIVE, THROUGH  # noqa: E402
from cover import ROWS, numbered  # noqa: E402


class Products(Family):
    def delta(self, x):
        # Replaces the edge parity in the two proposal rules and in change 3.
        return self.shore(x, False) & self.shore(x, True)

    def shift(self, X, Y, degree):
        if degree == 3:
            return super().shift(X, Y, degree)
        assert degree == 2
        # U, W, Q only. Keep both T fields unchanged throughout the cube.
        masks = [0]*len(self.lens)
        for j in (4, 5, 7):
            masks[j] = (1 << self.lens[j])-1
        return X, Y ^ (X & (self.pack(*masks) << 4))


def graph_check():
    # Use one edge. Omit only Q,T which neither map uses and both copy.
    g = Products(2, [(0, 1)])
    names = [i for i in range(g.m) if not 3 <= i < 6]
    verts = [sum(1 << j for k, j in enumerate(names) if a >> k & 1)
             for a in range(1 << len(names))]
    succ, pred = ({v: g.proposal(v, p) for v in verts} for p in [False, True])
    assert pred[0] == pred[1] == 0 and succ[0] == 1
    for u, v in succ.items():
        if u != v and pred[v] == u:
            assert max(u, v) < g.N
    caps = []
    mode = {g.m-i for i in range(3, 8)}
    for table in (succ, pred):
        dep = [set() for _ in range(g.m)]
        for v, w in table.items():
            for j in names:
                for i in numbered(w ^ table[v ^ (1 << j)]):
                    dep[i].add(j)
        caps.append((max(map(len, dep)), max(len(a-mode) for a in dep)))
    assert caps == [(11, 6), (11, 6)]
    print('representative vertices', len(verts), 'combined and dedicated caps', caps)


def independence(g, x):
    return all(not (x >> u & x >> v & 1) for u, v in g.edges)


def rows(g, degree):
    total = 0
    for r, row in enumerate(ROWS):
        if degree == 2 and r in THROUGH:
            continue
        # z is fixed at zero. Actual recomputes all 72 labels from the real
        # corner, neighbours and mutual proposals. The sign is also checked.
        table = [g.sample(r, x, 0, degree) for x in range(1 << g.n)]
        word = table[0][0]
        flips = [word ^ table[1 << i][0] for i in range(g.n)]
        assert len(set(flips)) == g.n and all(t.bit_count() == 1 for t in flips)
        for x, (address, full, labels, good) in enumerate(table):
            ok = independence(g, x)
            assert good and full == (ok ^ (r in NEGATIVE))
            assert address ^ word == sum(flips[i] for i in numbered(x))
            assert labels ^ table[0][2] == (0 if ok else row)
            assert labels & ~row == table[0][2] & ~row
        assert any(not independence(g, x) for x in range(1 << g.n))
        total += len(table)
    print('row cap', degree, 'true full-word tests', total)


def induced(g, early):
    pairs = []
    banned = {0}  # optional star hub
    for u, v in g.edges:
        if (u in early) == (v in early) or {u, v} & banned:
            continue
        pairs.append((u, v) if u in early else (v, u))
        for a, b in g.edges:
            if a in (u, v) or b in (u, v):
                banned.update((a, b))
    vertices = {v for pair in pairs for v in pair}
    assert len(vertices) == 2*len(pairs)
    assert {frozenset(e) for e in g.edges if set(e) <= vertices} == set(map(frozenset, pairs))
    return pairs


def queries(g):
    sizes = {}
    tests = 0
    for prefix in combinations(range(g.n), g.n//2):
        pairs = induced(g, set(prefix))
        k = len(pairs)
        assert k
        sizes[k] = sizes.get(k, 0) + 1
        for data, j in product(range(1 << k), range(k)):
            x = (1 << pairs[j][1]) | sum(1 << pairs[i][0] for i in numbered(data))
            assert independence(g, x) == (not (data >> j & 1))
            tests += 1
    print('balanced cuts by retained size', sizes, 'queries', tests)


if __name__ == '__main__':
    graph_check()
    cycle = [(u, 4+v) for u in range(4) for v in (u, (u+1) % 4)]
    # Vertex zero is connected to every opposite vertex.
    graph = Products(8, cycle+[(0, 6), (0, 7)])
    for cap in (2, 3):
        rows(graph, cap)
    queries(graph)
