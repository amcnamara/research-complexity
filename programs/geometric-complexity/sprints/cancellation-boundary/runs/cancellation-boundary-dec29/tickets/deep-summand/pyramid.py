"""Finite tests of a single polygon with three column lists in the FACE pyramid."""

from itertools import product


def moment(x):
    return tuple(a * b for i, a in enumerate(x) for b in x[i:])


def dot(w, q):
    return sum(a * b for a, b in zip(w, q, strict=True))


def test():
    lists = {x: [moment(x + (y,)) for y in range(2)] for x in product((0, 1), repeat=3)}
    indices = tuple((i, j) for i in range(4) for j in range(i, 4))
    apex = indices.index((1, 2))
    terminals = ((1, 1, 0), (1, 0, 1), (0, 0, 0))
    assert all(not v[apex] for x in terminals for v in lists[x])
    m = 8
    survivors = separated = ties = generators = 0
    for w in product((-1, 0, 1), repeat=len(indices)):
        maxes = {x: max(dot(w, q) for q in vs) for x, vs in lists.items()}
        if len(set(maxes.values())) != 1:
            continue
        survivors += 1
        value = max(maxes.values())
        assert value >= 0
        box = 2 * (sum(map(abs, w)) - abs(w[apex]))
        if any(w):
            assert box + value > w[apex]
            separated += 1
        else:
            assert box + value == w[apex]
        winners = [[q for q in lists[x] if dot(w, q) == value] for x in terminals]
        ties += sum(len(v) == 2 for v in winners)
        for i in range(m + 1):
            weights = (i * m, i * m - i * i, (m - i) ** 2)
            for vs in product(*winners):
                col = [
                    sum(a * v for a, v in zip(weights, values, strict=True))
                    for values in zip(*vs, strict=True)
                ]
                assert dot(w, col) == value * m * m and col[apex] == 0
                assert col[indices.index((0, 1))] == weights[0]
                assert col[indices.index((0, 2))] == weights[1]
                generators += 1
    print(
        f"{survivors} surjections, {separated} strict apex removals, {ties} tied lists, {generators} generators"
    )
    assert survivors == 67 and separated == 66


if __name__ == "__main__":
    test()
