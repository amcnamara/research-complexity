"""Finite tests of tagged price faces. All calculations use integers."""
from itertools import combinations, product
from math import ceil, log2
from random import Random


def near(a, x):
    return any(u == v for u, v in zip(a, x, strict=True))


def tag(x, perms):
    return sum(p[v] for p, v in zip(perms, x, strict=True))


def check_tags():
    m = 4
    triples = list(product(range(m), repeat=3))
    # All eight sign choices give separating affine sums here.
    orders = (list(range(m)), list(reversed(range(m))))
    test = list(product(orders, repeat=3))
    data = {x: tuple(tag(x, s) for s in test) for x in triples}
    collisions = max(sum(a == b for a, b in zip(data[x], data[y], strict=True))
                     for x, y in combinations(triples, 2))
    assert collisions <= 7
    # Each tag bank has one label for each possible sum. A single
    # violated bank increases the sum of squared residuals strictly.
    assert all(sum((u-v)**2 == 0 for u in range(3*m-2)) == 1
               for values in data.values() for v in values)
    rng = Random(818)
    extra = [tuple(rng.sample(range(m), m) for _ in range(3)) for _ in range(19)]
    code = {x: {(i, x[i], h, tag(x, s))
                for i in range(3) for h, s in enumerate(test+extra)}
            for x in triples}
    T = set(rng.sample(triples, 17))
    total = masks = matching = count = 0
    for a in T:
        local = {y for y in T if y != a and near(a, y)}
        far = sorted(y for y in T if not near(a, y) and (a[0], a[1], y[2]) not in T)
        for j in range(1, m):
            for F in combinations(far, j):
                if any(near(u, v) for u, v in combinations(F, 2)):
                    continue
                S = local.union(F)
                seen = {}
                for x in S:
                    for c in code[x]:
                        seen[c] = seen.get(c, 0)+1
                for x in triples:
                    if x == a:
                        continue
                    assert any(seen.get(c, 0) == int(x in S) for c in code[x])
                    total += 1
                third = {a[2]} | {x[2] for x in F}
                for x in S | {a}:
                    j0 = (x[0] == a[0])+(x[1] == a[1])+(x[2] in third)
                    assert (j0-1)*(j0-2)//2 == int(x == a)
                    masks += 1
                matching += 1
        count += len(local)
    return collisions, count, matching, total, masks


def check_fibers():
    # All matchings of a three-letter alphabet at all sizes.
    n = 3
    triples = list(product(range(n), repeat=3))
    count = 0
    for s in range(1, n+1):
        for I in combinations(triples, s):
            if any(near(x, y) for x, y in combinations(I, 2)):
                continue
            for y in triples:
                assert sum(near(x, y) for x in I) <= 3
                count += 1
            events = [{(a[0], a[1], b[2]) for b in I} for a in I]
            assert len(set.union(*events)) == s*s
    return count


def check_payment():
    # Realize the small inverse-cardinality charge with several
    # overlapping matchings of different sizes.
    rng = Random(331)
    m = 71
    a = (0, 0, 0)
    I = [[a] + list(zip(*(rng.sample(range(1, m), s-1) for _ in range(3)), strict=True))
         for s in (24, 36, 51, 60)]
    from fractions import Fraction as F
    assert sum(F(1, len(x)) for x in I) < F(1, 8)
    bad = set(range(10))
    chosen = []
    for match in I:
        assert 8*len(chosen) < len(match)
        avail = [v for v in match if v[2] not in bad and all(not near(v, u) for u in chosen)]
        chosen.append(avail[0])
    for j in range(4):
        assert any(v in I[j] for v in chosen)
    # Check the numerical estimates in the two probability bounds.
    for m in (16, 64, 512, 4096):
        H = 128*ceil(log2(m))
        g = H//14
        assert 3*m**6 * 2**35 < 2**(4*g)
        assert 2*m**3 < 2**(2*ceil(4*log2(m)))
    return len(chosen)


if __name__ == "__main__":
    print("collisions, neighbors, enlarged faces, private pairs, hits", *check_tags())
    print("matching bounds, simultaneous choices", check_fibers(), check_payment())
