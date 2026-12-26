"""All modular circulations on small bipartite graphs, including zeros."""
from itertools import product
from math import factorial


def margins(x):
    return [sum(row) for row in x] + [sum(col) for col in zip(*x)]


def residues(n, p):
    for free in product(range(p), repeat=(n-1)**2):
        a = [list(free[i*(n-1):(i+1)*(n-1)]) for i in range(n-1)]
        for row in a:
            row.append(-sum(row) % p)
        a.append([-sum(col) % p for col in zip(*a)])
        assert all(v % p == 0 for v in margins(a))
        yield a


def fractional_cycle(f, p):
    n = len(f)
    adj = [[] for _ in range(2*n)]
    for i, row in enumerate(f):
        for j, v in enumerate(row):
            if v not in (0, p):
                adj[i].append(n+j)
                adj[n+j].append(i)
    assert all(len(a) != 1 for a in adj)
    if not any(adj):
        return []
    u = next(i for i, a in enumerate(adj) if a)
    stack = []
    while u not in stack:
        stack.append(u)
        u = next(w for w in adj[u] if len(stack) == 1 or w != stack[-2])
    cycle = stack[stack.index(u):]
    assert len(cycle) >= 4 and len(cycle) % 2 == 0
    return [(min(a, b), max(a, b)-n)
            for a, b in zip(cycle, cycle[1:]+cycle[:1])]


def lift(a, p):
    # f is scaled by p, so it begins at a and ends with entries 0 or p.
    f = [r.copy() for r in a]
    moves = 0
    while cycle := fractional_cycle(f, p):
        d = min(f[i][j] if k % 2 else p-f[i][j] for k, (i, j) in enumerate(cycle))
        assert 0 < d < p
        for k, (i, j) in enumerate(cycle):
            f[i][j] += -d if k % 2 else d
        moves += 1
        assert margins(f) == margins(a) and moves <= len(a)**2
    z = [[x-y for x, y in zip(row, rnd)] for row, rnd in zip(a, f)]
    assert all(v == 0 for v in margins(z))
    for r, s in zip(a, z):
        assert all(abs(y) < p and y % p == x for x, y in zip(r, s))
    return z, moves


def run(n, p):
    total = naive = steps = tight = 0
    for a in residues(n, p):
        total += 1
        # Least absolute residues need not conserve the degrees.
        naive += any(margins([[v if 2*v < p else v-p for v in r] for r in a]))
        z, moves = lift(a, p)
        steps += moves
        tight += max(abs(v) for r in z for v in r) == p-1
        # Average over all n! matchings and perturb by z / ((p-1)n!).
        entry = (p-1)*factorial(n-1)
        for sign in (-1, 1):
            perturbed = [[entry+sign*v for v in row] for row in z]
            assert min(map(min, perturbed)) >= 0
            assert set(margins(perturbed)) == {(p-1)*factorial(n)}
    assert total == p**((n-1)**2)
    return total, naive, steps, tight


if __name__ == "__main__":
    print("side, modulus, flows, failed least residues, cycle steps, hit bound")
    for size, modulus in [(3, 3), (4, 3), (3, 5), (3, 7)]:
        print(size, modulus, *run(size, modulus))
