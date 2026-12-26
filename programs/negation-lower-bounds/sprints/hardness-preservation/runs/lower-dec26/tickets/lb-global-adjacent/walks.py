"""Finite checks of capped walk counts and the rooted discrepancy bound."""

from itertools import combinations, permutations


def graph(n, mask):
    vertices = [set() for _ in range(n)]
    for k, (i, j) in enumerate(combinations(range(n), 2)):
        if (mask >> k) & 1:
            vertices[i].add(j)
            vertices[j].add(i)
    return vertices


def tables(X, D, levels):
    n = len(X)
    prev = [1]*n
    sums = [n]
    for _ in range(levels):
        prev = [sum(sorted((prev[j] for j in nb), reverse=True)[:D]) for nb in X]
        sums.append(sum(prev))
    return prev, sums


def inspect(A, B, a, levels, bijections):
    n = len(A)
    D = a+1
    e = sum(map(len, B))-sum(map(len, A))
    if e < 0:
        return 0, 0, 0, 0
    x, sa = tables(A, D, levels)
    y, sb = tables(B, D, levels)
    # A distinct injection among the children is required at each
    # occurrence of each rooted tree. The same vertex can recur.
    rel = {(i, j) for i in range(n) for j in range(n)}
    equal = rel
    for _ in range(levels):
        nxt, same = set(), set()
        for i, j in rel:
            for f in permutations(B[j], len(A[i])):
                children = set(zip(A[i], f))
                if children <= rel:
                    nxt.add((i, j))
                    if len(A[i]) == len(B[j]) and children <= equal:
                        same.add((i, j))
                        break
        rel, equal = nxt, same
    for i, j in rel:
        assert x[i] <= y[j] and ((i, j) in equal) == (x[i] == y[j])
    valid = strict = unusual = clipped = 0
    for pi in bijections:
        match = set(enumerate(pi))
        if match <= rel:
            valid += 1
            unusual += not all(pi[j] in B[pi[i]] for i in range(n) for j in A[i])
            clipped += max(map(len, B)) > D
            strict += len(match-equal)
            assert len(match-equal) <= sb[-1]-sa[-1] <= e*(D**levels-a**levels)
            for j in range(levels):
                gap = sb[j]-sa[j]
                assert 0 <= sb[j+1]-sa[j+1] <= e*D**j+a*gap
    return valid, strict, unusual, clipped


small = [graph(4, mask) for mask in range(64)]
perms = list(permutations(range(4)))
checks = []
for A in small:
    for B in small:
        a = max(1, max(map(len, A)))
        for level in range(1, 5):
            checks.append(inspect(A, B, a, level, perms))
for n in (6, 8, 10):
    A = [{i ^ 1} for i in range(n)]
    B = [set(range(n))-{i} for i in range(n)]
    for level in range(1, 8):
        checks.append(inspect(A, B, 2, level, [tuple(range(n))]))
result = tuple(map(sum, zip(*checks)))
assert min(result) > 0
print(len(checks), "graph-depth cases")
print(result, "valid root assignments, unequal roots, nonembeddings, upper clipping")
