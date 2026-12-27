"""Exact graph and DNF constructions for the depth-four comparison.

Run without arguments for structural and finite checks. The DNF is a stream
of tuples of (zero-based variable index, required bit). No truth-table list
is needed by the construction. Tests use only the Python standard library.
"""

from collections import Counter
from itertools import combinations, product
from math import comb, perm


def step(t, cell, port):
    x, y = divmod(cell, t)
    direction = 1 if port < 4 else -1
    extra = (port % 4) // 2
    if port % 2 == 0:
        x = (x + direction * (2 * y + extra)) % t
    else:
        y = (y + direction * (2 * x + extra)) % t
    return x * t + y


def base(t):
    """Four forward ports per cell. Keep loops and multiplicities here."""
    return [(i, step(t, i, j)) for i in range(t * t) for j in range(4)]


def edge(a, b):
    return (a, b) if a < b else (b, a)


def graph(t, cubic):
    if cubic:
        cycles = [edge(8*i+j, 8*i+(j+1) % 8)
                  for i in range(t*t) for j in range(8)]
        matching = [edge(8*i+j, 8*step(t, i, j)+4+j)
                    for i in range(t*t) for j in range(4)]
        return 8*t*t, sorted(cycles + matching)
    simple = {edge(i, j) for i, j in base(t) if i != j}
    inside = [(4*i+j, 4*i+k) for i in range(t*t)
              for j, k in combinations(range(4), 2)]
    between = [(4*i+a, 4*j+b) for i, j in simple for a in range(4) for b in range(4)]
    return 4*t*t, sorted(inside + between)


def dimensions(m):
    ell = (2*m*m-1).bit_length()
    size = 1 << ell
    return size, ell, size + m*ell


def choose(length, cubic):
    """Last feasible order, without assuming that the edge counts increase."""
    result = None
    t = 3
    # In the clique case the connected simple base has at least t*t-1 edges.
    while 2*(12*t*t if cubic else 22*t*t-16)**2 <= length:
        if cubic:
            m = 12*t*t
        else:
            simple = {edge(i, j) for i, j in base(t) if i != j}
            m = 6*t*t + 16*len(simple)
        k = dimensions(m)[2]
        if k <= length:
            result = t, length-k
        t += 1
    if result is None:
        raise ValueError("word length below the constructed sequence")
    t, pad = result
    n, edges = graph(t, cubic)
    assert dimensions(len(edges))[2] + pad == length
    return t, n, edges, pad


def guards(first, p, i=1, prefix=()):
    """Internal nodes 1..p in heap order, one fresh bit apiece."""
    if i > p:
        yield prefix
    else:
        for b in (0, 1):
            yield from guards(first, p, 2*i+b, prefix+((first+i-1, b),))


def injections(size, d, prefix=()):
    if len(prefix) == d:
        yield prefix
    else:
        for value in range(size):
            if value not in prefix:
                yield from injections(size, d, prefix+(value,))


def terms(n, edges, pad):
    m = len(edges)
    size, ell, k = dimensions(m)

    def address(e, a):
        return tuple((size+e*ell+j, (a >> j) & 1) for j in range(ell))

    for i, j in combinations(range(m), 2):
        for a in range(size):
            term = address(i, a) + address(j, a)
            if (i, j, a) == (0, 1, 0):
                for path in guards(k, pad):
                    yield term + path
            else:
                yield term
    for v in range(n):
        roles = [e for e, ends in enumerate(edges) if v in ends]
        for loc in injections(size, len(roles)):
            fixed = tuple(lit for e, a in zip(roles, loc) for lit in address(e, a))
            for bits in product((0, 1), repeat=len(roles)):
                if sum(bits) % 2 != int(v == 0):
                    yield fixed + tuple(zip(loc, bits))


def dnf(length, cubic=False):
    _, n, edges, pad = choose(length, cubic)
    yield from terms(n, edges, pad)


def graph_checks():
    # The projection on cells, independently of the spectral proof.
    for t in range(3, 5):
        edges = base(t)
        for mask in range(1, 1 << (t*t-1)):  # represent one side modulo complement
            boundary = sum(((mask >> i) ^ (mask >> j)) & 1 for i, j in edges)
            assert boundary >= 4
            assert 20*boundary >= 7*min(mask.bit_count(), t*t-mask.bit_count())
    print("all nontrivial base cuts modulo complement for sides 3 and 4")

    for t in range(3, 15):
        cells = range(t*t)
        for i in cells:
            for j in range(8):
                assert step(t, step(t, i, j), (j+4) % 8) == i
        for cubic in (False, True):
            n, edges = graph(t, cubic)
            degrees = Counter(x for e in edges for x in e)
            assert len(set(edges)) == len(edges) and all(0 <= a < b < n for a, b in edges)
            assert set(degrees) == set(range(n)) and min(degrees.values()) >= 3
            if cubic:
                assert max(degrees.values()) == 3 and len(edges) == 12*t*t
            else:
                assert max(degrees.values()) <= 35
        # Outside a single split cycle every intact cycle has color zero.
        # Enumerate complementary cases by taking the outside to be zero.
        patterns = {tuple(j for j in range(4) if step(t, i, j) == i) for i in cells}
        for loops in patterns:
            for mask in range(1, 255):
                colors = [(mask >> j) & 1 for j in range(8)]
                internal = sum(colors[j] != colors[j-1] for j in range(8))
                matching = sum((colors[j] != colors[j+4]) if j in loops
                               else colors[j]+colors[j+4] for j in range(4))
                assert internal + matching >= 3
        # With a different rotation one loop could occupy adjacent ports.
        assert step(t, 0, 0) == 0
        wrong = (0, 4, 1, 5, 2, 6, 3, 7)
        assert sum((wrong[j] in (0, 4)) != (wrong[j-1] in (0, 4)) for j in range(8)) == 2
    print("both graph families and every single-split pattern, sides 3..14")
    print("adjacent inverse ports at the origin would duplicate an edge and allow a 2-cut")


def length_checks():
    for cubic, t, d in [(False, 30, 35), (True, 7, 3)]:
        n, edges = graph(t, cubic)
        k = dimensions(len(edges))[2]
        assert n > 100*d
        for length in (k-1, k, k+1):
            j, order, chosen, pad = choose(length, cubic)
            next_k = dimensions(len(graph(j+1, cubic)[1]))[2]
            assert dimensions(len(chosen))[2]+pad == length < next_k < (5*d*order)**2
            print("cubic" if cubic else "cliques", "K", length, "side", j,
                  "n", order, "m", len(chosen), "pad", pad)
    for p in range(11):
        paths = list(guards(0, p))
        assert len(paths) == p+1 and max(map(len, paths)) == p.bit_length()
        assert {j for path in paths for j, _ in path} == set(range(p))
        for x in range(1 << p):
            assert sum(all((x >> j) & 1 == b for j, b in path) for path in paths) == 1
    print("all guard assignments, padding 0..10")


def tiny_table():
    # Deliberately small encoding control, not an expander hypothesis.
    edges = [(0, 1), (1, 2)]
    size, ell, k = dimensions(2)
    assert (size, ell, k) == (8, 3, 14)
    pad = 2
    terms_list = list(terms(3, edges, pad))
    assert len(terms_list) == comb(2, 2)*size + 2*size + 2*perm(size, 2) + pad
    assert all(len(dict(term)) == len(term) for term in terms_list)
    assert {j for term in terms_list for j, _ in term} == set(range(k+pad))
    masks = [(sum(1 << j for j, _ in term), sum(b << j for j, b in term))
             for term in terms_list]
    assert len(set(masks)) == len(masks)
    counts = Counter()
    for word in range(1 << (k+pad)):
        a, b = (word >> size) % size, (word >> (size+ell)) % size
        x, y = (word >> a) & 1, (word >> b) & 1
        # Collision replaces the middle-vertex test when roles coincide.
        expected = (a == b) + (x == 0) + (y == 1) + (a != b and x != y)
        actual = sum(word & mask == value for mask, value in masks)
        assert actual == expected
        counts[actual] += 1
    assert min(counts) == 1 and max(counts) > 1
    print("two-edge encoding with two padding bits, count histogram", dict(sorted(counts.items())))


if __name__ == "__main__":
    graph_checks()
    length_checks()
    tiny_table()
