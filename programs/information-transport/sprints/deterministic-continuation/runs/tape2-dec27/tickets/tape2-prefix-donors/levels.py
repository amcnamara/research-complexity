"""Finite nesting and pointwise checks. Labels and asymptotics are hand proofs."""
from itertools import combinations, product
from replay import multiply

K = 8
indices = range(K)
levels = [2, 4, 8]


def times(a, b):
    return multiply(a, b, degree=4)


def value(coeffs, i):
    z = 0
    for c in reversed(coeffs):
        z = times(z, i) ^ c
    return z


def partitions(J):
    r = K // J
    cut = [0] + [s*r + 1 for s in range(1, J)] + [K]
    assert cut == sorted(cut) and max(b-a for a, b in zip(cut, cut[1:])) == r+1
    return list(zip(cut, cut[1:]))


def view(coeffs, i, J):
    return tuple(coeffs if value(coeffs[a:b], i) else None
                 for j in levels if j <= J for a, b in partitions(j))


def root_pattern(group, scalar):
    p = [scalar]
    for i in group:
        a = [times(i, c) for c in p] + [0]
        p = [x ^ y for x, y in zip(a, [0] + p)]
    assert p[-1] == scalar
    return tuple(p + [0] * (K - len(p)))


def run(J):
    r = K // J
    empty = (0,) * K
    missing = {i: view(empty, i, J) for i in indices}
    # Even nonconsecutive choices of the reuse set must work.
    planted = 0
    for group in combinations(indices, r):
        for scalar in range(1, 16):
            pattern = root_pattern(group, scalar)
            same = tuple(i for i in indices if view(pattern, i, J) == missing[i])
            assert same == group
            planted += 1
    # Compare pairs of unequal words, both possibly erroneous.
    views = [tuple(view(c, i, J) for i in indices)
             for c in product([0, 1], repeat=K)]
    pairs = [sum(x == y for x, y in zip(a, b)) for a, b in combinations(views, 2)]
    assert max(pairs) <= r
    # Each reference restores one class. Enumerate the minimum cover.
    groups = [tuple(range(j*r, (j+1)*r)) for j in range(J)]
    raw = [root_pattern(g, 1) for g in groups]
    refsets = []
    for j in range(J):
        donor = raw.copy()
        donor[j] = empty
        use = {i for i in indices if all(view(a, i, J) == view(b, i, J)
                                        for a, b in zip(raw, donor))}
        refsets.append(use)
    minimum = min(m for m in range(1, J+1) for subset in combinations(refsets, m)
                  if len(set.union(*subset)) == K)
    assert minimum == J
    print("level", J, "nested root patterns", planted, "pairs", len(pairs),
          "largest binary agreement", max(pairs), "minimum cover", minimum)


if __name__ == "__main__":
    for scale in levels:
        run(scale)
