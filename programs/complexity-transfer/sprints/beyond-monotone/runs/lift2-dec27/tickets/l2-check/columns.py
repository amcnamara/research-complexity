"""Test the zero and single-cell columns of a routed, subdivided K3,3.
One bit per Alice row in each integer. Vertex IDs are consecutive integers.
"""

from collections import defaultdict, deque
from itertools import count, product


def check(q):
    edges = [(u, v) for u in range(3) for v in range(3, 6) if (u, v) != (0, 3)]
    edges += [(0, 6), (6, 3)]
    m = len(edges)
    n = q**m
    full = (1 << n) - 1

    # Row numbers are base q, edge zero in the least significant digit.
    addr = {}
    for i in range(m):
        block = q**i
        digit_zero = ((1 << block) - 1) * (full // ((1 << (block*q)) - 1))
        for j in range(q):
            addr[i, j] = digit_zero << (block*j)

    vertices = count()
    centers = {}
    groups = defaultdict(list)
    charged = []
    for v in range(7):
        star = [i for i, e in enumerate(edges) if v in e]
        for a in product(range(q), repeat=len(star)):
            w, active = next(vertices), full
            for i, j in zip(star, a):
                active &= addr[i, j]
                groups[v, i, j].append(w)
            centers[w] = v, active
            if v == 6:
                charged.append(w)

    # A wire has one public cell (None = charge) and one set of active rows.
    guest = []

    def tree(leaves, cell):
        root = next(vertices)
        if len(leaves) == 1:
            w, = leaves
            active = centers[w][1]
            guest.append((root, w, cell, active))
        else:
            h = len(leaves)//2
            active = 0
            for part in (leaves[:h], leaves[h:]):
                child, on = tree(part, cell)
                assert not active & on
                guest.append((root, child, cell, on))
                active |= on
        return root, active

    for i, (u, v) in enumerate(edges):
        for j in range(q):
            left, a = tree(groups[u, i, j], (i, j))
            right, b = tree(groups[v, i, j], (i, j))
            assert a == b == addr[i, j]
            guest.append((left, right, (i, j), a))
    root, charge_rows = tree(charged, None)
    assert charge_rows == full

    # Subdivide every guest edge. An unused chord and pendant edge meet midpoints.
    wires, mid = [], []
    for u, v, cell, active in guest:
        w = next(vertices)
        mid.append(w)
        wires.extend([(u, w, cell, active), (w, v, cell, active)])
    tip = next(vertices)
    wires.extend([(mid[1], mid[2], None, 0), (mid[0], tip, None, 0)])
    size = next(vertices)
    adj = [dict() for _ in range(size)]
    for f, (u, v, _, _) in enumerate(wires):
        assert u != v and u not in adj[v]
        adj[u][v] = adj[v][u] = f
    assert max(map(len, adj)) == 3

    # Set just the pendant tip's charge. Choose a single public path from root.
    todo, prev = deque([root]), {root: None}
    while todo:
        u = todo.popleft()
        for v in adj[u]:
            if v not in prev:
                todo.append(v)
                prev[v] = u
    assert len(prev) == size
    mask, w = set(), tip
    while w != root:
        mask.add(adj[w][prev[w]])
        w = prev[w]
    bridge = len(wires) - 1
    assert bridge in mask and any(wires[f][2] is not None for f in mask)

    def defects(column, omit_bridge=False, wrong_cell=False):
        # All zeros for column=None, one at the chosen cell otherwise.
        bad = [0] * size
        bad[tip] = full
        for f, (u, v, cell, active) in enumerate(wires):
            if wrong_cell and f == 0:
                assert cell == (0, 0)
                cell = (0, 1)
            first = full if f in mask and not (omit_bridge and f == bridge) else 0
            second = first ^ (full if cell is None or cell == column else 0)
            index = (first & ~active) | (second & active)
            ip = (first & (full ^ active)) ^ (second & active)
            assert index == ip
            bad[u] ^= index
            bad[v] ^= index
        return bad

    for column in [None, *addr]:
        src = [0] * 6 + [full]
        if column is not None:
            for v in edges[column[0]]:
                src[v] ^= addr[column]
        want = [0] * size
        for w, (v, active) in centers.items():
            want[w] = active & src[v]
        assert defects(column) == want

    # Two negative controls. Wrong cell routing is invisible on the zero column.
    assert defects(None, omit_bridge=True)[tip] == full
    assert defects(None, wrong_cell=True) == defects(None)
    # Wire zero is a leaf link. Only rows selecting its entire tuple use it.
    assert wires[0][3].bit_count() == q**(m-3)
    assert defects((0, 0), wrong_cell=True)[mid[0]] == wires[0][3]
    assert defects((0, 0))[mid[0]] == 0
    print(f'q={q}: {mid[0]} guest vertices, {len(guest)} guest edges, '
          f'{size} host vertices, {len(wires)} host edges, mask length {len(mask)}, '
          f'{n} rows x {1+q*m} columns. Both negative controls detected.')


if __name__ == '__main__':
    check(2)
    check(3)
