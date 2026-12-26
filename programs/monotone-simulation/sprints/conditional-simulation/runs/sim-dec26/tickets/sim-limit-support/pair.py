"""Exhaust two-variable association rows and the induced permutation."""
from itertools import combinations, permutations


def check(n):
    E = list(combinations(range(n), 2))
    P = list(permutations(range(n)))
    graphs = range(1 << len(E))
    positions = {(x, y): i for i, e in enumerate(E) for x, y in (e, e[::-1])}

    def bit(g, x, y):
        return g >> positions[x, y] & 1

    v = n*n
    u = v-2*n
    assert (v+u)//2 == u+n
    pairs = list(combinations(range(v), 2))

    def assoc(g, h):
        return tuple(i//n != j//n and i % n != j % n and
                     bit(g, i//n, j//n) == bit(h, i % n, j % n)
                     for i, j in pairs)

    flags = []
    for pi in P:
        def move(i):
            return i//n*n + pi[i % n]
        lift = [pairs.index(tuple(sorted((move(i), move(j))))) for i, j in pairs]
        clique = [pairs.index((i*n+pi[i], j*n+pi[j])) for i, j in E]
        flags.append((pi, lift, clique))
    iso = permuted = 0
    for g in graphs:
        diagonal = assoc(g, g)
        for h in graphs:
            actual = assoc(g, h)
            passed = False
            for pi, lift, clique in flags:
                ok = all(bit(g, i, j) == bit(h, pi[i], pi[j]) for i, j in E)
                assert ok == all(actual[q] for q in clique)
                if ok:
                    assert all(actual[p] == q for p, q in zip(lift, diagonal))
                    passed = True
                    permuted += len(pairs)
            iso += passed
    return len(graphs)**2, iso, permuted


if __name__ == "__main__":
    for n in range(2, 5):
        print("order, pairs, isomorphic, moved wire checks", n, *check(n))
