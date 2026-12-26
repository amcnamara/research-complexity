"""Small exact checks for the inverse law and degree-preserving demands."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod, ceil, sqrt
from random import Random


def backwards():
    cases = choices = 0
    for block in [[(0, 1), (0, 2), (3, 4), (3, 5)],
                  [(0, 1), (2, 3), (4, 5)]]:
        groups = [[frozenset((i+s, j+s)) for i, j in block] for s in (0, 6)]
        for x in product([0, 1], repeat=2):
            for b in (1, 2):
                forward = Counter()
                for u in combinations(range(12), 4):
                    d = frozenset(u)
                    low = [[e for e in g if not e & d] for g in groups]
                    if any(len(g) < b for g in low):
                        continue
                    den = prod(comb(len(g), b)*b for g in low)
                    for sets in product(*(combinations(g, b) for g in low)):
                        for live in product(*sets):
                            y = d.union(*(e for i, e in enumerate(live) if x[i]))
                            forward[y] += F(1, den)
                            choices += 1
                for u in combinations(range(12), 4+2*sum(x)):
                    y = frozenset(u)
                    value = F(1)
                    for g, bit in zip(groups, x):
                        if not bit:
                            if sum(not e & y for e in g) < b:
                                value = F(0)
                            continue
                        weight = F(0)
                        for e in g:
                            if e <= y:
                                num = sum(not f & (y-e) for f in g)
                                if num >= b:
                                    weight += F(1, num)
                        value *= weight
                    assert value == forward[y]
                    cases += 1
    print("inverse profiles, marked placements", cases, choices)


def recovery():
    checks = 0
    for m in (1, 2):
        n = 4*m+1
        for y in product((0, 1), repeat=n):
            answers = set()
            for erasures in combinations(range(n), m):
                vis = [x for i, x in enumerate(y) if i not in erasures]
                for bit in (0, 1):
                    if vis.count(1-bit) <= m:
                        answers.add(bit)
                checks += 1
            assert len(answers) <= 1
    print("message erasure tests", checks)


def switches():
    rng = Random(412)
    v, m = 1024, 2
    k = v//2
    core = k+2*m
    n = comb(v, 2)
    width = n.bit_length()
    length = m*width*(4*m+1)
    side = ceil(sqrt(length))
    grid = core+4*side
    blocks = [(core+2*(s//side), core+2*side+2*(s % side)) for s in range(length)]
    left = range(grid, v-1, 2)
    def key(i, j):
        return (min(i, j), max(i, j))
    # Fixed background, with a reserved clique pool and internal storage.
    bg = set(combinations(range(core), 2))
    cells = {(i+a, j+b) for i, j in blocks for a in range(2) for b in range(2)}
    free = [e for e in combinations(range(v), 2) if e not in bg and e not in cells]
    bg.update(rng.sample(free, n//2-len(bg)-2*length))
    deg = Counter(i for e in bg for i in e)
    for i, j in blocks:
        deg.update((i, i+1, j, j+1))
    assert len(bg)+2*length == n//2
    attacks = changed = errors = 0
    tests = [(0, 1), (1, 2), (0, core), (grid, grid+1), (0, grid+2)]
    tests += blocks[:12] + [rng.choice(free) for _ in range(12)]
    for demanded in combinations(tests, m):
        # Each address names its index in the edge order.
        names = [i*(2*v-1-i)//2+j-i for i, j in demanded]
        message = [int(b) for name in names for b in f"{name:0{width}b}" for _ in range(4*m+1)]
        high = {(i+a, j+(a ^ b)) for (i, j), b in zip(blocks, message) for a in (0, 1)}
        used = {i for e in demanded for i in e}
        remove, add = set(), set()
        for i, j in demanded:
            if (i, j) not in bg and (i, j) not in high:
                continue
            u = next(u for u in left if u not in used and u+1 not in used
                     and (u, u+1) in bg and key(i, u) not in bg and key(j, u+1) not in bg)
            remove.update([(i, j), (u, u+1)])
            add.update([key(i, u), key(j, u+1)])
            used.update([u, u+1])
            changed += 1
        assert all(e in remove or (e not in bg and e not in high and e not in add) for e in demanded)
        assert Counter(i for e in remove for i in e) == Counter(i for e in add for i in e)
        assert sum(deg.values()) == 2*(n//2)
        damage = len(set(blocks) & remove)
        assert damage <= m
        errors += damage
        assert core - sum(i < core for i in used) >= k
        attacks += 1
    print("same-degree tests, switches, damaged symbols", attacks, changed, errors)


if __name__ == "__main__":
    backwards()
    recovery()
    switches()
