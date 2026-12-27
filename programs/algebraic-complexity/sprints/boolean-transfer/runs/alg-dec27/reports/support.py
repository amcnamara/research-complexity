"""Finite checks of the occurrence intervals and compressed positive parts.

Run with Python 3. No graph contraction upper bound is tested here.
"""
from itertools import product
from random import Random


def support(word, groups):
    keys = sorted((x, i) for i, x in enumerate(word))
    n = len(word)
    counts = [n // groups + (i < n % groups) for i in range(groups)]
    endpoints = [(-1, -1)] + [keys[sum(counts[:i + 1]) - 1] for i in range(groups)]
    factors = []
    splits = 0
    for i in range(groups):
        low, high = endpoints[i:i + 2]
        local = [(x, j) for j, x in enumerate(word) if low < (x, j) <= high]
        assert len(local) == counts[i] and max(local) == high
        ids = {x for x, _ in local}
        splits += int(low[0] in ids)
        factors.extend(ids - {low[0]})
    assert sorted(factors) == sorted(set(word))
    return sum(1 << x for x in factors), splits


def compressed(gates, degree):
    # Inputs 0, 1, 2 are variables. Nodes 3 and 4 are field constants.
    total = 5 + len(gates)
    c = [0, 0, 0, 0, 1]
    path = [[int(v == w) for w in range(total)] for v in range(total)]
    for v, (op, a, b) in enumerate(gates, 5):
        c.append(c[a] ^ c[b] if op == "+" else c[a] * c[b])
        for u, weight in ((a, c[b]), (b, c[a])):
            if op == "+" or weight:
                for w in range(total):
                    path[v][w] ^= path[u][w]
    # Store parity of each ordered word, with all shapes and states summed.
    expansion = [[set() for _ in range(degree + 1)] for _ in range(total)]
    for v in range(total):
        for i in range(3):
            if path[v][i]:
                expansion[v][1].add((i,))
    for d in range(2, degree + 1):
        for v in range(total):
            for w, (op, a, b) in enumerate(gates, 5):
                if op == "*" and path[v][w]:
                    for k in range(1, d):
                        for left in expansion[a][k]:
                            for right in expansion[b][d - k]:
                                expansion[v][d].symmetric_difference_update([left + right])
    canonical = {0} if c[-1] else set()
    for d, terms in enumerate(expansion[-1]):
        for word in terms:
            key, _ = support(word, min(d, 4))
            canonical.symmetric_difference_update([key])
    return canonical


def exhaustive_cube(gates):
    values = []
    for x in range(8):
        a = [(x >> j) & 1 for j in range(3)] + [0, 1]
        for op, i, j in gates:
            a.append(a[i] ^ a[j] if op == "+" else a[i] * a[j])
        values.append(a[-1])
    for bit in [1, 2, 4]:
        for mask in range(8):
            if mask & bit:
                values[mask] ^= values[mask ^ bit]
    return {i for i, v in enumerate(values) if v}


def main():
    cases = splits = 0
    for t in range(1, 8):
        for word in product(range(3), repeat=t):
            for g in range(1, min(4, t) + 1):
                _, extra = support(word, g)
                cases += 1
                splits += extra
    print("support groups", cases, "split ID boundaries", splits)
    rng = Random(20261227)
    for _ in range(1024):
        dag = [(rng.choice("+*"), rng.randrange(v), rng.randrange(v))
               for v in range(5, 11)]
        degree = [1, 1, 1, 0, 0]
        for op, i, j in dag:
            degree.append(max(degree[i], degree[j]) if op == "+" else degree[i] + degree[j])
        assert compressed(dag, max(1, degree[-1])) == exhaustive_cube(dag)
    print("seeded six-gate DAGs checked on the whole three-bit cube", 1024)
    chain = [("*", 0, 0)] + [("*", i, i) for i in range(5, 10)]
    assert compressed(chain, 64) == exhaustive_cube(chain) == {1}
    assert compressed(chain, 63) == set()
    cancel = chain + [("+", 10, 10), ("+", 11, 2)]
    assert compressed(cancel, 1) == exhaustive_cube(cancel) == {4}
    zero = [("*", 0, 0), ("+", 0, 5)]
    assert compressed(zero, 2) == exhaustive_cube(zero) == set()
    assert compressed(zero, 1) == {1}
    parallel = [("+", 0, 4), ("*", 5, 5)]
    assert compressed(parallel, 2) == exhaustive_cube(parallel) == {0, 1}
    print("parallel positions, formal cancellation, invalid truncations and high powers passed")


if __name__ == "__main__":
    main()
