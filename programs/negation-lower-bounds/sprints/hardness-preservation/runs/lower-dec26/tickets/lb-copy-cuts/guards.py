"""Two disjoint layouts on the same unit graph and same positive wires.

A set represents the disjunction of that set of data variables. Once the
guard inputs are pinned, every gate of the routing part has this form
except a bypass, for which None denotes the constant high.
"""


def neighborhood(v, side):
    x, y = v
    result = {v}
    for shift in (0, 1):
        for sign in (-1, 1):
            result.add(((x + sign * (y + shift)) % side, y))
            result.add((x, (y + sign * (x + shift)) % side))
    return result


def evaluate(graph, blocks, guard, starts, bypass, steps):
    data = {v: {v} for v in graph}
    for _ in range(steps):
        data = {v: set().union(*(data[w] for w in adj if (v, w) in guard))
                for v, adj in graph.items()}
    results = []
    for cell in range(len(blocks)//2):
        members = blocks[2*cell] | blocks[2*cell+1]
        terms = [{v} | data[v] for v in members if v in starts]
        results.append(None if cell in bypass else set().union(*terms))
    return results


def main():
    side = 53
    nodes = [(x, y) for x in range(side) for y in range(side)]
    graph = {v: neighborhood(v, side) for v in nodes}
    assert all(v in graph[w] for v in graph for w in graph[v])
    first = [(0, y) for y in range(2, 12)]
    rest = [v for v in nodes if v not in first]
    blocks = [{v} | set(rest[i::10]) for i, v in enumerate(first)]
    assert max(map(len, blocks)) - min(map(len, blocks)) == 1
    assert sum(map(len, blocks)) == len(set.union(*blocks)) == len(nodes)
    direct = {frozenset((v, w)) for v in graph for w in graph[v] if w != v}
    # Changing the forbidden endpoint pairs leaves the wiring and blocks fixed.
    for excluded, lengths, skip in [((2, 5), (3, 4), 0), ((3, 4), (2, 5), 3)]:
        forbidden = direct | {frozenset((v, (d*v[1] % side, v[1])))
                              for v in first for d in excluded}
        guard, starts, visited = set(), set(), set()
        endpoints = [set() for _ in range(5)]
        for i, (x, y) in enumerate(first):
            if i//2 == skip:
                continue
            walk = [(j*y % side, y) for j in range(lengths[i%2]+1)]
            assert not visited.intersection(walk)
            assert len(walk) == len(set(walk))
            assert frozenset((walk[0], walk[-1])) not in forbidden
            assert walk[0] in blocks[i]
            visited.update(walk)
            endpoints[i//2].update((walk[0], walk[-1]))
            starts.add(walk[0])
            guard.update(zip(walk, walk[1:]))
            guard.add((walk[-1], walk[-1]))
        assert all(w in graph[v] for v, w in guard)
        actual = evaluate(graph, blocks, guard, starts, {skip}, 5)
        for i, expected in enumerate(endpoints):
            if i == skip:
                assert actual[i] is None
            else:
                assert actual[i] == expected and len(expected) == 4
        print("forbidden, bypass, used vertices, groups",
              len(forbidden), skip+1, len(visited), sum(s is not None for s in actual))


if __name__ == "__main__":
    assert __debug__
    main()
