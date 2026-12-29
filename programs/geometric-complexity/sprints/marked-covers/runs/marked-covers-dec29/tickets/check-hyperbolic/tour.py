"""A directed tour with zero integral class need not contract.

Work on RP^3 # (S^1 x S^2). No tangle drawing or recognition is needed:
replacing two paths in a ball preserves their endpoint-relative homotopy.
"""

from collections import Counter
from itertools import combinations, permutations, product

# a has order two. z has infinite order. Words multiply in path order.
A, Z = 1, 2


def inverse(x):
    return x if x == A else -x


def reduce_word(word):
    stack = []
    for x in word:
        if x == 0:
            continue
        if stack and stack[-1] == inverse(x):
            stack.pop()
        else:
            stack.append(x)
    return stack


def input_complex():
    # For each tetrahedron give vertex names and local lifts (vertex potentials).
    # Boundary of the 4-cross-polytope, subdivided and divided by antipodes.
    # A vertex names a signed nonempty face modulo overall negation.
    vertices = {}
    old = []
    for signs in product((1, -1), repeat=3):
        facet = (1,) + tuple(i * s for i, s in enumerate(signs, 2))
        for perm in permutations(facet):
            lifts = {}
            for k in range(1, 5):
                face = sorted(perm[:k], key=abs)
                sign = 1 if face[0] > 0 else -1
                v = tuple(sign * i for i in face)
                lifts[vertices.setdefault(v, len(vertices))] = 0 if sign == 1 else A
            old.append(lifts)
    assert len(vertices) == 40 and len(old) == 192
    left = old.pop(0)
    # Three successive prism layers on the tetrahedral sphere with ends identified.
    circle = []
    for layer in range(3):
        for face in combinations(range(4), 3):
            for j in range(3):
                low = {4 * layer + x: 0 for x in face[:j + 1]}
                high = {4 * ((layer + 1) % 3) + x: Z if layer == 2 else 0
                        for x in face[j:]}
                circle.append(low | high)
    right = circle.pop(0)
    assert set(left.values()) == set(right.values()) == {0}
    seam = dict(zip(right, left))
    old += [{seam.get(v, v + len(vertices)): w for v, w in t.items()} for t in circle]
    assert len({frozenset(t) for t in old}) == len(old) == 226
    # Induced transports agree on every shared oriented edge. Hence the
    # local potentials describe a single flat labeling on the entire manifold.
    transports = {}
    for t in old:
        for i, j in combinations(sorted(t), 2):
            g = reduce_word([inverse(t[i]), t[j]])
            assert transports.setdefault((i, j), g) == g
    return old


def barycentric(tets):
    indices = {}
    out = []
    for tet in tets:
        for p in permutations(tet):
            out.append(tuple(indices.setdefault(frozenset(p[:i]), len(indices))
                             for i in range(1, 5)))
    return out


def dual(tets):
    # Four neighbours indexed by the omitted vertex color.
    pending = {}
    across = [[None] * 4 for _ in tets]
    for i, t in enumerate(tets):
        for k in range(4):
            f = t[:k] + t[k + 1:]
            if f in pending:
                j, c = pending.pop(f)
                assert k == c and j != i
                across[i][k], across[j][k] = j, i
            else:
                pending[f] = i, k
    assert not pending and all(len(set(row)) == 4 for row in across)
    return across


def transition(old, i, j):
    # Prefix flag order puts exactly 24^2 small tetrahedra in each old one.
    i, j = i // 576, j // 576
    if i == j:
        return []
    U, V = old[i], old[j]
    face = U.keys() & V.keys()
    assert len(face) == 3
    choices = {tuple(reduce_word([U[v], inverse(V[v])])) for v in face}
    assert len(choices) == 1
    return choices.pop()


def directed(across, old):
    # At each dual vertex the faces missing colors 0 and 1 belong to the
    # 23 disk and those missing 2 and 3 belong to the 01 disk.
    n = 2 * len(across)
    heads, labels, disk = [None] * n, [None] * n, [None] * n
    sizes = []
    for start in range(n):
        if heads[start] is not None:
            continue
        x, size, letters = start, 0, []
        while heads[x] is None:
            i, slot = divmod(x, 2)
            j = across[i][2 * slot + size % 2]
            heads[x] = 2 * j + slot
            labels[x] = transition(old, i, j)
            disk[x] = len(sizes)
            letters.extend(labels[x])
            x = heads[x]
            size += 1
        assert x == start and size % 2 == 0 and not reduce_word(letters)
        sizes.append(size)
    assert sorted(heads) == list(range(n))
    return heads, labels, disk, sizes


def tree_tour(heads, disk, count):
    # Join disk cycles by a breadth-first tree in the contact multigraph.
    incident = [[] for _ in range(count)]
    for v in range(len(heads) // 2):
        i, j = disk[2 * v:2 * v + 2]
        assert i != j
        incident[i].append((j, v))
        incident[j].append((i, v))
    todo = [0]
    seen, switches = {0}, set()
    for i in todo:
        for j, v in incident[i]:
            if j not in seen:
                seen.add(j)
                todo.append(j)
                switches.add(v)
    assert len(seen) == count and len(switches) == count - 1
    walk = []
    x = 0
    for _ in heads:
        walk.append(x)
        y = heads[x]
        x = y ^ int(y // 2 in switches)
    assert x == 0
    return walk


def other_tour(heads):
    # Hierholzer with the SAME directed edges, but no tree restriction.
    # A fixed ordering selected after trying alternate traversal orders.
    first = [(v // 23) % 2 for v in range(len(heads) // 2)]
    used = bytearray(len(first))
    stack, finished = [-1], []
    while stack:
        v = heads[stack[-1]] // 2 if stack[-1] != -1 else 0
        if used[v] == 2:
            finished.append(stack.pop())
        else:
            stack.append(2 * v + (first[v] ^ used[v]))
            used[v] += 1
    return finished[-2::-1]


def evaluate(walk, heads, labels):
    assert sorted(walk) == list(range(len(heads)))
    assert all(heads[x] // 2 == y // 2 for x, y in zip(walk, walk[1:] + walk[:1]))
    w = reduce_word(u for x in walk for u in labels[x])
    assert w.count(A) % 2 == 0 and w.count(Z) == w.count(-Z)
    action = {A: (1, 0, 2), Z: (1, 2, 0), -Z: (2, 0, 1)}
    value = (0, 1, 2)
    for x in w:
        value = tuple(value[j] for j in action[x])
    return w, value


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    old = input_complex()
    tets = barycentric(barycentric(old))
    adjacent = dual(tets)
    heads, labels, disk, sizes = directed(adjacent, old)
    print("old tetrahedra", len(old), "maximum star",
          max(Counter(v for t in old for v in t).values()))
    print("small tetrahedra", len(tets), "disks", len(sizes),
          "arrows", len(heads), "largest disk boundary", max(sizes))
    w, image = evaluate(tree_tour(heads, disk, len(sizes)), heads, labels)
    assert w == [] and image == (0, 1, 2)
    print("tree tour", len(w), image)
    w, image = evaluate(other_tour(heads), heads, labels)
    assert w == [A, Z, A, -Z] and image == (1, 2, 0)
    assert len(reduce_word(9 * w)) == 36
    print("other directed tour", w, image)
