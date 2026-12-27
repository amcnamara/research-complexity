"""Exact finite checks for two successive restrictions and a reversible walk."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product, permutations


def subtuples(xs, coords):
    for k in range(len(coords)+1):
        for pos in combinations(coords, k):
            bins = defaultdict(list)
            for x in xs:
                bins[tuple(x[i] for i in pos)].append(x)
            for subset in bins.values():
                yield pos, subset


def choose(xs, coords, weight):
    it = subtuples(xs, coords)
    frozen, block = max(it, key=lambda pair: len(pair[1])*weight**len(pair[0]))
    assert len(block)*weight**len(frozen) >= len(xs)
    free = tuple(i for i in coords if i not in frozen)
    for pos, subset in subtuples(block, free):
        assert len(subset)*weight**len(pos) <= len(block)
    return frozen, block, free


def restrictions():
    trials = blocks = 0
    # s = 1, K = 8, w = 2, local extraction threshold = 1/8.
    universe = list(product(range(8), repeat=3))
    for coeff in ((0, 1, 1), (1, 2, 3), (1, -1, 0), (1, 1, 4)):
        for modulus in range(2, 13):
            xs = [x for x in universe if sum(a*b for a, b in zip(coeff, x)) % modulus == 0]
            G, ys, free = choose(xs, (0, 1, 2), 4)
            assert len(xs)*2**len(G) <= len(universe)
            for j in range(3):
                groups = defaultdict(list)
                for y in ys:
                    groups[(y[j]+y[(j+1) % 3]) % 4].append(y)
                leftover = 0
                for a in groups.values():
                    while len(a)*8 >= len(ys):
                        F, b, rest = choose(a, free, 2)
                        assert len(F) <= 3 and len(b)*4**len(F) <= len(ys)
                        assert all(max(Counter(y[h] for y in b).values())*2 <= len(b)
                                   for h in rest)
                        a = [x for x in a if x not in b]
                        blocks += 1
                    leftover += len(a)
                assert leftover*2 <= len(ys)
                trials += 1
    # Uniform singleton marginals cannot replace the subset condition.
    # On four identical coordinates three bits of local state can force all four.
    diag = [(i,)*4 for i in range(8)]
    assert all(max(Counter(x[j] for x in diag).values())*4 <= len(diag) for j in range(4))
    assert max(Counter(diag).values())*4**4 > len(diag)
    assert len(choose(diag, (0, 1, 2, 3), 4)[0]) == 4
    print(f"partitions {trials}, local blocks {blocks}, diagonal correlation caught")


def walk():
    # Different unequal blocks at every cut, no independence approximation.
    parts = (((0, 1, 4), (2, 3)), ((0, 2), (1,), (3, 4)), ((0,), (1, 2, 3, 4)))
    sizes = [{i: frozenset(b) for b in par for i in b} for par in parts]
    law = {}
    for x in product(range(5), repeat=4):
        if any(x[j+1] not in sizes[j][x[j]] for j in range(3)):
            continue
        wt = rev = Fraction(1, 5)
        for j in range(3):
            wt /= len(sizes[j][x[j]])
            rev /= len(sizes[j][x[j+1]])
        assert wt == rev
        law[x] = wt
    assert sum(law.values()) == 1
    for j in range(4):
        assert all(sum(v for x, v in law.items() if x[j] == k) == Fraction(1, 5)
                   for k in range(5))
    checks = 0
    for j in range(3):
        for backwards in (False, True):
            grouped = defaultdict(Counter)
            for x, v in law.items():
                side, nxt = (x[j+1:], x[j]) if backwards else (x[:j+1], x[j+1])
                grouped[side][nxt] += v
            for side, mass in grouped.items():
                p = side[0 if backwards else -1]
                assert set(mass) == sizes[j][p] and len(set(mass.values())) == 1
                checks += 1
    print(f"walks {len(law)}, two-sided conditional laws {checks}")


def signs():
    total = safe = 0
    # Each of three probes names two endpoints. A planted hit is equality
    # of the two proposed labels to the respective selected labels.
    choices = list(product((0, 1), repeat=2))
    for vectors in product(choices, repeat=3):
        fixed = [{i for i in (0, 1) if a[i] == b[i]} for a, b in zip(vectors, vectors[1:])]
        for probes in product(choices, repeat=3):
            total += 1
            if any(vectors[i][h] == probes[j][h] and h not in fixed[i if i < j else i-1]
                   for i, j in permutations(range(3), 2) for h in (0, 1)):
                continue
            hits = {p for x, p in zip(vectors, probes) if x == p}
            assert all((x == p) == (p in hits) for x, p in zip(vectors, probes))
            safe += 1
    # Omitting propagation from the right allows a negative then a positive.
    vectors, probes = [(0, 0), (1, 1)], [(1, 1), (1, 1)]
    assert not any(vectors[0][h] == probes[1][h] for h in (0, 1))
    hits = {p for x, p in zip(vectors, probes) if x == p}
    assert vectors[0] != probes[0] and probes[0] in hits
    print(f"probe histories {total}, consistent surviving histories {safe}")


if __name__ == '__main__':
    restrictions()
    walk()
    signs()
