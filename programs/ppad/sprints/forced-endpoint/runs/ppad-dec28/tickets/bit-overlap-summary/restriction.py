"""Check cut refinement and the artificial signed count on finite classes."""
from collections import Counter
from itertools import permutations, product
from math import prod


def preimage(f, X):
    return frozenset(j for j, i in enumerate(f) if i in X)


def test(tables, q, Q):
    n = len(tables[0])
    start = tables
    cells = [frozenset(range(q))]+[frozenset([i]) for i in range(q, n)]
    cuts = [frozenset(i for i, c in enumerate(bits) if c) for bits in product(range(2), repeat=n)]
    rounds = 0
    while True:
        for j in range(n):
            assert any(all(f[j] in C for f in tables) for C in cells)
        for X in cuts:
            answers = Counter(preimage(f, X) for f in tables)
            if not any(X & C and C-X for C in cells):
                assert len(answers) == 1
                continue
            Y, freq = answers.most_common(1)[0]
            if 2*Q*freq >= len(tables):
                tables = [f for f in tables if preimage(f, X) == Y]
                cells = [V for C in cells for V in (C & X, C-X) if V]
                rounds += 1
                break
        else:
            break
    assert rounds < q and len(start) <= (2*Q)**rounds * len(tables)
    for X in cuts:
        if any(X & C and C-X for C in cells):
            assert all(2*Q*a < len(tables)
                       for a in Counter(preimage(f, X) for f in tables).values())
    mass = prod(2**len(C)+(-1)**len(C) for C in cells)
    explicit = 0
    for digits in product((0, 1, 2), repeat=n):
        X = {i for i, c in enumerate(digits) if c == 2}
        if all(not X & C or C <= X for C in cells):
            # The sign sum from every suffix is (2-1)^n.
            explicit += (-1) ** len(X)
    assert mass == explicit
    L = sum(len(C) for C in cells if len(C) > 1)
    assert mass * 2**L >= 3**L
    return rounds, mass


if __name__ == "__main__":
    P = list(permutations(range(3)))
    samples = []
    for mask in range(1, 1 << len(P)):
        A = [f for i, f in enumerate(P) if (1 << i) & mask]
        for Q in (1, 2, 4):
            samples.append(test(A, 3, Q))
    for n in range(4, 8):
        for Q in (1, 2, 4):
            samples.append(test(list(permutations(range(n))), n, Q))
    for q in (2, 3, 4):
        for Q in (1, 2, 4):
            samples.append(test(list(product(range(q), repeat=5)), q, Q))
    print("classes, largest split count, largest artificial mass",
          len(samples), max(r for r, _ in samples), max(m for _, m in samples))
