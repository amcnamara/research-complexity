"""Finite certificates for the tree completion with a shared height coordinate."""
from itertools import combinations, permutations, product
from math import factorial


def fold_certificate(g, x, y):
    # Each tuple is (lower coefficient, upper coefficient).
    a = x
    coeff = []
    value = 0
    for j in range(g, 0, -1):
        d = (1 << j) - 1
        gap = a + d*y
        up = max(0, gap)
        coeff.append((max(0, -gap), up))
        value += d*up
        a -= 2*up
    return value, coeff[::-1]


def endpoints(g):
    old = [(0, 0, ())]
    for j in range(1, g+1):
        d = (1 << j) - 1
        out = []
        for a, b, s in old:
            width = d-2*a
            assert width > 0
            for t in (0, width):
                out.append((a+t, b+d*t, s+((t, width-t),)))
        old = out
    assert sorted((a, b) for a, b, _ in old) == [(i, i*i) for i in range(1 << g)]
    return old


def folds():
    checks = ties = 0
    for g in range(1, 7):
        points = endpoints(g)
        seen = set()
        for x, y in product(range(-(2 << g), (2 << g)+1), range(-2, 3)):
            H, coeff = fold_certificate(g, x, y)
            count = 0
            for j, (lo, hi) in enumerate(coeff):
                if lo:
                    seen.add((j, 0))
                if hi:
                    seen.add((j, 1))
            for a, b, s in points:
                gap = H-x*a-y*b
                assert gap == sum(u*p+v*q for (u, v), (p, q) in zip(coeff, s))
                assert gap >= 0
                count += gap == 0
                checks += 1
            assert count
            ties += count > 1
        assert len(seen) == 2*g
    print("endpoint slack identities", checks, "tied prices", ties)


def shared_height(n=4, g=2):
    E = list(combinations(range(n), 2))
    m = len(E)+n
    # Use scale times the exposing price plus integral offsets. Every edge
    # price is then distinct while every local maximizer is preserved.
    scale = 4*m*m
    seen = set()
    for choice in product(range(1 << g), repeat=len(E)):
        price = [2*scale*j+i for i, j in enumerate(choice)]
        price += [-scale+i if i == 0 else i+len(E) for i in range(n)]
        assert len(set(price)) == m
        y = sum(price[len(E):])
        for j, x in zip(choice, price):
            assert all(x*j+y*j*j > x*i+y*i*i for i in range(1 << g) if i != j)
        levels = [1+sum(v < w for v in price) for w in price]
        height = sum(j*j for j in choice)
        out = tuple(a+b for a, b in zip(levels, choice+(height,)*n))
        seen.add(out)
    assert len(seen) == 2**(g*len(E))
    print("distinct exposed sums", len(seen))


def tree_addition():
    # K_4. Directly verify that the adjacent rank increments of the
    # complement define supporting points for every total order.
    E = list(combinations(range(4), 2))
    m = len(E)

    def forest_rank(S):
        components = [{i} for i in range(4)]
        for idx in S:
            a, b = E[idx]
            A = next(c for c in components if a in c)
            B = next(c for c in components if b in c)
            if A is not B:
                A.update(B)
                components.remove(B)
        return 4-len(components)

    ranks = {S: forest_rank(S) for k in range(m+1) for S in combinations(range(m), k)}
    f = {S: len(S)*(2*m+1-len(S))//2 - r for S, r in ranks.items()}
    vectors = set()
    for order in permutations(range(m)):
        q = [0]*m
        old = ()
        for i in order:
            new = tuple(sorted(old+(i,)))
            q[i] = f[new]-f[old]
            old = new
        assert all(sum(q[i] for i in S) <= z for S, z in f.items())
        vectors.add(tuple(q))
    trees = [S for S in ranks if len(S) == ranks[S] == 3]
    ties = 0
    for w in product((-1, 0, 1), repeat=m):
        H = sum(v*i for i, v in enumerate(sorted(w), 1))
        p = max(sum(w[i] for i in S) for S in trees)
        q = max(sum(v*z for v, z in zip(w, point)) for point in vectors)
        assert H == p+q
        ties += sum(sum(w[i] for i in S) == p for S in trees) > 1
    print("orders", factorial(m), "complement vertices", len(vectors),
          "prices", 3**m, "with tree ties", ties)


if __name__ == "__main__":
    tree_addition()
    folds()
    shared_height()
