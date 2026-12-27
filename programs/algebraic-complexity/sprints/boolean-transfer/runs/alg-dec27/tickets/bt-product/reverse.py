"""Off-cube local identity and the binary grid with diagonal equality."""
from collections import Counter
from itertools import product

from marked import ONE, ZERO, multilinearize, times, var


def local(d, q):
    edges = range(d)
    tuples = list(product(range(q), repeat=d))
    y = {(e, a): var(e * len(tuples) + i) for e in edges for i, a in enumerate(tuples)}
    margins = {(e, j): ZERO for e in edges for j in range(q)}
    left = ZERO
    masks = list(product([0, 1], repeat=d))
    grouped = {}
    for a in tuples:
        for e in edges:
            margins[e, a[e]] ^= y[e, a]
        base = times(*(y[e, a] for e in edges))
        left ^= base
        for mask in masks:
            key = mask, tuple(a[e] for e in edges if mask[e])
            grouped[key] = grouped.get(key, ZERO) ^ times(
                base, *(ONE ^ y[e, a] for e in edges if mask[e]))
    terms = 0
    for word in tuples:
        right = times(*(margins[e, word[e]] for e in edges))
        # Ordinary formal monomials throughout. Only the reference is reduced.
        want = multilinearize(times(left, right))
        got = ZERO
        for mask in masks:
            key = mask, tuple(word[e] for e in edges if mask[e])
            got ^= times(grouped[key], *(margins[e, word[e]] for e in edges if not mask[e]))
        assert got == want
        terms += len(want)
    print("degree", d, "alphabet", q, "local entries", len(tuples), "terms", terms)


def grid(n):
    cells = list(product(range(n), repeat=2))
    edges = [(v, u) for v in cells for u in cells if
             (u[0] - v[0], u[1] - v[1]) in [(1, 0), (0, 1)]]
    ports = {}
    for i, j in cells:
        for axis in (0, 1):
            ports[i, j, axis] = [k for k, (v, u) in enumerate(edges)
                                 if (i, j) in (v, u) and v[axis] == u[axis]]
    weights = Counter()
    for labels in product([0, 1], repeat=len(edges)):
        term = []
        for i, j in cells:
            h, v = [{labels[k] for k in ports[i, j, t]} for t in (0, 1)]
            if len(h) != 1 or len(v) != 1 or (i == j and h != v):
                break
            if i < j and h == v == {1}:
                term.append((i, j))
        else:
            weights[tuple(term)] += 1
    truth = Counter(tuple((i, j) for i, j in cells if i < j and word[i] and word[j])
                    for word in product([0, 1], repeat=n))
    assert weights == truth and weights[()] == n + 1
    print("grid", n, "edge assignments", 2 ** len(edges),
          "surviving assignments", weights.total(), "constant multiplicity", weights[()])


if __name__ == "__main__":
    for deg, alphabet in [(1, 2), (2, 2), (2, 3), (3, 2), (3, 3), (4, 2)]:
        local(deg, alphabet)
    for side in (2, 3):
        grid(side)
