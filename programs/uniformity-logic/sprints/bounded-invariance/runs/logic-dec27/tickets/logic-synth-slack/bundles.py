"""Exercise the two-port to eight-generator interpretation on actual graphs."""
from functools import cache
from itertools import combinations
from seam import ports


def decoded(g, k):
    # Follow the port reader as in logic-synth-degree/cells.py. Its default
    # sample equation HV=VH is deliberately absent at the port level.
    _, block = ports.reader(g, k)
    c = ports.size(k)

    def walk(a, b, steps):
        for _ in range(steps):
            a, b = b, ports.one({z for z in g[b] - {a} if g[z] != {b}})
        return b

    @cache
    def checked(root):
        links = {}
        for side, (tip, next_point) in block(root).tips.items():
            axis = int(side >= 6)
            hub = walk(tip, next_point, k)
            inward = ports.one({p for p, ds in ports.terminal_depths(g, hub, k-1).items()
                                if ds == {4 + 3*axis}})
            dest = walk(hub, inward, 2*k)
            other = block(dest)
            ports.need(other.hubs[axis] == hub)
            ports.need(other.tips[(15 if axis else 9) - side] == (next_point, tip))
            links[side] = dest
        return links

    @cache
    def group(start):
        # One allowed tuple, with eight distinct tags.
        first = block(start).color
        current = start
        roots = [None]*8
        for i in range(8):
            tag = (first+i) % 8
            ports.need(block(current).color == tag)
            roots[tag] = current
            current = checked(current)[4]
        ports.need(current == start)
        return tuple(roots)

    @cache
    def move(roots, i, side=7):
        new = checked(roots[i])[side]
        ports.need(block(new).color == i)
        return group(new)

    @cache
    def trial(start):
        roots = group(start)
        for i in range(8):
            for side in (7, 8):
                move(roots, i, side)
        for i, j in combinations(range(8), 2):
            ports.need(move(move(roots, i), j) == move(move(roots, j), i))

    votes = set()
    for f in range(len(g)):
        try:
            dirs = ports.terminal_depths(g, f, c+k)
            v = ports.one({u for u in g[f] if len(dirs[u]) >= 2})
            prev = f
            for i in range(1, c+1):
                if i == c or len(g[v] - {prev}) != 1:
                    break
                prev, v = v, ports.one(g[v] - {prev})
            ports.need(block(v).tail[i-1] == f)
            trial(v)
            votes.add(f)
        except (KeyError, ValueError):
            pass
    return votes


def controls():
    k = 18
    tags = list(range(8))*2
    h = [8*(i//8)+(i+1) % 8 for i in range(16)]
    v = list(range(16))
    v[0], v[8] = 8, 0
    assert h[v[0]] != v[h[0]]
    total = 0
    for trial in range(3):
        H, V = h.copy(), v.copy()
        if trial == 1:
            V[0], V[1] = V[1], V[0]  # Outgoing wrong tag, other bundle incoming.
        if trial == 2:
            H[7], H[15] = H[15], H[7]  # Periodic tags, wrong return root.
        graph, blocks = ports.make(tags, H, V, k=k, seed=trial+91)
        expected = {point for _, tail, _ in blocks for point in tail} if trial == 0 else set()
        assert max(map(len, graph)) == 3
        assert decoded(graph, k) == expected
        total += len(graph)
        print("trial", trial, "votes", len(expected), "vertices", len(graph))
    print("decoded first vertices", total)


if __name__ == "__main__":
    controls()
