"""Boundary fixtures for the two-name test. The markers are external."""

from itertools import permutations

from lift import undirected


def rewrite(n, a):
    # True T has edges i -> i+1. Exchange neighbors a,b.
    b = a+1
    out = set()
    for i in range(n):
        for j in range(n):
            if ((j == i+1 and i not in (a, b) and j not in (a, b))
                    or (i+1 == a and j == b)
                    or (i == b and j == a)
                    or (i == a and b+1 == j)):
                out.add((i, j))
    return out | {(j, i) for i, j in out}


def check():
    tested = unchanged = 0
    for n in range(2, 11):
        for a in range(n-1):
            order = list(range(n))
            order[a:a+2] = [a+1, a]
            actual = rewrite(n, a)
            assert actual == undirected(order)
            unchanged += actual == undirected(range(n))
            tested += n*n
    assert tested == 2640 and unchanged == 1
    print("ordered pairs", tested, "unchanged exchanges", unchanged)

    def example(e, s):
        return e <= s and any(not any(i == x for x, _ in e) for i in range(3))

    orders = list(permutations(range(3)))
    for p in orders:
        assert not any(example(undirected(p), undirected(q)) for q in orders)
    graph = undirected([0, 1])
    true = sum(example(graph, undirected(q)) for q in orders)
    assert true == 4
    print("edge plus isolate", true, "true lists out of", len(orders))


if __name__ == "__main__":
    check()
