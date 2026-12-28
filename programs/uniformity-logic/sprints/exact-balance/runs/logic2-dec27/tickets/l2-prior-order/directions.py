"""Finite identities for directions.md. No LP, graph search or numerical rank test."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt


def words(k):
    return ["".join(w) for w in product("AB", repeat=k)]


def deletion_basis(k):
    # Rows of both deletion maps, including repeated equal insertions.
    alphabet = words(k)
    columns = {w: i for i, w in enumerate(alphabet)}
    matrix = []
    for a, u in product("AB", words(k - 1)):
        row = [Fraction(0)] * len(alphabet)
        for i in range(k):
            row[columns[u[:i] + a + u[i:]]] += 1
        matrix.append(row)
    pivots = []
    for j in range(len(alphabet)):
        p = len(pivots)
        r = next((r for r in range(p, len(matrix)) if matrix[r][j]), None)
        if r is None:
            continue
        matrix[p], matrix[r] = matrix[r], matrix[p]
        matrix[p] = [x / matrix[p][j] for x in matrix[p]]
        for r, row in enumerate(matrix):
            if r != p and row[j]:
                matrix[r] = [x - row[j] * y for x, y in zip(row, matrix[p])]
        pivots.append(j)
    for j, word in enumerate(alphabet):
        if j not in pivots:
            f = {alphabet[i]: -row[j] for i, row in zip(pivots, matrix) if row[j]}
            f[word] = Fraction(1)
            yield f


def named(k, f):
    # Distinct centre names are 0,...,k-1. For content a the first a
    # have the A ball. Keep the entire assignment when hiding comparisons.
    collapsed, hidden, signal = (defaultdict(Fraction) for _ in range(3))
    for a in {w.count("A") for w in f}:
        for order in permutations(range(k)):
            word = "".join("A" if i < a else "B" for i in order)
            mass = f.get(word, Fraction(0)) / (factorial(a) * factorial(k - a))
            signal[word] += mass
            collapsed[a] += mass
            for i, x in enumerate(order):
                hidden[a, x, order[:i] + order[i + 1:]] += mass
    assert not any(collapsed.values()) and not any(hidden.values())
    assert {u: z for u, z in signal.items() if z} == f
    assert any(f.get(u, 0) != f.get(u[:i] + "B" + u[i + 1:], 0)
               for u in words(k) for i in range(k) if u[i] == "A")


def horizontal(k, side):
    # Ordered distinct rows. Check the two sums over the endpoints of a tie
    # against the word observable, including every possible retained label.
    pairs = [(2 * r, 2 * r + 1) for r in range(side)]
    for i, u in product(range(k), words(k - 1)):
        rows, cols, edges = (defaultdict(int) for _ in range(3))
        for chosen in combinations(range(side), k):
            others = chosen[:i] + chosen[i + 1:]
            retained = tuple(pairs[r][a == "B"] for r, a in zip(others, u))
            x, y = pairs[chosen[i]]
            assert x not in retained and y not in retained
            edges[retained, x, y] += 1
        for (context, x, y), z in edges.items():
            rows[context, x] += z
            cols[context, y] += z
        assert sum(rows.values()) == sum(cols.values()) == comb(side, k)
        assert all(x + 1 == y for _, x, y in edges)


def waiting(n, c):
    if n <= 0 or n % (2 * c):
        return False
    side = isqrt(n // (2 * c))
    return side % 2 == 1 and 2 * c * side**2 == n


if __name__ == "__main__":
    for k in range(2, 8):
        basis = list(deletion_basis(k))
        assert len(basis) == 2**(k - 2)
        if k <= 6:
            for f in basis:
                named(k, f)
            horizontal(k, 9)
        print(k, len(basis))
    named(3, {"AAB": Fraction(1), "ABA": Fraction(-2), "BAA": Fraction(1)})
    for c in (1, 91, 187):  # arithmetic fixtures, not derived compiler constants
        assert waiting(2 * c, c) and not waiting(0, c)
        for j in range(1, 101):
            s = 2 * j + 4 + (j + 2)**7
            n = 2 * c * s**2
            assert waiting(n, c) == bool(j % 2)
            assert not any(waiting(n + d, c) for d in (-2 * c, -1, 1, 2 * c))
    print("named cancellations, horizontal sums and arithmetic checks passed")
