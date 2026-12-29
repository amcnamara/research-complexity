"""Small private-edge test for removing the two-port cube.

Only the three-terminal even deletion patterns and one private edge
per pattern are tested. Extra perfect matchings within a state are allowed.
"""

from itertools import combinations


def pairings(vertices):
    if not vertices:
        yield ()
        return
    i, *tail = vertices
    for j in tail:
        for rest in pairings([v for v in tail if v != j]):
            yield ((i, j), *rest)


def check(n):
    edge = {e: 1 << i for i, e in enumerate(combinations(range(n), 2))}

    def mask(matching):
        return sum(edge[e] for e in matching)

    groups = [
        [mask(M) for M in pairings([v for v in range(n) if v not in deleted])]
        for deleted in ((), (0, 1), (0, 2), (1, 2))
    ]

    def search(graph, chosen):
        # Even including only the chosen witnesses, other matchings can
        # already exist. No later addition can restore privacy lost here.
        for index, selected in enumerate(chosen):
            private = selected
            for j, patterns in enumerate(groups):
                if index == j:
                    continue
                for other in patterns:
                    if other & graph == other:
                        private &= ~other
                        if not private:
                            return False
        if len(chosen) == 4:
            return True
        return any(
            search(graph | M, (*chosen, M)) for M in groups[len(chosen)] if M & ~graph
        )

    # Normalize the witness on all n vertices up to relabeling.
    first = [((0, 1), (2, 3))]
    if n >= 6:
        first.append(((0, 3), (1, 4), (2, 5)))
    for head in first:
        initial = mask(head + tuple((j, j + 1) for j in range(2 * len(head), n, 2)))
        assert not search(initial, (initial,))
    print(f"No private selector of order {n}")


if __name__ == "__main__":
    for n in (4, 6, 8, 10):
        check(n)
