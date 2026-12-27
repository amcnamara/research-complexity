"""Distinguish pair mass, support, adjacent exchanges and colour choices."""

from itertools import permutations, product


def adjacent(p, q):
    for i in range(len(p)-1):
        if p[:i] + (p[i+1], p[i]) + p[i+2:] == q:
            return True
    return False


def compare():
    orders = list(permutations(range(3)))
    for case in ("same traversal", "same first point"):
        mass = support = nearby = 0
        for flags in product(range(2), repeat=3):
            # Each flag says one unary predicate is empty or universal.
            # Nonconstant predicates give the constant false answer.
            if case == "same first point" and flags[0] and any(flags[1:]):
                continue
            for u in orders:
                answers = {p: (p == u if case == "same traversal" else p[0] == u[0])
                           for p in orders}
                support += len(set(answers.values())) == 2
                for p, q in product(orders, repeat=2):
                    if answers[p] != answers[q]:
                        mass += 1
                        nearby += adjacent(p, q)
        print(case, "ordered, bases, adjacent", mass, support, nearby)
        assert (mass, support) == (480, 48 if case == "same traversal" else 30)


def colours():
    # U = T. The second traversal differs in both cases.
    u = (0, 1, 2, 3)
    for v, expected in ((u[::-1], 48), ((0, 3, 1, 2), 24)):
        graph = {x: {x} for x in u}
        for word in (u, u, v):
            for a, b in zip(word, word[1:]):
                graph[a].add(b)
                graph[b].add(a)
        count = sum(all(len({c[x] for x in row}) == len(row)
                        for row in graph.values())
                    for c in product(range(4), repeat=4))
        print("second traversal, admissible colourings", v, count)
        assert count == expected


def shared_list():
    # T agrees with at least one entry of a list that can contain repeats.
    for n, k in ((2, 6), (3, 3), (3, 5), (4, 3)):
        orders = list(permutations(range(n)))
        size = len(orders)
        count = sum((t in rest) != (v in rest)
                    for rest in product(orders, repeat=k-1)
                    for t, v in product(orders, repeat=2))
        assert count == 2*size*(size-1)*((size-1)**(k-1) - (size-2)**(k-1))
        print("size, original successors, ordered", n, k, count)


if __name__ == "__main__":
    compare()
    colours()
    shared_list()
