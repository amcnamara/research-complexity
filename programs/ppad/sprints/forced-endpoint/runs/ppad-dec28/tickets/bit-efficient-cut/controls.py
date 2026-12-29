"""Finite structural checks. Run with python3 -B controls.py."""
from collections import Counter
from itertools import permutations, product
from math import prod


def delay():
    """All dirty workspaces, all three gate orders, two colours and 27 arrays."""
    q, T = 3, 3
    L = 4*(T + q + 1)
    arrays = list(product(range(q), repeat=3))
    totals = Counter()
    for order, c in product(permutations(range(3)), range(2)):
        N = 4
        # Permutations also on dirty data. An inverse order is required.
        ops = [lambda z: (z+1) % N, lambda z: z ^ 1, lambda z: 3*z % N]
        ops = [[ops[k](z) for z in range(N)] for k in order]
        W = lambda z: (z+1)*L
        code = lambda p, i, z: (c if p == 'E' else 0, p, i, z)

        def move(state, direction):
            colour, p, i, z = state
            length = dict(A=T, H=W(z), B=T, E=q)
            if p not in length or i >= length[p] or colour != code(p, i, z)[0]:
                return state
            if direction == -1:
                if i == 0:
                    p = dict(A='E', H='A', B='H', E='B')[p]
                    i = length[p]
                i -= 1
            if p in 'AB':
                op = ops[i] if p == 'A' else ops[T-1-i]
                z = op[z] if (p == 'A') == (direction == 1) else op.index(z)
            if direction == 1:
                i += 1
                if i == length[p]:
                    p, i = dict(A='H', H='B', B='E', E='A')[p], 0
            return code(p, i, z)

        source = code('A', 0, 0)
        sink = code('E', q-1, 0)
        for x in product(range(2), 'AHBE?', range(N*L+2), range(N)):
            y = move(x, 1)
            assert move(y, -1) == x and move(move(x, -1), 1) == x
            assert (y == source) == (x == sink)
            totals['macro words'] += 1
        path = [source]
        while path[-1] != sink:
            path.append(move(path[-1], 1))
            assert len(path) <= 2*T+N*L+q
        a = path[T][3]
        assert len(path) == 2*T + W(a) + q
        assert path[-1][0] == c
        copies = {tuple(tuple(int(p == 'E' and i == j) for j in theta)
                        for _, p, i, _ in path) for theta in arrays}
        assert len({x[:-q] for x in copies}) == 1
        assert len({x[-q:] for x in copies}) == q**3
        for D in (1, 3, 8):
            R = 2*D+5
            h = 1+R*T
            e = h+R*W(a)
            s = e+R*T
            t = 1+R*(len(path)-1)
            assert s == t-R*(q-1)
            # Full word at C and L comes from the left, at M from the right.
            for i in range(t+1):
                quotient = (i-h)//(R*L)-1
                if i >= e:
                    assert quotient == a
                else:
                    k = max(h, i+1)
                    assert i < k < t and h <= k <= e
                    x, slot = divmod(k-1, R)
                    assert path[x+int(slot > D+2)][3] == a
                totals['indices'] += 1
    return totals


def join(unique):
    """All full histories, including all orientations of disconnected paths."""
    graph = set()
    leaves = {}
    orientations = set()

    def attach(prefix, reverse):
        d = len(prefix)
        # Every third stage varies by the observed colours, never by sign.
        b = (d+sum(x & 1 for x in prefix)) % 2
        # Zero is distinguished, two disconnected loops and one isolate.
        ends = [2+b] if unique else [2+b, 4+b, 6+b]
        edges = [(0, 1), (1, ends[0]), (8, 8), (9, 9)]
        if not unique:
            edges.append((ends[1], ends[2]))
        for x, y in edges:
            if reverse:
                x, y = y, x
            graph.add(((prefix, x), (prefix, y)))
        for v in ends:
            sink = (v != 4+b) != reverse
            child = prefix+(v,)
            parent_node = prefix, v
            if d == 3:
                leaves[parent_node] = sum(w & 1 for w in child) % 2
            else:
                edge = (parent_node, (child, 0))
                graph.add(edge if sink else edge[::-1])
                orientations.add((reverse, sink))
                attach(child, not sink)

    attach((), False)
    indeg, outdeg = [Counter(e[k] for e in graph) for k in (1, 0)]
    assert max(indeg.values()) == max(outdeg.values()) == 1
    assert {v for v in indeg.keys() | outdeg.keys() if indeg[v] != outdeg[v]} == (
        {((), 0)} | leaves.keys())
    assert len(leaves) == (1 if unique else 3**4)
    assert len(set(leaves.values())) == 1
    if not unique:
        assert len(orientations) == 4
    return len(leaves)


def moments():
    """All sign vectors through length nine. Only an algebra check."""
    checks = 0
    for t in range(1, 10):
        for signs in product((1, -1), repeat=t):
            expansion = sum(prod(v for v, flag in zip(signs, mask) if flag)
                            for mask in product(range(2), repeat=t))
            assert expansion == 2**t * int(all(v == 1 for v in signs))
            checks += 1
    return checks


if __name__ == "__main__":
    print(dict(delay()))
    print("complete histories", join(True), join(False))
    print("moment identities", moments())
