"""Replay the fixed three-bit examples. Run with python3 -B, assertions on."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import runpy


axes = range(3)
labels = ("000", "*01", "1*0", "01*", "111")
# Same conventions and line order for the five axioms as in the proof note.
refutation = [
    ((1, 2, 3), None), ((2, -3), None), ((-1, 3), None),
    ((1, -2), None), ((-1, -2, -3), None),
    ((1, 2), (0, 1, 3)), ((1,), (5, 3, 2)),
    ((-1, -3), (1, 4, 2)), ((-1,), (2, 7, 3)), ((), (6, 8, 1)),
]


def rows(parity, copies=1):
    triples = [a for a in product(range(2), repeat=3) if sum(a) % 2 == parity]
    triples += [(2, 0, 0), (0, 2, 0), (1, 1, 2)]
    return frozenset(tuple(x + 3*j for x in a) for a in triples for j in range(copies))


def projection(a, indices):
    return tuple(a[i] for i in indices)


def profile(A):
    return {I: Counter(projection(a, I) for a in A)
            for k in range(4) for I in combinations(axes, k)}


def key(a, label):
    return label, projection(a, [i for i in axes if label[i] != "*"])


def answer(a, b, m):
    hits = [c for c in labels if all(c[i] in ("*", str(b[i*m+a[i]])) for i in axes)]
    assert len(hits) == 1
    return hits[0]


def local_tables():
    # L, M, R on x[0],x[2],y[0],y[2],z[0]. Unused positions are zero.
    for x, u, y, v, z in [(0, 0, 0, 1, 1), (0, 0, 1, 1, 0), (1, 0, 1, 1, 0)]:
        yield (x, 0, u, y, 0, v, z, 0, 0)


def pinwheel():
    triple = ((0, 0, 0), (2, 0, 0), (0, 2, 0))
    matrix = [[key(a, answer(a, b, 3)) for b in local_tables()] for a in triple]
    names = {}
    assert ["".join(names.setdefault(k, chr(65+len(names))) for k in row)
            for row in matrix] == ["ABC", "ADD", "EEC"]
    # Every nontrivial binary split cuts one of the five pieces.
    for grid in (matrix, list(zip(*matrix))):
        for i in axes:
            assert set(grid[i]) & set(grid[(i+1) % 3] + grid[(i+2) % 3])
    # Every vector of three independent symbols for three copies is feasible.
    for choice in product(list(local_tables()), repeat=3):
        b = tuple(bit for i in axes for part in choice for bit in part[3*i:3*i+3])
        for j, part in enumerate(choice):
            for a in triple:
                assert answer(tuple(x+3*j for x in a), b, 9) == answer(a, part, 3)


def rectangle_graph(A, groups):
    """Build the actual upper DAG for m=3, with one physical sink per key."""
    B = frozenset(product((0, 1), repeat=9))
    output = {(a, b): answer(a, b, 3) for a in A for b in B}
    vertices = []
    sinks = {}

    def node(X, Y, children=(), label=None):
        assert X and Y
        if children:
            assert len(children) == 2 and len(set(children)) == 2
            for a, b in product(X, Y):
                assert any(a in vertices[v][0] and b in vertices[v][1] for v in children)
        else:
            assert all(output[a, b] == label for a, b in product(X, Y))
        vertices.append((X, Y, children))
        return len(vertices)-1

    def terminal(a, c):
        k = key(a, c)
        if k not in sinks:
            X = frozenset(r for r in A if key(r, c) == k)
            Y = frozenset(b for b in B if output[a, b] == c)
            sinks[k] = node(X, Y, label=c)
        return sinks[k]

    def bob(a, Y):
        # Binary classification by present labels on one row.
        answers = sorted({output[a, b] for b in Y})
        c = answers[0]
        leaf = terminal(a, c)
        if len(answers) == 1:
            return leaf
        tail = bob(a, frozenset(b for b in Y if output[a, b] != c))
        return node({a}, Y, (leaf, tail))

    def group(X):
        if len(X) == 1:
            return bob(next(iter(X)), B)
        a, d = X
        i, = [i for i in axes if a[i] != d[i]]
        c, = [c for c in labels if c[i] == "*"]
        Y = frozenset(b for b in B if output[a, b] != c)
        branch = node(X, Y, (bob(a, Y), bob(d, Y)))
        return node(X, B, (terminal(a, c), branch))

    def alice(parts):
        if len(parts) == 1:
            return group(parts[0])
        X = frozenset().union(*parts)
        return node(X, B, (group(parts[0]), alice(parts[1:])))

    parts = [frozenset(tuple(map(int, a)) for a in g.split()) for g in groups]
    assert Counter(a for g in parts for a in g) == Counter(A)
    root = alice(parts)
    assert vertices[root][:2] == (A, B)
    incoming = Counter(v for _, _, children in vertices for v in children)
    assert set(incoming) == set(range(root))
    assert len(sinks) == 32
    # Witness tables single out their own fiber on the entire Alice domain.
    for (c, pat), v in sinks.items():
        X, Y, _ = vertices[v]
        a = next(iter(X))
        w = tuple(int(ch) if ch != "*" else 0 for ch in c)
        b = tuple(w[i] ^ (j != a[i]) for i in axes for j in axes)
        assert b in Y and {d for d in A if output[d, b] == c} == X
    return len(vertices), sum(x-1 for x in incoming.values())


if __name__ == "__main__":
    pinwheel()
    for t in (1, 2, 3, 9):
        odd, even = (profile(rows(p, t)) for p in (1, 0))
        for I in odd:
            if len(I) < 3:
                assert odd[I] == even[I]
            assert len(odd[I]) == len(even[I]) == (1, 3*t, 6*t, 7*t)[len(I)]
    # Use a private instance of the opening control, leaving the source untouched.
    check = runpy.run_path(str(Path(__file__).resolve().parents[6] / "control.py"))["check"]
    cube = list(product(range(2), repeat=3))
    for mask in range(1, 256):
        A = [a for i, a in enumerate(cube) if mask & (1 << i)]
        p = {s: len(C) for s, C in profile(A).items()}
        assert check(A, 2)[1] == 4*p[0, 1]+6*p[1, 2]-p[1,]-1
    print("Opening control: all 255 nonempty binary supports passed")
    check.__globals__["proof"] = refutation
    for i, c in enumerate(labels):
        assert refutation[i][0] == tuple((j+1)*(-1)**int(c[j]) for j in axes if c[j] != "*")
    for parity, groups in [(1, ["100 200", "010 020", "111 112", "001"]),
                           (0, ["000 200", "020", "110 112", "011", "101"])]:
        A = rows(parity)
        assert check(A, 3) == (3584, 71)
        count, merges = rectangle_graph(A, groups)
        assert (count, merges) == (64-parity, 1-parity)
        print(f"Parity {parity}: 3584 pairs, opening 71, redesigned {count}, "
              f"32 sinks, {merges} excess incoming edges")
