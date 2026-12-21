"""Exact signed policy pruning, witness replay and planning lower controls."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent
repair = run_path(str(ROOT.parent / "information-dec20" / "i20-rank-repair.py"))
dot, mv, transpose, approximate, det = (
    repair[key] for key in ["dot", "mv", "transpose", "approximate", "det"])


def diff(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


def hull(vectors):
    """Two-dimensional shortcut to remove redundant points before the determinant scan."""
    order = sorted(set(vectors))
    out = set()
    for seq in [order, order[::-1]]:
        chain = []
        for v in seq:
            while len(chain) >= 2 and det((diff(chain[-1], chain[-2]), diff(v, chain[-2]))) <= 0:
                chain.pop()
            chain.append(v)
        out.update(chain)
    return sorted(out)


def prune(raw, delta):
    # Decisions store one actual action and both observation witnesses.
    vertices = hull(raw)
    if len(vertices) <= 2:
        return {v: raw[v] for v in vertices}
    witness = {diff(u, v): (u, v) for u, v in product(vertices, repeat=2)}
    pool = hull(witness)
    keep, _ = approximate(pool, lambda z: max(pool, key=lambda v: dot(z, v)), delta)
    selected = {v: raw[v] for w in keep for v in witness[w]}
    for u, v in zip(vertices, vertices[1:]+vertices[:1]):
        x, y = diff(u, v)
        for z in [(x, y), (y, -x), (-x, -y), (-y, x)]:
            values = [dot(z, w) for w in vertices]
            predicted = max(dot(z, w) for w in selected)
            assert 0 <= max(values)-predicted <= delta*(max(values)-min(values))
    return selected


def nxt(s, a, y, m):
    return (2*s+a+2*y+1) % m


def build(maps, rewards, n, delta):
    m = len(rewards)
    layers = [[{(r, F(0)): None} for r in rewards]]
    counts = [0, 0, 0]
    for _ in range(n):
        layer = []
        for s in range(m):
            raw = {}
            for a, action in enumerate(maps):
                choices = [layers[-1][nxt(s, a, y, m)] for y in range(2)]
                for children in product(*choices):
                    gains = [mv(transpose(mat), v) for mat, v in zip(action, children, strict=True)]
                    u = tuple(map(sum, transpose(gains)))
                    raw[u] = a, children
            layer.append(prune(raw, delta))
            counts[0] += len(raw)
            counts[1] += len(hull(raw))
            counts[2] += len(layer[-1])
        layers.append(layer)
    return layers, counts


def evaluate(maps, rewards, layers, i, s, z, v=None):
    """Replay a retained controller, or perform exact history-dependent search."""
    if not i:
        return rewards[s]*z[0]
    if v is not None:
        a, children = layers[i][s][v]
        return sum(evaluate(maps, rewards, layers, i-1, nxt(s, a, y, len(rewards)),
                            mv(maps[a][y], z), children[y]) for y in range(2))
    return max(sum(evaluate(maps, rewards, layers, i-1, nxt(s, a, y, len(rewards)),
                            mv(maps[a][y], z)) for y in range(2)) for a in range(2))


def control(maps, n, delta):
    rewards = [F(0), F(1), F(1, 3)]
    layers, counts = build(maps, rewards, n, delta)
    checks = losses = 0
    for i in range(n+1):
        for s in range(len(rewards)):
            for z in [(F(1), F(0)), (0, 1), (0, -1), (F(1, 2**128), -1), (-1, 1)]:
                hi = evaluate(maps, rewards, layers, i, s, z)
                lo = -evaluate(maps, rewards, layers, i, s, diff((0, 0), z))
                root = max(layers[i][s], key=lambda v: dot(v, z))
                val = evaluate(maps, rewards, layers, i, s, z, root)
                assert val == dot(root, z)
                assert 0 <= hi-val <= i*delta*(hi-lo)
                checks += 1
                losses += val < hi
    return counts+[checks, losses]


def wager(r, n):
    h = 2*r-1
    t = F(1, 4*h*n)
    def survival(k, parity):
        return sum(comb(h, j)*(1-j*t)**k for j in range(parity, h+1, 2))/2**(h-1)
    assert all(survival(j, 0) == survival(j, 1) for j in range(h))
    p, q = [survival(n, i) for i in range(2)]
    eps = F((n*t)**h, 8*4**h)
    middle = (p+q)/2
    assert p-middle >= 4*eps and middle-q >= 4*eps


if __name__ == "__main__":
    examples = []
    for k in [4, 192]:
        # At z=(1,0) the first zero has mass zero but a nonzero signed state.
        tiny = F(1, 2**k)
        examples.append([[((0, b), (tiny, 0)), ((1, -b), (0, 0))] for b in [F(-1), F(1)]])
    examples.append([[((F(1, 2), F(-1, 3)), (0, F(1, 2))), ((F(1, 2), F(1, 3)), (1, 1))],
                     [((0, 2), (-1, F(1, 5))), ((1, -2), (F(1, 4), -1))]])
    examples.append([[((F(1, 2), 0), (0, F(1, 2)))]*2]*2)
    totals = [control(maps, 4, tau) for maps in examples for tau in [F(1, 64), F(1, 5)]]
    total = tuple(map(sum, transpose(totals)))
    assert total[0] > total[1] > total[2] and total[4]
    for r in range(1, 6):
        for n in [20, 40, 60]:
            wager(r, n)
    print("raw, exact hull, pruned, controller replays, strict losses:", total)
    print("15 exact late-action wagers")
