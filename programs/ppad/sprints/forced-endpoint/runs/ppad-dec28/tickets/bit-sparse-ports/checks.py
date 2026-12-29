"""Small controls for the parallel queries, the graph joins and isolation."""

from itertools import combinations, product


def replies(count):
    return (0, 1) if count >= 2 else (count,)


def census():
    total = 0
    for actual in range(4):
        for ports in combinations(range(4), actual):
            possibilities = []
            for k in range(1, 4):
                lists = list(combinations(ports, k))
                bits = [sum((row[j] >> r) & 1 for row in lists)
                        for j in range(k) for r in range(2)]
                possibilities.append(list(product(*map(replies, [len(lists)]+bits))))
            for transcript in product(*possibilities):
                k = max((i+1 for i, v in enumerate(transcript) if v[0]), default=0)
                recovered = () if k == 0 else tuple(
                    transcript[k-1][2*j+1]+2*transcript[k-1][2*j+2]
                    for j in range(k))
                assert recovered == ports
                total += 1
    return total


def reverse(edge, when):
    return edge[::-1] if when else edge


def terminal(edges, root):
    starts = {x for x, _ in edges}
    ends = {y for _, y in edges}
    assert len(starts) == len(ends) == len(edges)
    assert root in starts and root not in ends
    return {x: 1 if x in ends else -1 for x in (starts ^ ends)-{root}}


def two_factors():
    # Includes a detached source, cycle, loop and an isolated word 7.
    base = [(0, 1), (2, 3), (4, 5), (5, 4), (6, 6)]
    signs = terminal(base, 0)
    edges = [((u, 0), (v, 0)) for u, v in base]
    for x, s in signs.items():
        for a, b in base:
            edges.append(reverse(((x, a), (x, b)), s < 0))
    root = (0, 0)
    tails = terminal(edges, root)
    assert tails == {(x, y): s*t for (x, s), (y, t) in product(signs.items(), repeat=2)}
    return edges, root, tails


def splice(directions):
    edges, root, ends = two_factors()
    # At location 0 the left box has the exterior inlet.
    ports = {(0, 0): 1}
    source = None
    graph = [(source, ((0, 0), root))]
    for k, u in enumerate(directions, 1):
        ports[u, k] = -1
        ports[1-u, k] = 1
        graph.append((((u, k), root), ((1-u, k), root)))
    for p, sign in ports.items():
        for a, b in edges:
            graph.append(reverse(((p, a), (p, b)), sign < 0))
    expected = {}
    right = sum(s for (i, _), s in ports.items() if i == 1)
    for i in (0, 1):
        groups = [sorted(p for p, s in ports.items() if p[0] == i and s == sign)
                  for sign in (1, -1)]
        for a, b in zip(*groups):
            for x, sg in ends.items():
                graph.append(reverse(((a, x), (b, x)), sg < 0))
        matched = min(map(len, groups))
        for group in groups:
            for p in group[matched:]:
                for x, sg in ends.items():
                    expected[p, x] = sg*ports[p]
    assert terminal(graph, source) == expected
    wrong = 0
    for (p, _), physical in expected.items():
        assert (p[0] ^ (ports[p] < 0)) == (right > 0)
        wrong += int((p[0] ^ (physical < 0)) != (right > 0))
    assert wrong > 0
    return len(expected), wrong


def isolate():
    """Exhaust the single-round isolation inequality on sets of at most four words."""
    cases = maps = 0
    for n in range(3):
        for mask in range(1, 1 << (1 << n)):
            subset = [v for v in range(1 << n) if mask >> v & 1]
            k = (2*len(subset)-1).bit_length()
            good = 0
            for rows in product(range(1 << (n+1)), repeat=k):
                num = sum(all((a & ((1 << n)+v)).bit_count() % 2 == 0 for a in rows)
                          for v in subset)
                good += int(num == 1)
                maps += 1
            assert 8*good >= 1 << ((n+1)*k)
            cases += 1
    return cases, maps


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    print(census(), "parallel transcripts")
    graphs = [splice(ds) for n in range(4) for ds in product(range(2), repeat=n)]
    print(len(graphs), "joins,", sum(a for a, _ in graphs), "answers,",
          sum(b for _, b in graphs), "wrong votes from using final direction")
    cases, maps = isolate()
    print(cases, "nonempty sets,", maps, "set and affine-map pairs")
