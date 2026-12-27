"""A small affine instance. Enumerate local lists even for disconnected groups."""
from itertools import combinations, product

# The host is a 17-cycle with distance-two chords. Inside it 0--8 is
# a parity path. Vertices 9--16 carry independent padding incidences.
V = range(17)
edges = [(u, v) for u, v in combinations(V, 2) if v-u in (1, 2, 15, 16)]
stars = [[i for i, e in enumerate(edges) if w in e] for w in V]
path = [edges.index((i, i+1)) for i in range(8)]
core = [i for i, e in enumerate(edges) if e[0] >= 9]
assert all(len(S) == 4 for S in stars)
charge = 10


def subsets(xs):
    for l in range(len(xs)+1):
        yield from combinations(xs, l)


def bit(i):
    return 1 << i


def local(w, x, padding):
    if w == 0 or w == 8:
        optional = bit(path[0 if w == 0 else -1])
        return [0, optional] if x[w//8] else [0]
    if w < 8:
        a = bit(path[w-1])
        b = bit(path[w])
        return [a, b] if w == 4 else [0, a+b]
    return [0] + [bit(i) for i in padding]


def rank(S):
    assert S
    a = min(S)
    basis = {}
    for b in S:
        x = a ^ b
        while x:
            i = x.bit_length()
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


def boundary(block, x, pads):
    inner = sum(bit(i) for i, (u, v) in enumerate(edges) if u in block and v in block)
    lists = [local(w, x, pads.get(w, ())) for w in block]
    Z = set()
    for choice in product(*lists):
        both = union = 0
        for mask in choice:
            both |= union & mask
            union |= mask
        if inner & union == both:
            Z.add(union ^ both)
    return rank(Z)


def sides():
    # Check coherent addresses by the eight active bits and all-zero padding.
    for x in product((0, 1), repeat=2):
        solutions = []
        for bits in range(256):
            mask = sum(bit(e) for j, e in enumerate(path) if bits & bit(j))
            if all(mask & sum(bit(i) for i in stars[w]) in local(w, x, ()) for w in V):
                solutions.append(mask)
        assert len(solutions) == sum(x)
    # The no input uses slopes one precisely on the path. Moving demand
    # from the sole charge to vertex 4 uses offsets on the path from 4 to 10.
    offsets = {edges.index((w, w+1)) for w in range(4, charge)}
    for w in V:
        for mask in local(w, (0, 0), set(stars[w]) & set(core)):
            addressed = [(e in offsets) ^ (e in path and bool(mask & bit(e))) for e in stars[w]]
            assert sum(addressed) % 2 == int(w == charge)
    print("source words", 4, "global covers verified on the union of padding tuples", 1)


def groups():
    blocks = tests = 0
    for size in (1, 2, 3):
        for group in combinations(V, size):
            blocks += 1
            base = boundary(group, (0, 0), {})
            pool = [(w, e) for w in group for e in stars[w] if e in core]
            for U in subsets(pool):
                pads = {w: [e for u, e in U if u == w] for w in group}
                crosses = sum(not set(edges[e]).issubset(group) for w, e in U)
                # Coordinates stored at a group cannot depend on a permission
                # bit at a vertex not in that group.
                for x in product(*[(0, 1) if w in group else (0,) for w in (0, 8)]):
                    assert boundary(group, x, pads) == base + sum(x) + crosses
                    tests += 1
    print("groups including disconnected ones", blocks, "nonempty list and rank tests", tests)


if __name__ == "__main__":
    sides()
    groups()
