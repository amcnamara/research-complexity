"""Finite port restriction test on K4 with a surviving triangle."""
from itertools import combinations, product


def test():
    # Vertex 3 lies outside. Satisfy its charge on the edge to zero.
    edges = list(combinations(range(3), 2))
    cases = 0
    for c in product(range(2), repeat=4):
        if sum(c) % 2 == 0:
            continue
        fixed = (c[3], 0, 0)
        adjusted = tuple(c[i] ^ fixed[i] for i in range(3))
        assert sum(adjusted) % 2 == 1
        for addr in product(range(2), repeat=3):
            for tables in product(product(range(2), repeat=2), repeat=3):
                a = addr + (0, 0, 0)
                b = tables + tuple((v, v) for v in fixed)
                graph = edges + [(i, 3) for i in range(3)]
                defects = {v for v in range(3) if sum(
                    tables[e][addr[e]] for e, pair in enumerate(edges)
                    if v in pair) % 2 != adjusted[v]}
                ports = set()
                for v in range(4):
                    inc = [e for e, pair in enumerate(graph) if v in pair]
                    for t in product(range(2), repeat=3):
                        left = all(a[e] == j for e, j in zip(inc, t))
                        right = sum(b[e][j] for e, j in zip(inc, t)) % 2 == c[v]
                        if v == 3:
                            assert right and left == (t == (0, 0, 0))
                            right = left
                        if left and not right:
                            ports.add(v)
                assert ports == defects and ports
                cases += 1
    print("Odd charges and full input pairs checked", cases)


if __name__ == "__main__":
    test()
