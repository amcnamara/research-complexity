"""Finite expectation and truth-table controls for classes.md, using integers only."""
from itertools import combinations, product


def families(count, width):
    blocks = [[1 << (i*width+j) for j in range(width)] for i in range(count)]
    full = (1 << (count*width))-1
    win = [sum(x) for x in product(*blocks)]
    lose = [full ^ sum(b) for b in blocks]
    return win, lose, list(map(sum, blocks))


def dominated(win, lose, f):
    return len(lose) * sum(map(f, win)) <= len(win) * sum(map(f, lose))


def pairs():
    d = 6
    win, lose, _ = families(d, 2)
    counts = []
    for deg in range(1, d+1):
        violations = 0
        for t in combinations(range(2*d), deg):
            e = sum(1 << j for j in t)
            if not dominated(win, lose, lambda x: x & e == e):
                violations += 1
        counts.append(violations)
    assert counts == [0]*(d-1) + [2**d]
    print("binary blocks, violations of domination by degree", counts)


def local():
    win, lose, blocks = families(3, 3)
    count = 0
    for a, b in combinations(range(9), 2):
        x, y = 1 << a, 1 << b
        for f in [lambda z: False, lambda z: bool(z & x), lambda z: bool(z & y),
                  lambda z: z & (x | y) == (x | y), lambda z: bool(z & (x | y)),
                  lambda z: True]:
            assert dominated(win, lose, f)
            count += 1
    values = [[], []]
    for word in range(1 << 9):
        sizes = [(word & block).bit_count() for block in blocks]
        score = sum(t * (4-t) for t in sizes)
        assert score == 3*word.bit_count()-2*sum(t*(t-1)//2 for t in sizes)
        assert (score >= 9) == all(sizes)
        values[all(sizes)].append(score)
    assert (max(values[0]), min(values[1])) == (8, 9)
    print("ternary blocks, local tests, losers, winners, gap", count,
          len(values[0]), len(values[1]), max(values[0]), min(values[1]))


def increasing():
    vertices = (1, 2, 4)
    edges = [x | y for x, y in combinations(vertices, 2)]
    good = total = 0
    for coeff in product(range(-2, 3), repeat=6):
        total += 1
        a, b = dict(zip(vertices, coeff[:3])), dict(zip(edges, coeff[3:]))
        c = {v: a[v]+sum(min(b[e], 0) for e in edges if e & v) for v in vertices}
        scores = []
        for x in range(8):
            score = sum(a[v] for v in vertices if v & x) + sum(b[e] for e in edges if e & x == e)
            other = (sum(c[v] for v in vertices if v & x)
                     + sum(max(0, b[e]) for e in edges if e & x == e)
                     + sum(max(0, -b[e]) for e in edges if e & x))
            assert score == other
            scores.append(score)
        inc = all(scores[x] <= scores[x | v] for x in range(8) for v in vertices)
        assert inc == (min(c.values()) >= 0)
        good += inc
    print("increasing quadratics", good, "of", total)


if __name__ == "__main__":
    pairs()
    local()
    increasing()
