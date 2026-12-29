"""Independent controls for the prefix argument. Only the standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt


def cube_faces(n):
    """Yield (cost, domain, descending path) for each signed partial fixing."""
    for signs in product((0, 1, None), repeat=n):
        free = [i for i, sign in enumerate(signs) if sign is None]
        high = sum(1 << i for i, sign in enumerate(signs) if sign != 0)
        chain = [high]
        for i in free:
            chain.append(chain[-1] ^ (1 << i))
        low = chain[-1]
        domain = sum(1 << x for x in range(1 << n)
                     if x & low == low and x | high == high)
        yield n-len(free), domain, chain


def formulas(n):
    """Close under AND and OR by leaf cost. Check best semantic certificates."""
    universe = (1 << (1 << n))-1
    cost = {0: 0, universe: 0}
    for i in range(n):
        cost[sum(1 << x for x in range(1 << n) if x >> i & 1)] = 1
    while True:
        previous = cost.copy()
        for (x, a), (y, b) in combinations(previous.items(), 2):
            for z in (x | y, x & y):
                cost[z] = min(cost.get(z, a+b), a+b)
        if previous == cost:
            break
    faces = list(cube_faces(n))
    assert len(cost) == 168
    for f, leaves in cost.items():
        # Check at every previous partial assignment. Opposite assignments
        # are never imposed on different occurrences of one variable.
        for p, domain, _ in faces:
            prices = [n+1, n+1]
            for q, sub, _ in faces:
                if sub & domain != sub or f & sub not in (0, sub):
                    continue
                bit = int(f & sub == sub)
                prices[bit] = min(prices[bit], q-p)
            assert min(prices) <= isqrt(leaves)
            assert prices[0]*prices[1] <= leaves
    print("Formula functions, partial assignments, largest minimum leaf count:",
          len(cost), len(faces), max(cost.values()))


def transcript(labels, high):
    """A small ordered code on a product of stars, unrelated to graph hardness.

    Last block high means zero is the label that can leave the code flat.
    Fixing that block low changes the exceptional label on all earlier steps.
    """
    last_high = bool(high & 8)
    exceptional = 0 if last_high else labels[3]
    return 4*last_high + sum(bool(high >> i & 1) or labels[i] == exceptional
                             for i in range(3))


def sampling():
    n, q = 4, 8
    faces = list(cube_faces(n))
    counts = Counter()
    failures = Counter()
    for labels in product(range(q), repeat=n):
        code = [transcript(labels, x) for x in range(1 << n)]
        worst = [-1]*(n+1)
        for index, (r, _, path) in enumerate(faces):
            assert all(code[u] >= code[v] for u, v in zip(path, path[1:]))
            flat = [a for a, (u, v) in enumerate(zip(path, path[1:]))
                    if code[u] == code[v]]
            worst[r] = max(worst[r], len(flat))
            for steps in combinations(flat, r+1):
                failures[index, steps] += 1
            assert len({code[x] for x in path}) == len(path)-len(flat)
        counts[worst[0] == 0, all(a <= r for r, a in enumerate(worst))] += 1
        if labels == (1, 1, 1, 1):
            assert worst[:2] == [0, 3]
        if labels == (1, 2, 3, 1):
            assert worst[:2] == [0, 1]
    # For any fixed set of specified stalls the count is at most q^(n-r-1).
    for (index, steps), count in failures.items():
        assert len(steps) == faces[index][0]+1
        assert count <= q**(n-len(steps))
    bound = sum(Fraction(comb(n, r)*2**r*comb(n-r, r+1), q**(r+1))
                for r in range(n))
    assert 0 < counts[True, False]
    assert 1-Fraction(counts[True, True], q**n) <= bound < 1
    print("Samples, perfect unpinned chains, all faces good, union bound:",
          q**n, counts[True, True]+counts[True, False], counts[True, True], bound)


if __name__ == "__main__":
    formulas(4)
    sampling()
