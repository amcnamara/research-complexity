"""Check the path criterion in degree.md on all two-variable supports."""
from itertools import combinations, product

from degree import rank


def check():
    # Literals ±1, ±2. Vertices 0 and 3 stand for the constants zero and one.
    patterns = [(a,) for a in (1, 2, -1, -2)] + list(product([1, -1], [2, -2]))
    count = 0
    for mask in range(256):
        terms = [u for i, u in enumerate(patterns) if (mask >> i) & 1]
        cubes = [frozenset((str(abs(v)), int(v > 0)) for v in u) for u in terms]
        spans = rank(cubes + [frozenset()]) == rank(cubes)
        edges = [(0, w[0]) for w in terms if len(w) == 1]
        for (a, b), (c, d) in combinations([w for w in terms if len(w) == 2], 2):
            edges.append((0, a) if a == c else (0, b) if b == d else (a, -b))
        edges += [(3 if a == 0 else -a, -b) for a, b in edges]
        reached = {0}
        for _ in range(5):
            for a, b in edges:
                if a in reached or b in reached:
                    reached.update([a, b])
        assert (3 in reached) == spans
        count += int(spans)
    assert count == 157
    print("All 256 supports without the constant agree, 157 span one.")


if __name__ == "__main__":
    check()
