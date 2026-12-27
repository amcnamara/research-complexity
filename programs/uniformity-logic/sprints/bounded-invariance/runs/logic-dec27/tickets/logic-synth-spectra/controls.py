"""Structural checks for paths.md and supports.md. Python 3.10+ with assertions."""
from collections import Counter
from itertools import pairwise, permutations, product


def arcs(order):
    return set(pairwise(order))


def converse(edges):
    return {(y, x) for x, y in edges}


def root_path(vertices, edges):
    nxt = dict(edges)
    assert len(edges) == len(nxt) == len(converse_map := dict(converse(edges)))
    first, = set(vertices) - converse_map.keys()
    chain = [first]
    while chain[-1] in nxt:
        chain.append(nxt[chain[-1]])
        assert len(chain) <= len(vertices)
    return chain


def check_cuts(vertices, edges):
    # Existential cut checked independently over every possible unary set.
    possible = set()
    for bits in product((0, 1), repeat=len(vertices)):
        if all(bits[y] <= bits[x] for x, y in edges):
            possible.update((x, y) for x, y in edges if bits[x] > bits[y])
    assert possible == arcs(root_path(vertices, edges))


def move(table, a, b, u, v):
    """Move full diagrams including converses, leaving all other facts fixed."""
    transfer = {(a, b): (a, v), (u, v): (u, b), (a, v): (a, b), (u, b): (u, v)}
    transfer.update({(y, x): (w, z) for (x, y), (z, w) in transfer.items()})
    return [{transfer.get(edge, edge) for edge in relation} for relation in table]


def inspect(colours, table, require_joint=True):
    vertices = range(len(colours))
    first, second, _, witness = table
    roots = [arcs(root_path(vertices, rel)) for rel in (first, second)]
    adjacent = first | second | converse(first | second)
    messages = adjacent | {(x, y) for x, y in witness if x != y}

    def unary(x):
        return colours[x], tuple((x, x) in rel for rel in table)

    def diagram(x, y):
        return (unary(x), unary(y),
                tuple(((x, y) in rel, (y, x) in rel) for rel in table))

    for x, y in adjacent:
        assert {z for i, z in messages if i == x and colours[z] == colours[y]} == {y}
    realized = Counter(diagram(x, y) for x, y in product(vertices, repeat=2))
    stars = [Counter(diagram(x, y) for y in vertices if (x, y) in messages)
             for x in vertices]
    if require_joint:
        joint = {diagram(x, y) for x, y in adjacent
                 if all(pair not in rel or pair in root
                        for rel, root in zip((first, second), roots)
                        for pair in ((x, y), (y, x)))}
        assert joint == {diagram(x, y) for x, y in adjacent}
    return diagram, realized, stars


def check_splices():
    t = arcs([0, 1, 2, 3, 7, 8, 9]) | arcs([4, 5, 6, 4])
    partial = arcs([0, 1, 2, 8, 9, 4, 5, 6, 7, 3])
    colours = [0, 1, 2, 0, 0, 1, 2, 3, 4, 5]
    vertices = range(len(colours))
    diag = {(i, i) for i in vertices}
    count = changed = 0
    for s in (t, converse(t), partial):
        for rel in (s, t):
            check_cuts(vertices, rel)
        # 2 -> 3 and 6 -> 4 are private in the partially overlapping case.
        ports = (2, 3, 6, 4)
        for e_mask in range(16):
            cross = [(2, 4), (4, 2), (6, 3), (3, 6)]
            graph = {edge for j, edge in enumerate(cross) if e_mask & (1 << j)}
            for witnesses in (diag, t, converse(t), t | diag, t | {(7, 9)}):
                table = [t, s, graph, witnesses]
                typ, realized, stars = inspect(colours, table)
                assert typ(2, 3) == typ(6, 4)
                new = move(table, *ports)
                _, realized2, stars2 = inspect(colours, new)
                assert realized == realized2 and stars == stars2
                assert all(len(root_path(vertices, rel)) == len(vertices)
                           for rel in new[:2])
                if s == partial:
                    assert new[1] == s
                count += 1
                changed += graph != new[2]

    # Same joint occurrence test, equal types and silent cross pairs.
    # Wrong choice of edge on a partially shared cycle creates a second-colour cycle.
    table = [t, partial, set(), t]
    typ, old_types, old_stars = inspect(colours, table)
    assert typ(0, 1) == typ(4, 5)
    wrong = move(table, 0, 1, 4, 5)
    _, new_types, new_stars = inspect(colours, wrong, require_joint=False)
    assert (old_types, old_stars) == (new_types, new_stars)
    assert len(root_path(vertices, wrong[0])) == 10
    assert arcs([4, 1, 2, 8, 9, 4]) <= wrong[1]
    print(f"{count} valid switches, {changed} changed ordinary tables, unsafe switch reproduced")


def marks(order, graph):
    return [((y, x) in graph) for x, y in pairwise(order)] + [False]


def read_pattern(bits, p):
    """Return the unique permitted residue from the long clause, or None."""
    if not all(bits[i] == (i + 1 < len(bits) and
                           (i == 0 or (i >= p and bits[i - p])))
               for i in range(len(bits))):
        return None
    distances = [j for j in range(1, p + 1) if j < len(bits) and bits[-1 - j]]
    j, = distances
    return (1 + j) % p


def constructions(n, p, short):
    order = list(range(n))
    marked = [0] if short else list(range(0, n - 1, p))
    swapped = order.copy()
    for i in marked:
        swapped[i], swapped[i + 1] = swapped[i + 1], swapped[i]
    path = arcs(swapped)
    yield "P", path, swapped
    yield "A", path | {(0, 0)}, swapped
    if n % 2 == 0 and n >= 4:
        matched = {(i, i + 1) for i in marked}
        rest = sorted(set(order) - {x for edge in matched for x in edge})
        mid = len(rest) // 2
        matched |= set(zip(rest[:mid], rest[mid:]))
        assert short or mid >= 2
        matched |= converse(matched)
        assert len(matched) == n and set(dict(matched)) == set(order)
        yield "M", matched, [0, 2, 1] + order[3:]


def guard(graph):
    if any(x == y for x, y in graph):
        return "A"
    return "P" if graph - converse(graph) else "M"


def check_patterns():
    total = 0
    for p in range(4, 15):
        for n in range(8, 14):
            accepted = [read_pattern(bits, p) for bits in product((0, 1), repeat=n)]
            assert [r for r in accepted if r is not None] == [n % p]
        for h in (8, 11, 20):
            for n in range(2, 129):
                for kind, graph, other in constructions(n, p, n < h):
                    assert guard(graph) == kind
                    yes = marks(range(n), graph)
                    no = marks(other, graph)
                    assert yes[0] and not no[0]
                    if n >= h:
                        assert read_pattern(yes, p) == n % p
                        assert read_pattern(no, p) is None
                    total += 1
    print(f"{total} common-graph witnesses, exhaustive long patterns at sizes 8..13")


def check_hole():
    # One representative per path or matching suffices by relabeling.
    pair = {(0, 1), (1, 0)}
    assert {marks(order, pair)[0] for order in permutations(range(2))} == {True}
    for n in range(2, 9):
        for kind, graph, _ in constructions(n, 4, n < 8):
            if kind == "A":
                continue
            answers = set()
            for order in permutations(range(n)):
                bits = marks(order, graph)
                short = n == 4 and bits[0]
                long = n >= 8 and read_pattern(bits, 4) in (0, 2)
                answers.add(short or long)
            assert (len(answers) == 2) == (n in (4, 8))
    print("all traversals on path and matching representatives through 8, hole at 6")


if __name__ == "__main__":
    check_splices()
    check_patterns()
    check_hole()
