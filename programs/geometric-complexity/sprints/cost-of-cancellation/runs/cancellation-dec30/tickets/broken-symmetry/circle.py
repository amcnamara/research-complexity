"""Small integer checks of the proof in circle.md. No optimization subroutine."""
from collections import defaultdict
from itertools import combinations, permutations, product
from math import comb

from packets import edge, rank


def even(p):
    return sum(a > b for i, a in enumerate(p) for b in p[i+1:]) % 2 == 0


def dist(a, b, m, d):
    q = abs(a//d - b//d)
    return min(q, m-q)


def regular(m, d):
    s = m*d
    # Each ordered position can be moved to every other of its type by
    # an even permutation preserving the distance coloring.
    E = list(combinations(range(s), 2))
    placed = set()
    for start, step in product(range(m), [1, -1]):
        for orders in product(list(permutations(range(d))), repeat=m):
            perm = tuple(d*((start + step*i) % m) + j
                         for i in range(m) for j in orders[i])
            if even(perm):
                for a, b in E:
                    c, e = perm[a], perm[b]
                    assert dist(a, b, m, d) == dist(c, e, m, d)
                    placed.add((a, b, c, e))
                    placed.add((b, a, e, c))
    for a, b in permutations(range(s), 2):
        for c, e in permutations(range(s), 2):
            assert ((a, b, c, e) in placed) == (dist(a, b, m, d) == dist(c, e, m, d))
    return len(placed)


def check(m, d):
    s = m*d
    E = list(combinations(range(s), 2))
    rho = [dist(i, j, m, d) for i, j in E]
    h = m//2
    n_oriented = regular(m, d)
    # Linear part of the centered map, scaled by the number of edges.
    centered = [[len(E)*(i == j) - rho.count(j)
                 for j in range(1, h+1)] for i in range(1, h+1)]
    assert rank(centered) == h
    assert all(rho.count(j) <= m*d*d for j in range(1, h+1))

    # On the closure of the price box the defect remains positive.
    scales = 4*(s*(s+1)//2)
    tested = 0
    for prices in product([-1, 1], repeat=h):
        target = sum(prices[dist(i*d, j*d, m, d)-1]
                     for i, j in combinations(range(m), 2))
        for word in product([0, 1], repeat=s):
            one = all(sum(word[d*i:d*(i+1)]) == 1 for i in range(m))
            value = (sum(word)-m)*scales
            value += sum((-2*scales if r == 0 else prices[r-1])*word[i]*word[j]
                         for r, (i, j) in zip(rho, E))
            assert value <= target and (value == target) == one
            tested += 1

    contrasts = []
    for i, j in combinations(range(m), 2):
        for a, b in product(range(1, d), repeat=2):
            z = defaultdict(int)
            singles = [0]*s
            for u, v in product([0, 1], repeat=2):
                chosen = [d*k + (a*u if k == i else b*v if k == j else 0)
                          for k in range(m)]
                sign = (-1)**(u+v)
                for x in chosen:
                    singles[x] += sign
                for f in combinations(chosen, 2):
                    z[f] += sign
            assert not any(singles)
            assert sum(bool(x) for x in z.values()) == 4
            assert z[(d*i+a, d*j+b)] == 1
            assert all(sum(z[f] for f in E if x in f) == 0 for x in range(s))
            contrasts.append([z[f] for f in E])
    assert rank(contrasts) == comb(m, 2)*(d-1)**2
    print("m,d", m, d, "words with prices", tested, "ordered transports", n_oriented,
          "contrast rank", len(contrasts), "centered rank", h)


def averages():
    s = 6
    E = list(combinations(range(s), 2))
    G = [p for p in permutations(range(s)) if even(p)]
    perms = [[E.index(edge(p[u], p[v])) for u, v in E] for p in G]
    tests = 0
    # A basis of the zero-incident-sum space and every skew rectangle.
    changes = []
    for a, b, c, d in permutations(range(s), 4):
        C = {edge(a, c): 1, edge(b, d): 1, edge(a, d): -1, edge(b, c): -1}
        z = tuple(C.get(f, 0) for f in E)
        if z not in changes:
            changes.append(z)
    assert rank(changes) == len(E)-s
    for r in [0, 1]:
        B = [int(dist(a, b, 3, 2) == r) for a, b in E]
        for z in changes:
            values = [sum(B[j]*z[k] for k, j in enumerate(p)) for p in perms]
            assert sum(values) == 0
            for i, (a, b) in enumerate(E):
                got = [v for v, p in zip(values, G) if p[a] == a and p[b] == b]
                assert len(got) == 12
                assert ((s-3)*len(E)*sum(got) ==
                        (s-1)*len(got)*(len(E)*B[i]-sum(B))*z[i])
                tests += 1
    print("even permutations", len(G), "conditional means", tests)


if __name__ == "__main__":
    for dims in [(3, 2), (4, 2), (3, 3), (5, 2), (6, 2)]:
        check(*dims)
    averages()
