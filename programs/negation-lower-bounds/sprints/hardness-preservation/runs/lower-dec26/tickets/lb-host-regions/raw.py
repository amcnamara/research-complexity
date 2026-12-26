"""Check equivalence on a slice and the restricted query certificate."""
from itertools import combinations, product
from random import Random


def subsets(space, size):
    return [sum(1 << i for i in a) for a in combinations(space, size)]


def lit(x, i, s):
    return x >> i & 1 == s


def cases():
    rng = Random(436)
    words = subsets(range(8), 4)
    prices = distinct = strict = hits = 0
    for _ in range(40):
        # An OR of signed literals and one arbitrary local function.
        clauses = []
        for j in range(7):
            raw = [(i, rng.randrange(2)) for i in rng.sample(range(8), 1+j % 3)]
            pos, table = 2*rng.randrange(4), rng.randrange(1, 15)
            clauses.append(({x for x in words if any(lit(x, i, s) for i, s in raw)},
                            {x for x in words if table >> (x >> pos & 3) & 1}))
        # Duplicate residual functions can arise even without redundant
        # input clauses. Add clauses sharing just their literal part.
        clauses.append((clauses[1][0], clauses[3][1]))
        clauses.append((clauses[2][0], clauses[0][1]))
        passed = {x for x in words if all(x in r or x in p for r, p in clauses)}
        keys = {tuple(i for i, (_, p) in enumerate(clauses) if x not in p)
                for x in passed}
        menu = {frozenset(set(words).intersection(*(clauses[i][0] for i in key)))
                for key in keys}
        allow = set()
        for g in menu:
            allow.update(x for x in g if all(x in p for r, p in clauses if not g <= r))
        assert allow == passed
        prices += len(keys)
        distinct += len(menu)
        strict += len(menu) < len(keys)
        hits += len(passed)
    return prices, distinct, strict, hits


def records():
    rng = Random(8131)
    # Adaptive trees, including ones starting outside the enlargement.
    def tree(unused, levels):
        if not levels or (levels < 3 and not rng.randrange(3)):
            return rng.randrange(2)
        i = rng.choice(unused)
        return (i, *(tree([j for j in unused if j != i], levels-1) for _ in range(2)))

    def trace(f, x, j):
        record = []
        while isinstance(f, tuple):
            i = f[0]
            bit = x >> i & 1
            if i in j:
                record.append((i, bit))
            f = f[bit+1]
        return f, sorted(record)
    tests = proper = omitted = 0
    for _ in range(36):
        f = tree(list(range(9)), 5)
        j = rng.sample(range(9), 6)
        for base, t in product(subsets(sorted(set(range(9))-set(j)), 1), subsets(j, 2)):
            value, r = trace(f, base | t, j)
            omitted += not r
            for z in subsets(j, 2):
                if all(lit(z, i, bit) for i, bit in r):
                    assert trace(f, base | z, j) == (value, r)
                    tests += 1
                    proper += z != t
    return tests, proper, omitted


if __name__ == "__main__":
    print("masks, functions, strict systems, passes", cases())
    print("preserved, distinct, empty", records())
