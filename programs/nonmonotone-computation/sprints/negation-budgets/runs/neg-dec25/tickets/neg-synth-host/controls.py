"""Finite wiring checks for the cover adapter. No matching oracle or circuit search."""
from collections import Counter, defaultdict
from itertools import product


# Split each vertex into port 0, link 0, ..., port 3. Port 0 stays
# on the original shore. The two kinds of shears differ by translation.
def network(z):
    graph = set()
    for x, y, kind in product(range(z), range(z), range(3)):
        for shore in (0, 1):
            for j in range(6):
                u = (shore, x, y, kind, j)
                v = (shore, x, y, kind, j + 1)
                graph.add((v, u) if shore ^ (j % 2) else (u, v))
        for port in range(4):
            u = (0, x, y, kind, 2 * port)
            x1 = (x + y + port) % z if port < 2 else x
            k1 = (2, 0, 1)[kind] if port == 2 else kind
            graph.add((u, (1, x1, y, k1, 2 * port)))
    return graph


def reduce_vertex(v, z):
    shore, x, y, kind, j = v
    return shore, x % z, y % z, kind, j


def reduce_edge(e, z):
    return tuple(reduce_vertex(v, z) for v in e)


def neighbors(graph):
    adj = defaultdict(set)
    for u, v in graph:
        assert u[0] ^ (u[-1] % 2) == 0 and v[0] ^ (v[-1] % 2) == 1
        adj[u].add(v)
        adj[v].add(u)
    return adj


def components(vertices, edges):
    unseen = set(vertices)
    adj = neighbors(edges)
    counts = Counter()
    while unseen:
        stack = [unseen.pop()]
        count = 0
        while stack:
            u = stack.pop()
            count += 1
            new = adj[u] & unseen
            unseen -= new
            stack.extend(new)
        counts[count] += 1
    return counts


def parity_input(edge):
    u, v = edge
    if u[0] == v[0]:  # internal path edges
        return True
    _, x, _, kind, j = u
    if kind < 2 and j in (0, 2):  # the two horizontal cycles
        return True
    if x == 0:
        return j == 4 and kind in (0, 2)
    return j == 6 and kind == 2


def paired(edge):
    u, v = edge
    if u[0] != v[0]:
        return u[-1] == 0
    return min(u[-1], v[-1]) % 2 == 1


def check_cover(z):
    base, large = network(z), network(2 * z)
    adj, lifted = neighbors(base), neighbors(large)
    assert len(adj) == 42 * z * z and max(map(len, lifted.values())) == 3
    assert Counter(reduce_edge(e, z) for e in large) == Counter(dict.fromkeys(base, 4))
    for u, vs in lifted.items():
        target = adj[reduce_vertex(u, z)]
        assert len(vs) == len(target) and {reduce_vertex(v, z) for v in vs} == target
    for graph, vertices in [(base, adj), (large, lifted)]:
        kept = {e for e in graph if paired(reduce_edge(e, z))}
        assert components(vertices, kept) == {2: len(vertices) // 2}
    small = components(adj, {e for e in base if parity_input(e)})
    big = components(lifted, {e for e in large if parity_input(reduce_edge(e, z))})
    assert small[7 * (2 * z + 1)] == 2 * z
    assert big[7 * (4 * z + 2)] == 4 * z
    assert any(k % 2 for k in small) and not any(k % 2 for k in big)
    print(f"Torus {z} to {2*z}: {len(base)} edges, component sizes {dict(small)} -> {dict(big)}")


def check_lengths():
    # P=32 is a toy kind budget. Exercise the smallest d and both ends
    # of each dyadic group, using exact integer logarithms throughout.
    P = 32
    tested = 0
    for j, d in product((96, 127, 128, 255, 511, 1023), (1, 2, 3, 4, 5, 9, 16, 37, 128)):
        i = (2 * d - 1).bit_length()
        large = P
        while large < (1 << i) * (j + 1):
            large *= 4
        copies, rem = divmod(1 << (j - 2 - i), large)
        assert copies and not rem
        for length in (1 << (j + 1), (1 << (j + 2)) - 1, 12 * (1 << j) - 1):
            ell = d * length.bit_length()
            base = P
            while 12 * base <= ell:
                base *= 4
            assert 3 * base <= ell < 12 * base and base <= large
            assert length <= 192 * 4**i * length.bit_length() * copies
            if d == 1:
                assert 3 * large > ell
            tested += 1
    print(f"{tested} rounded-length checks")


if __name__ == "__main__":
    for side in (1, 2, 4):
        check_cover(side)
    check_lengths()
