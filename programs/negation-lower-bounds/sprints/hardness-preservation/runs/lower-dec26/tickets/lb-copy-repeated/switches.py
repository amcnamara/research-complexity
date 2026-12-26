"""Local tests for changing physical occurrences and mixed witnesses."""
from collections import Counter
from itertools import product, permutations


def marked_cycles(parents, sites):
    # A row and a column for each label. Represent a pair by a directed arc.
    root = 0
    arcs = {}
    labels = {root}
    outward, inward = [root], [root]
    for v in range(1, len(parents)):
        outward.append(4*v)
        inward.append(4*v+1)
        labels.update((outward[v], inward[v]))
        u = parents[v]
        arcs[outward[u], outward[v]] = 0
        arcs[inward[v], inward[u]] = 0
    for v in sites:
        a, b = 4*v+2, 4*v+3
        labels.update((a, b))
        arcs[outward[v], a] = arcs[b, inward[v]] = 0
        arcs[a, b] = 1 << v

    for a in labels - {root}:
        arcs[a, a] = 0
    rows = sorted(labels)
    adj = {a: [(b, flag) for (x, b), flag in arcs.items() if a == x] for a in rows}
    assert all(adj.values())

    def extend(i, cols, mask):
        if i == len(rows):
            yield mask
            return
        for b, flag in adj[rows[i]]:
            if b not in cols:
                yield from extend(i+1, cols | {b}, mask | flag)

    masks = Counter(extend(0, set(), 0))
    assert masks == Counter(1 << v for v in sites)
    chosen = sum(1 << v for v in sites)
    for x in range(1 << len(parents)):
        assert any((x & a) == a for a in masks) == bool(x & chosen)
    return 1 << len(parents)


def clean_occurrences():
    # A layered path: state is the parity of preceding symbols. A symbol
    # can be used at either state, one occurrence per state. One closed
    # path through the root, with loops elsewhere, is a matching witness.
    # First layer starts at state zero only. Four symbols, four layers.
    words = list(product(range(4), repeat=4))
    signatures = []
    for w in words:
        state = w[0] % 2
        required = present = 0
        for j, a in enumerate(w[1:]):
            pos = 4*j+a
            present |= 1 << pos
            required |= state << pos
            state ^= a % 2
        signatures.append((present, required))
    alive = [sum((pred & sel) == bits for sel, bits in signatures)
             for pred in range(1 << 12)]
    assert max(alive) < len(words)
    assert sum(alive) == (1 << 9)*len(words)
    return len(words), len(alive), min(alive), sum(alive)//len(alive), max(alive)


def double_ring(m):
    # Two rows per group. Each row must choose its own x or y edge.
    # A filler row uses a spare column locally or in the next position.
    n = 2*m
    choices = [(2*j, 2*j+1) for j in range(n)]
    fill = [(2*j, 2*j+1, (2*j+2) % (2*n)) for j in range(n)]
    assert max(Counter(c for row in choices+fill for c in row).values()) == 3
    witnesses = []

    def search(r, assignment, cols):
        if r == 2*n:
            witnesses.append(assignment)
            return
        for c in (choices+fill)[r]:
            if c not in cols:
                search(r+1, assignment+(c,), cols | {c})

    search(0, (), set())
    assert len(witnesses) == 2**n+1
    pure = {}
    for w in witnesses:
        flags = tuple(c % 2 for c in w[:n])
        if all(flags[i] == flags[i+1] for i in range(0, n, 2)):
            pure[flags[::2]] = w
    assert len(pure) == 2**m
    # All x, then all y with the long cyclic exchange.
    union = [tuple(range(0, 2*n, 2))+tuple(range(1, 2*n, 2)),
             tuple(range(1, 2*n, 2))+tuple((2*j+2) % (2*n) for j in range(n))]
    assert all(w in witnesses for w in union)

    def matrices():
        ids = list(range(4*n))
        for w in union:
            for r in range(n, 2*n):
                a, b = ids[r], ids[2*n+w[r]]
                ids[:] = [a if x == b else x for x in ids]
        comps = sorted(set(ids))
        result = []
        for v in comps:
            pair = []
            for flag in (0, 1):
                pair.append(tuple(sum(int(ids[2*n+2*j+flag] == v)-int(ids[j] == v)
                                      for j in (2*i, 2*i+1)) % 3 for i in range(m)))
            result.append(pair)
        return result

    history = []
    while True:
        mat = matrices()
        differing = [(x, y) for x, y in mat if x != y]
        history.append((len(mat), len(differing)))
        if 4*len(differing) <= m:
            break
        def changed(bits):
            return sum(sum((a-b)*c for a, b, c in zip(x, y, bits)) % 3 != 0
                       for x, y in differing)
        key = max(pure, key=changed)
        assert 2*changed(key) >= len(differing)
        union.append(pure[key])
        assert 2*(len(mat)-len(matrices())) >= changed(key)
    assert all(any(x == y and x[i] != 0 and sum(bool(a) for a in x) == 1
                   for x, y in mat) for i in range(m))
    return len(witnesses), len(pure), history


def exceptional():
    # The two marked diagonals of a 2-by-2 block and all five other
    # edges pinned high in K3,3. Both pure doubles exist, but singleton
    # witnesses make the modular rank claim fail without its premise.
    matchings = list(permutations(range(3)))
    pins = {(i, j) for w in matchings for i, j in enumerate(w) if i == 2 or j == 2}
    counts = [sum(i < 2 and j < 2 for i, j in enumerate(w)) for w in matchings]
    assert len(pins) == 5 and sorted(counts) == [1, 1, 1, 1, 2, 2]
    # Contracted component is the whole graph. X vanishes. Lift c=1.
    z = [[1, 0, -1], [0, 1, -1], [-1, -1, 2]]
    assert all(sum(r) == 0 for r in z+list(zip(*z)))
    assert sum(z[i][j] for i in range(2) for j in range(2)) % 3 == 2
    return sorted(counts)


if __name__ == "__main__":
    checks = sum(marked_cycles(p, [i for i in range(len(p)) if s >> i & 1])
                 for p in ([0], [0, 0, 1], [0, 0, 0, 0, 1], [0, 0, 1, 1, 0, 4])
                 for s in range(1, 1 << len(p)))
    print("local OR truth table checks", checks)
    print("clean words, choices of representatives, min, mean, max", *clean_occurrences())
    for size in range(2, 7):
        print("groups, matchings, pure words, rows/bad", size, *double_ring(size))
    print("one component with hidden singletons", exceptional())
