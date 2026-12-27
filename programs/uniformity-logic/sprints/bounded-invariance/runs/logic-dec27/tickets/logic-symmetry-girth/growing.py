"""Check a positive example and the large tree-ball regime for growing.md."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import sys
from arms import cubic
from caps import distances, edge, long_cycles, root_graph

# Published simultaneous two-name refinement at 19d696ed377e8dfcbc99e6f085cee1feb6da1e44.
sys.dont_write_bytecode = True
source = Path(__file__).resolve().parents[1] / "logic-synth-degree"
assert sha256((source / "local.py").read_bytes()).hexdigest() == (
    "5bc444abc1b08c1b4d0560a7a9c616f12e87e85cb952ab5f198fb6e98cd1cc8d")
sys.path.insert(0, str(source))
from local import signatures


def guard(g):
    assert cubic(g) and long_cycles(g, max(3, len(g).bit_length()))


def marked(g, root):
    def swap(x):
        return root if x == 0 else 0 if x == root else x
    return {swap(x): {swap(y) for y in row} for x, row in enumerate(g)}


def pair(g, h, q, slow=False):
    # Count color frequencies only to test presence outside a closed
    # neighborhood in linear time per round at fixed rank.
    a = [{x: int(x == 0) for x in t} for t in (g, h)]
    for _ in range(q):
        ids, out = {}, []
        for t, c in zip((g, h), a):
            counts = Counter(c.values())
            d = {}
            for x, row in t.items():
                adjacent = [c[y] for y in row]
                block = adjacent+[c[x]]
                far = frozenset(j for j in counts if counts[j] > block.count(j))
                k = c[x], frozenset(adjacent), far
                d[x] = ids.setdefault(k, len(ids))
            out.append(d)
        a = out
    if slow:
        # Check the complete joint partition up to renaming of colors.
        b = signatures(g, h, {0}, q)
        matches = {(a[i][x], b[i][x]) for i, t in enumerate((g, h)) for x in t}
        assert len(matches) == len({x for x, _ in matches}) == len({x for _, x in matches})
    return a[0][0] == a[1][0] and set(a[0].values()) == set(a[1].values())


def small():
    g = root_graph(12, [(i, (i+1) % 12) for i in range(12)] +
                   [(1, 7), (9, 6), (11, 2), (4, 8), (10, 3), (0, 5)])
    guard(g)
    depths = []
    for x in range(len(g)):
        d = distances(g, x)
        depths.append(min(t for u, t in d.items() if all(d[v] <= t for v in g[u])))
    assert depths == [3]*4+[2]*6+[3]*2
    assert not pair(marked(g, 0), marked(g, 4), 6, slow=True)
    print("early terminal from", [x for x, d in enumerate(depths) if d == 2])


# Cyclic copies of the 14-vertex incidence graph. Entries give the shift
# on the three edges per left vertex, in offset order 0, 1, 3.
shifts = {
    19: [18, 6, 2, 6, 3, 17, 14, 12, 2, 3, 13, 0, 3, 18, 13, 12, 14, 9, 18, 16, 5],
    37: [19, 11, 17, 9, 18, 35, 12, 15, 8, 14, 4, 23, 4, 23, 12, 8, 2, 21, 25, 6, 28],
    41: [4, 2, 32, 38, 22, 13, 25, 19, 18, 9, 16, 24, 39, 14, 7, 17, 39, 37, 26, 19, 25],
    293: [71, 256, 85, 157, 46, 231, 16, 119, 273, 75, 117, 160, 241, 233, 86,
          171, 121, 260, 22, 262, 73],
}


def large(q, sizes):
    g, reps = [], []
    for p in sizes:
        b = len(g)
        g.extend(set() for _ in range(14*p))
        reps.extend(range(b, b+14*p, p))
        for i in range(7):
            for j, d in enumerate((0, 1, 3)):
                for a in range(p):
                    edge(g, b+i*p+a, b+(7+(i+d) % 7)*p+(a+shifts[p][3*i+j]) % p)
        assert len(distances(g, b)) == 14*p
    n = len(g)
    assert n >= 2**(2*q+4) >= sum(3**i for i in range(q+2))+5
    guard(g)
    fixed = marked(g, 0)
    for x in reps:
        ball = distances(g, x, q+1)
        assert len(ball) == 3*2**(q+1)-2
        assert sum(len(g[u] & ball.keys()) for u in ball) == 2*(len(ball)-1)
        assert pair(fixed, marked(g, x), q, slow=(q == 2))
    print("rank", q, "size", n, "required girth", n.bit_length(),
          "components", len(sizes), "root representatives", len(reps))


if __name__ == "__main__":
    small()
    large(2, [19])
    large(3, [37, 41])
    large(4, [293])
