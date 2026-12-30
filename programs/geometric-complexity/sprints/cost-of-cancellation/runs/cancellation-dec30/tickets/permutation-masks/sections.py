"""Small exact rank checks for sections.md. Uses the same eight-wire paths as paths.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial

from paths import B, STEPS, extend, path, routing


def eliminate(rows, tests):
    """Subtract earlier pivot rows and preserve the original slot labels."""
    pivots, basis = [], {}
    corrected = []
    for h, row in enumerate(rows):
        u = list(map(F, row))
        for j, w in basis.items():
            c = tests(u)[j]
            if c:
                u = [a-c*b for a, b in zip(u, w)]
        v = tests(u)
        nz = next((j for j, c in enumerate(v) if c), None)
        if nz is not None:
            pivots.append(h)
            basis[nz] = [a/v[nz] for a in u]
            u = [F(0)]*len(u)
        corrected.append(u)
    return pivots, list(basis), corrected


def rank(rows):
    return len(eliminate(rows, lambda x: x)[0])


def canonical_paths():
    table = {}
    for p in permutations(range(B)):
        layers = routing(extend(p))
        for i, a in enumerate(p):
            table.setdefault((i, a), set(path(layers, i)))
    return table


def rectangle(row):
    return [row[i*B+a]-row[i*B]-row[a]+row[0]
            for i in range(1, B) for a in range(1, B)]


def as_potential(row):
    return [row[i*B]+row[a]-row[0] for i, a in product(range(B), repeat=2)]


def assess(rows, pi):
    matched = lambda r: [r[i*B+a] for i, a in enumerate(pi)]
    p, _, potentials = eliminate(rows, rectangle)
    assert all(not any(rectangle(r)) for r in potentials)
    u, cols, aligned = eliminate(potentials, matched)
    assert all(not any(matched(r)) and not any(rectangle(r)) for r in aligned)
    # Only those matched addresses supplied in the header suffice.
    restriction = lambda r: [matched(r)[j] for j in cols]
    assert rank([restriction(r) for r in potentials]) == len(u)
    assert rank(rows) == B-1 + len(p) + len(u)
    witnesses = set()
    for r in aligned:
        x = tuple(r[0]-r[a] for a in range(B))
        y = tuple(r[i*B] for i in range(B))
        assert y == tuple(x[a] for a in pi)
        witnesses.add(x)
    assert rank(witnesses) == B-1
    # At each column span the number of slots leaving it dominates the deficit.
    # We check one full greedy traversal, with one copy of the data column.
    selected = []
    data = [tuple(r[0]-r[a] for a in range(B)) for r in aligned]
    while len(selected) < B-1:
        more = [x for x in data if rank(selected+[x]) > len(selected)]
        assert len(more) >= B-1-len(selected)
        selected.append(more[0])
    return len(p), len(u)


def paths_test():
    fixed = canonical_paths()
    raw, linear = Counter(), Counter()
    for pi in permutations(range(B)):
        active = routing(extend(pi))
        # For every merge its active residual is the rejected incoming arc.
        rows = []
        for h, layer in enumerate(active):
            for k, winner in enumerate(layer):
                rejected = winner ^ STEPS[h]
                r = tuple(int((h, k, rejected) in fixed[i, a])
                          for i, a in product(range(B), repeat=2))
                if any(r):
                    rows.append(r)
        raw[assess(rows, pi)] += 1
        linear[assess(list(map(as_potential, rows)), pi)] += 1
    assert any(c or d for c, d in raw)
    assert any(d for _, d in linear)
    print("address lifts (rectangle, matched) ranks", sorted(raw.items()))
    print("linear section ranks", sorted(linear.items()))


def alternating():
    m = 3
    perms = list(permutations(range(m)))
    rows = set()
    for x, y in product(perms, repeat=2):
        word = [None]*m
        for k, j in enumerate(y):
            word[j] = tuple(int(a in x[:k+1]) for a in range(m))
        rows.add(tuple(word))
    assert len(rows) == factorial(m)**2
    cells = list(product(range(m), repeat=2))
    # Use a vertical subspace supported on d cells. The fixed complementary
    # table defines one class of graph subspaces with this same excess.
    maxima = []
    for d in range(1+m*m):
        seen = Counter(tuple(x[i][j] for i, j in cells[d:]) for x in product(rows, repeat=m))
        largest = max(seen.values())
        assert largest <= (m+1)**(m*m) * m**d
        maxima.append(largest)
    print("orders and largest classes by vertical dimension", len(rows)**m, maxima)


if __name__ == "__main__":
    paths_test()
    alternating()
