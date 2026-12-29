"""All port partitions balanced on zero choices in the four-cycle control."""
from itertools import combinations, product


def run():
    vertices = range(4)
    edges = [(i, (i+1) % 4) for i in vertices]
    choices = [[None] + [j for j, e in enumerate(edges) if i in e] for i in vertices]
    zero = sum(1 << (3*i) for i in vertices)
    positive = {}
    for x in product(*choices):
        if all((x[u] == j) == (x[v] == j) for j, (u, v) in enumerate(edges)):
            word = sum(1 << (3*i+choices[i].index(d)) for i, d in enumerate(x))
            positive[word] = x

    cuts = pairs = compatible = other = 0
    for side in range(1 << 12):
        if (side & zero).bit_count() != 2:
            continue
        cuts += 1
        for x, y in combinations(positive, 2):
            a = x & side
            b = y & side
            if a.bit_count() != b.bit_count():
                other += 1
                continue
            pairs += 1
            mix = a | (y & ~side)
            assert mix.bit_count() == 4
            if mix not in positive:
                continue
            compatible += 1
            picked = [bool(a & (7 << (3*i))) for i in vertices]
            assert picked == [bool(b & (7 << (3*i))) for i in vertices]
            for j, (u, v) in enumerate(edges):
                if picked[u] != picked[v]:
                    assert (positive[x][u] == j) == (positive[y][u] == j)
            for i in vertices:
                if picked[i] != bool(side & (1 << (3*i))):
                    assert positive[x][i] is not None and positive[y][i] is not None
    print("raw cuts", cuts, "same weight", pairs, "compatible", compatible,
          "different weight", other)
    assert pairs + other == cuts * 21


if __name__ == "__main__":
    run()
