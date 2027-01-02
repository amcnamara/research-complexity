"""Read the group components of saturated arrays from visible moments alone."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import comb
from random import Random
from directions import inverse, operators, pivot_rows, relations, split, sym


def recover(nrows, moment):
    basis, U = pivot_rows(nrows, moment)
    assert basis[0] == 0
    d = len(basis)

    def equations():
        for a in U[1:]:
            row = defaultdict(int)
            for i, x in a.items():
                row[sym(0, i)] -= x
                for j, y in a.items():
                    row[sym(i, j)] += x*y
            yield row

    candidates = relations(combinations_with_replacement(range(d), 2), equations())
    ops = operators(d, candidates)
    parts = split(d, ops)
    pivots = sum(parts, [])
    inv = inverse([[v.get(i, 0) for v in pivots] for i in range(d)])
    base = [moment(i, 0) for i in basis]
    coordinates = [sum(c*y for c, y in zip(row, base)) for row in inv]
    j = 0
    means = []
    for subspace in parts:
        vec = [sum(c*v.get(i, 0) for c, v in zip(coordinates[j:], subspace))
               for i in range(d)]
        means.append(tuple(sum(a*vec[i] for i, a in row.items()) for row in U))
        j += len(subspace)
    assert all(sum(v[i] for v in means) == moment(i, 0) for i in range(nrows))
    return (d, len(candidates), len(ops), sorted(map(len, parts))), means


def layout(g, l, arities):
    labels = [tuple(zip(blocks, choices))
              for k in arities for blocks in combinations(range(g), k)
              for choices in product(range(2*l), repeat=k)]
    Random(2098).shuffle(labels)
    return labels


def profiles(g, l, labels, parity=None):
    rows = [0 for _ in range(len(labels)+1)]
    groups = []
    for j in range(g):
        sub = []
        for word in product(range(2), repeat=l):
            if parity is not None and sum(word) % 2 != parity:
                continue
            bit = 1 << rows[0].bit_count()
            hits = [i+1 for i, tag in enumerate(labels)
                    if any(j == p and word[a//2] == a % 2 for p, a in tag)]
            for i in [0]+hits:
                rows[i] |= bit
            sub.append(tuple(hits))
        groups.append(sub)
    return rows, groups


def check(g=4, l=3):
    labels = layout(g, l, (2, 3))
    full, truth = profiles(g, l, labels)
    even, e = profiles(g, l, labels, 0)
    odd, o = profiles(g, l, labels, 1)
    assert e != o and all(set(a).isdisjoint(b) for a, b in zip(e, o))
    seen = 0
    for i, j in combinations_with_replacement(range(len(full)), 2):
        assert (even[i] & even[j]).bit_count() == (odd[i] & odd[j]).bit_count()
        assert (full[i] & full[j]).bit_count() == 2*(odd[i] & odd[j]).bit_count()
        seen += 1
    mass = len(labels)
    degree = sum(comb(g-1, j-1)*l*(2*l)**(j-1) for j in (2, 3))
    assert all(len(word) == degree for part in truth for word in part)
    assert mass-degree >= 0 and 2*mass-degree <= 3*mass
    # Repeated filler rows equal the initial row. Unused rows are zero.
    info, means = recover(len(full), lambda i, j: (full[i] & full[j]).bit_count())
    expected = []
    for part in truth:
        c = Counter(i for w in part for i in w)
        expected.append((len(part), *(c[i] for i in range(1, len(full)))))
    assert sorted(means) == sorted(expected)
    assert info[-1] == [l+1]*g
    assert all(z in (0, v[0]/2) for v in means for z in v[1:])
    assert all(sum(v[i] > 0 for v in means) >= 2 for i in range(1, len(full)))
    return info, seen


def one_block():
    # Uniform two-control slice on all four-subsets of twelve data labels.
    masks = [{0, *(i+1 for i in A)} for A in combinations(range(12), 4)]
    counts = Counter((i, j) for A in masks for i in A for j in A)
    info, values = recover(13, lambda i, j: counts[i, j])
    assert len(values) == 1 and info[-1] == [12]
    return info


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Recovered blocks and common readings", check(), flush=True)
    print("Unsplit control", one_block())
