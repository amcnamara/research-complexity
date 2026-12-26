"""Check the switch embedding against the pinned generator, using Python 3.10+."""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys

source = Path(__file__).resolve().parents[1] / "neg-host-schedule" / "palette.py"
assert sha256(source.read_bytes()).hexdigest() == (
    "09ab7d717ac7d89be2fd879b63fca66554943cb8a48e3d81a88dd0e84bb5da79"
)
sys.path.insert(0, str(source.parent))
from palette import counts, image, split_edges  # noqa: E402

S, H = 6, 2
R = S * 9**H
STRIDE = 2 * R - 1


def components(vertices, edges):
    parent = list(range(vertices))

    def find(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        parent[find(u)] = find(v)
    sizes = {}
    for x in range(vertices):
        root = find(x)
        sizes[root] = sizes.get(root, 0) + 1
    return [find(x) for x in range(vertices)], sizes


def even(vertices, edges):
    return all(not (n % 2) for n in components(vertices, edges)[1].values())


def chart(z, m, w, ports):
    k = z - m
    n = S * z**2
    base = set()
    var = {}

    def edge(x, y, l, u, v, r, word=0, key=None):
        a, b = (x*z + y)*S + l, (u*z + v)*S + r
        color = S*word + (r-l) % S
        assert image(S, H, z, a, color) == b
        ports.add((STRIDE*a + color, STRIDE*b + color))
        pair = a, b + n
        if key is None:
            base.add(pair)
        else:
            var[key] = pair

    # The two states of each row and of each column at the core grid.
    for y in range(m):
        for x in range(m):
            for t in range(2):
                edge(x, y, t, x, y, t)
                edge(x, y, t+2, x, y, t+2)
                if x:
                    edge(x, y, t, x-1, y, t, 15)
                if y:
                    edge(x, y, t+2, x, y-1, t+2, 35)
                if x == y:
                    edge(x, y, t+4, x, y, t)
                    edge(x, y, t+2, x, y, t+4)
                for j in range(2):
                    edge(x, y, t, x, y, j+2, key=(2*y+t, 2*x+j))
    # Each tail step has fixed incoming edges and a variable matching.
    for i in range(m):
        for h in range(k):
            b = (w >> h) & 1
            a = m + h
            for t in range(2):
                edge(a, i, t, a-1, i, t, 15)
                edge(a, i, t, a, i, t ^ b)
                edge(i, a, t+2, i, a-1, t+2, 35)
                edge(i, a, t+2, i, a, (t ^ b)+2)
    used = {v for pair in base for v in pair}
    for a in range(n):
        assert (a in used) == (a+n in used)
        if a not in used:
            p, s = divmod(a, S)
            x, y = divmod(p, z)
            edge(x, y, s, x, y, s)
    assert len(var) == 4*m*m and not set(var.values()) & base
    # Compare the contracted graph to the entire symbolic K_{2m,2m}.
    part, sizes = components(2*n, base)
    assert len(base) + len(sizes) == 2*n
    logical = {}
    for (l, r), (a, b) in var.items():
        assert logical.setdefault(l, part[a]) == part[a]
        assert logical.setdefault(2*m+r, part[b]) == part[b]
    assert len(set(logical.values())) == 4*m
    assert {v for v, size in sizes.items() if size % 2} == set(logical.values())
    assert all(sizes[v] == 2*z + 1 for v in logical.values())
    return base, var


def check(z, m):
    count = S * z**2
    ports = set()
    cubes = [chart(z, m, w, ports) for w in range(1 << (z-m))]
    total = 0
    # Check presence of all named ports and count the two internal paths
    # per label. Contracting each odd path preserves component parity.
    links = 0
    for u, v in split_edges(S, H, z):
        total += 1
        a, i = divmod(u, STRIDE)
        b, j = divmod(v, STRIDE)
        if i < R and j < R:
            ports.discard((u, v))
        else:
            assert a == b
            lo, hi = sorted((i, j))
            assert hi - R <= lo <= hi - R + 1
            links += 1
    assert total == counts(S, H, z)[1]
    assert not ports and links == count * 4 * (R-1)
    var = cubes[0][1]
    assert all(v == var for _, v in cubes)
    checks = 0
    for (bot, _), (other, _) in combinations(cubes, 2):
        assert even(2*count, bot | other)
        assert not even(2*count, (bot & other) | set(var.values()))
        checks += 1
    cases = 0
    for bot, _ in cubes:
        # Compare all free graphs for m=1, and a prescribed collection for m>1.
        match = {(i, i) for i in range(2*m)}
        defect = (match - {(0, 0)}) | {(0, 1)}
        sets = [set(), match, defect, set(var)] + [{e} for e in var]
        if m == 1:
            sets = [{e for i, e in enumerate(var) if b >> i & 1} for b in range(16)]
        for y in sets:
            actual = bot | {var[e] for e in y}
            expected = {(u, 2*m+v) for u, v in y}
            assert even(2*count, actual) == even(4*m, expected)
            if y in (match, defect):
                assert len(actual) + len(components(2*count, actual)[1]) == 2*count
            cases += 1
    return len(cubes), checks, cases


if __name__ == "__main__":
    all_counts = [check(z, m) for z in range(2, 7) for m in range(1, z)]
    print("grids, mask intervals, pairs, free graph checks",
          len(all_counts), *map(sum, zip(*all_counts)))
