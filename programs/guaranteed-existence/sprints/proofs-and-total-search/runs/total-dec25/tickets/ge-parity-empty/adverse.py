"""First adverse test on six rows, three holes. No third-party dependencies."""

from itertools import combinations, permutations, product
from math import comb, factorial


def mark(i, j):
    return 1 << (3 * i + j)


def empty(i):
    return sum(mark(i, j) for j in range(3))


def parts(x):
    y = x
    while True:
        yield y
        if not y:
            break
        y = (y - 1) & x


def accepts(p, z, x):
    return int(x & p == p and not x & z)


def fixed_test():
    injections = [sum(mark(i, j) for j, i in enumerate(word))
                  for word in permutations(range(6), 3)]
    sub = {q: list(parts(q)) for q in injections}
    boards = {x for layer in sub.values() for x in layer}
    assert len(injections) == 120 and len(boards) == 229
    for prime in (2, 3):
        best = []
        for coeff in product(range(prime), repeat=6):
            def count(e):
                return sum(comb(e, j) * coeff[j-1] for j in range(1, 7)) % prime

            if not all(count(e) == 1 for e in range(3, 7)):
                continue
            masks = [(sum(empty(i) for i in ids), c)
                     for t, c in enumerate(coeff, 1) if c
                     for ids in combinations(range(6), t)]
            assert all(sum(c * accepts(0, z, x) for z, c in masks) % prime == 1
                       for x in boards)
            best.append((len(masks), coeff))
        assert factorial(3) % prime == 0
        print("field", prime, "symmetric solutions", len(best), "best", min(best))
        print("single-empty sum by mark count", [(6-i) % prime for i in range(4)])

    # zero-based indices, first row always empty
    e = empty(0)
    a, b, c = mark(1, 0), mark(2, 1), mark(3, 2)
    all_cells = (1 << 18) - 1
    cases = [
        ("bare", 0, e),
        ("two complete empty rows", 0, e | empty(1)),
        ("third hole only in named row", 0, e | a | b),
        ("three negatives", 0, e | a | b | c),
        ("one positive", a, e | b | c),
        ("two positives", a | b, e | c),
        ("three positives", a | b | c, e),
        ("two labels and a positive", b, e | empty(1)),
        ("all except one mark forbidden", a, all_cells ^ a),
        ("all cells forbidden", 0, all_cells),
    ]
    for name, p, z in cases:
        assert p & z == 0 and any(empty(i) & z == empty(i) for i in range(6))
        weights = []
        for q in injections:
            w = sum((-1)**(3-x.bit_count()) * accepts(p, z, x) for x in sub[q])
            predicted = ((-1)**(3-p.bit_count()) if
                         (p & q == p and q & (p | z) == q) else 0)
            assert w == predicted
            weights.append(w)
        off = [w for w, q in zip(weights, injections) if not q & e]
        assert len(off) == 60
        print(name, "nonzero", sum(map(abs, weights)), "off-row", sum(map(abs, off)),
              "sum", sum(weights),
              "mod 2, 3", sum(weights) % 2, sum(weights) % 3)
        if name == "third hole only in named row":
            assert sum(weights) == -1 and not any(off)
        if name == "all cells forbidden":
            assert weights == [-1] * 120
        if name == "two complete empty rows":
            assert not any(weights)
    assert all(sum((-1)**(3-x.bit_count()) for x in sub[q]) == 0 for q in injections)


if __name__ == "__main__":
    fixed_test()
