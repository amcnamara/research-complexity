"""Small exact tests of the injection and comparison arguments."""

from itertools import combinations, permutations
from math import prod

from controls import tables


def influences():
    n = 3
    cube = range(1 << n)
    functions = list(tables(n))
    dirs = [1 << i for i in range(n)]
    injective = checks = 0
    for q in (n, n+1):
        for selection in combinations(range(len(functions)), q):
            wires = [functions[i] for i in selection]
            z = [sum(1 << j for j, f in enumerate(wires) if x in f) for x in cube]
            if len(set(z)) < len(z):
                continue
            injective += 1
            for x in cube:
                ex = z[x].bit_count() - x.bit_count()
                assert 0 <= ex <= q-n
                for bit in dirs:
                    assert ex <= z[x | bit].bit_count() - (x | bit).bit_count()
            if q == n:
                assert all({x for x in cube if x & i} in wires for i in dirs)
            for a in (1, 2, 5, 8, 9):
                counts = [prod(a if x & i else 10-a for i in dirs) for x in cube]
                sums = [0]*n
                for f in wires:
                    mu = sum(counts[x] for x in f)
                    infl = [sum(counts[x]//(10-a) for x in cube
                                if x not in f and x | i in f) for i in dirs]
                    for i, val in enumerate(infl):
                        sums[i] += val
                    v = a*(10-a)
                    assert 2*mu*(1000-mu) <= v*(100*sum(infl)+sum(t*t for t in infl))
                    checks += 1
                assert min(sums) >= 100
    print("distinct-wire injections", injective, "biased inequalities", checks)


def orders():
    # Generate all posets with 0,...,n-1 as one linear extension and
    # test every gap for which all the required down-sets exist.
    n = 5
    points = range(n)
    edges = list(combinations(points, 2))
    orders = list(permutations(points))
    tested = 0
    for mask in range(1 << len(edges)):
        rel = {(i, j) for k, (i, j) in enumerate(edges) if mask >> k & 1}
        if any((i, k) not in rel for i, j in rel for a, k in rel if j == a):
            continue
        fits = [z for z in orders if all(z.index(i) < z.index(j) for i, j in rel)]
        latest = {i: max(z.index(i)+1 for z in fits) for i in points}
        for g in range(1, n+1):
            early = {j: {i for i in points if latest[i] <= j} for j in range(g, n+1)}
            if not all(len(down) > j-g for j, down in early.items()):
                continue
            for pos in points:
                suffixes = {z[pos+1:] for z in fits}
                assert all(len({z[pos] for z in fits if z[pos+1:] == tail}) <= g
                           for tail in suffixes)
            assert len(fits) <= g**n
            tested += 1
    print("partial orders with admissible gaps", tested)


if __name__ == "__main__":
    influences()
    orders()
