"""Exact tight-mask rank and positive correction checks. No external dependencies."""
from itertools import combinations, permutations, product
from math import comb, gcd

def loss(j):
    return (j-1)*(j-2)//2


class Span:
    """Integer elimination over the rationals, clearing content after a step."""
    def __init__(self, N):
        self.edge = {ij: k for k, ij in enumerate(combinations(range(N), 2), N + 1)}
        self.basis = {}

    def add(self, mask):
        values = {0: 1}
        values.update({1 + i: -1 for i in mask})
        values.update({self.edge[e]: 1 for e in combinations(sorted(mask), 2)})
        while values:
            pivot = max(values)
            prev = self.basis.get(pivot)
            if prev is None:
                self.basis[pivot] = values
                return
            a, b = values[pivot], prev[pivot]
            row = {i: b * values.get(i, 0) - a * prev.get(i, 0)
                   for i in values.keys() | prev.keys()}
            d = gcd(*row.values()) or 1
            values = {i: x//d for i, x in row.items() if x}


def rank_test(t):
    words = list(product(range(2), repeat=t))
    one = (1,) * len(words)
    zero = (0,) * len(words)
    columns = [one, one, zero]
    sing, pair = {}, {}
    for i, a in product(range(t), range(2)):
        sing[i, a] = len(columns)
        columns.append(tuple(int(x[i] == a) for x in words))
    for (i, j), a, b in product(combinations(range(t), 2), range(2), range(2)):
        pair[i, j, a, b] = pair[j, i, b, a] = len(columns)
        columns.append(tuple(int(x[i] == a and x[j] == b) for x in words))
    # Exercise equality of readings at multiple copies.
    columns += [columns[sing[0, 1]], columns[pair[0, 1, 1, 1]], zero]
    N = len(columns)
    total = 1 + N + comb(N, 2)
    span = Span(N)
    tests = set()

    def add(mask):
        mask = frozenset(mask)
        if mask in tests:
            return
        assert all(sum(columns[i][j] for i in mask) in (1, 2) for j in range(len(words)))
        tests.add(mask)
        span.add(mask)

    def partition(p):
        add(p)
        for v in range(N):
            add([*p, v])

    for u in (0, 1):
        partition([u])
    for i in range(t):
        partition([sing[i, 0], sing[i, 1]])
        for j in range(t):
            if i == j:
                continue
            for a in (0, 1):
                partition([sing[i, 1-a], pair[i, j, a, 0], pair[i, j, a, 1]])
    for i, j in combinations(range(N), 2):
        if all(not (a and b) for a, b in zip(columns[i], columns[j])):
            add([0, i, j])
        if all(a + b == 1 for a, b in zip(columns[i], columns[j])):
            partition([i, j])
    for i in range(N):
        if columns[i] == zero:
            add([0, 1, i])
        # Duplicate or zero may replace a part in an existing tight partition.
        for j in range(i):
            if columns[i] == columns[j]:
                for p in tuple(tests):
                    if j in p and i not in p:
                        add([i, *(p - {j})])

    before = total - len(span.basis)
    for i, j, k, l in permutations(range(t), 4):
        add([pair[i, j, 1, 1], pair[j, k, 0, 1], pair[k, l, 0, 1],
             pair[l, i, 0, 1], sing[i, 0]])
    dim = total - len(span.basis)
    target = sum(comb(t, j) for j in range(5))
    print("bits, labels, masks, quotient before/after cycles, target",
          t, N, len(tests), before, dim, target)
    assert dim == target and before == target + 2 * comb(t, 4)


def positive_test(t):
    words = list(product(range(2), repeat=t))
    atoms = [()] + [((i, a),) for i in range(t) for a in (0, 1)]
    atoms += [((i, a), (j, b)) for i, j in combinations(range(t), 2)
              for a, b in product(range(2), repeat=2)]
    weights = [i % 5 + 1 for i in range(len(atoms))]
    weights[0] = sum(weights)
    W = sum(weights)
    C = 2
    assert C * weights[0] >= W

    def atom(f, x):
        return int(all(x[i] == a for i, a in f))

    def gate(x, i, j, f):
        left = x[i] * atom(f[:1], x)
        right = x[j] * atom(f[1:], x)
        return loss(1 + left + right)

    count = 0
    for x in words:
        H = sum(w * atom(f, x) for w, f in zip(weights, atoms))
        for y in words:
            A = [i for i, v in enumerate(y) if v]
            hits = sum(x[i] for i in A)
            value = sum(w * loss(1 - atom(f, x) + hits) for w, f in zip(weights, atoms))
            for i, j in combinations(A, 2):
                value += sum((C * w - (0 if f else W)) * gate(x, i, j, f)
                             for f, w in zip(atoms, weights))
            assert value == H * (1 - hits + C * comb(hits, 2))
            assert (value == 0) == (hits == 1)
            count += 1
    print("Exact positive table entries", count)


if __name__ == "__main__":
    for bits in (3, 4, 5):
        rank_test(bits)
    positive_test(5)
