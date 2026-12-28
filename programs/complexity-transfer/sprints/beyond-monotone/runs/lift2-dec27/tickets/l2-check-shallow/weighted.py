"""Finite tests for the correlated restriction and the positive certificate step.

All comparisons use integers. None of these sample sizes certify asymptotics.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb

FREE = -1
BITS = (0, 1)


def states(n):
    return product((FREE, 0, 1), repeat=n)


def imbalance(row):
    return abs(row.count(0) - row.count(1))


def scaled(row, q):
    # theta = 1/q, clear denominators by (2q)^len(row).
    n = len(row)
    return (1 << (n - imbalance(row))) * q ** (n - row.count(FREE))


def star_checks():
    sites = tails = imbalances = 0
    for q, n in product((64, 128, 576), range(1, 10)):
        weights = {r: scaled(r, q) for r in states(n)}
        by_stars = Counter()
        strata = defaultdict(Counter)
        for r, m in weights.items():
            by_stars[r.count(FREE)] += m
            strata[r.count(FREE)][imbalance(r)] += m
            for i, x in enumerate(r):
                if x == FREE:
                    a, b = (weights[r[:i] + (v,) + r[i+1:]] for v in BITS)
                    assert m + a + b <= 3 * q * m
                    assert q * m <= 2 * min(a, b)
                    sites += 1
        total = sum(by_stars.values())
        lhs = rhs = 0
        for k in range(n + 1):
            lhs += by_stars[k]
            rhs += comb(n, k) * (3 * q - 1)**(n - k)
            assert lhs * (3 * q)**n <= rhs * total
            tails += 1
            for a in range(n - k + 1):
                tail = sum(m for d, m in strata[k].items() if d > a)
                assert tail * 2**a <= 4 * by_stars[k]
                imbalances += 1
    print("site, cumulative star and conditional imbalance tests", sites, tails, imbalances)


def signed_checks():
    # Every ordered pair of distinct terms, plus all triples in a fixed order.
    # Width at most 2. Dualizing the DNF gives the corresponding CNF.
    terms = [tuple(zip(s, b)) for length in (1, 2)
             for s in combinations(range(4), length) for b in product(BITS, repeat=length)]
    rs = list(states(4))
    q = 128
    weights = [{r: scaled(r[:i], q) * scaled(r[i:], q) for r in rs} for i in (1, 2)]
    totals = [sum(m.values()) for m in weights]

    def free(term, r):
        if any(r[i] == 1 - b for i, b in term):
            return None
        return tuple((p, i, b) for p, (i, b) in enumerate(term) if r[i] == FREE)

    lookup = {t: {r: free(t, r) for r in rs} for t in terms}

    def paths(dnf, r, image, code=()):
        # Stop at first whole term with total length >= 2.
        if len(code) >= 2:
            yield image, code
            return
        live = [lookup[t][r] for t in dnf]
        if () in live or not any(live):
            return
        group = next(g for g in live if g)
        changed = list(image)
        for _, i, b in group:
            assert changed[i] == FREE
            changed[i] = b
        for bits in product(BITS, repeat=len(group)):
            record = list(code)
            child = list(r)
            for k, ((position, i, _), v) in enumerate(zip(group, bits)):
                child[i] = v
                record.append(4 * position + 2 * (k + 1 == len(group)) + v)
            yield from paths(dnf, tuple(child), tuple(changed), tuple(record))

    families = bad_count = extensions = overshoots = 0
    for dnfs in (permutations(terms, 2), combinations(terms, 3)):
        for dnf in dnfs:
            families += 1
            seen = {}
            bad = set()
            for r in rs:
                for image, code in paths(dnf, r, r):
                    # Verify injectivity by collision search, without invoking a decoder.
                    assert seen.setdefault((image, code), r) == r
                    bad.add(r)
                    extensions += 1
                    length = len(code)
                    assert 2 <= length <= 3 and max(code) < 8
                    overshoots += length == 3
                    for m in weights:
                        assert m[r] * q**length <= m[image] * 2**length
            bad_count += len(bad)
            for m, total in zip(weights, totals):
                # (8u/q)^2 + (8u/q)^3 = 9/512 at u=2.
                assert 512 * sum(m[r] for r in bad) <= 9 * total
    assert overshoots > 0
    print("signed families, bad cases, paths and overshoots",
          families, bad_count, extensions, overshoots)


def product_checks():
    # Two source vertices with two possible addresses. Rows use matching cells.
    rows = {(1, 0, 1, 0), (0, 1, 0, 1), (1, 1, 1, 1)}
    columns = {(a, b, 1 - a, 1 - b) for a, b in product(BITS, repeat=2)}

    def f(x):
        return (x[0] and x[2]) or (x[1] and x[3])

    def maj(x):
        return int(2 * sum(x) > len(x))

    assert all(map(f, rows)) and not any(map(f, columns))
    # The discarded copy is infeasible for every completion without the bypass.
    for x in product(BITS, repeat=4):
        good = [maj((1, 0, t)) for t in x]
        bad = [maj((0, 0, t)) for t in x]
        assert tuple(good) == x and not f(bad)
        assert (f(good) and (f(bad) or maj((1, 0, 1)))) == f(x)
        assert not (f(good) and (f(bad) or maj((1, 0, 0))))
    # The first test is constant on positives. It drops on a negative.
    # The second changes description with the earlier NOT output.
    def transcript(x):
        a = x[0][0] or x[0][1]
        # The signed paths together compute a positive function for fixed a.
        t, u, v = x[1][0], x[2][1], x[3][3]
        reached = ((1 - t) and u) or (t and u) or (t and v)
        assert reached == (u or (t and v))
        b = reached if a else (x[0][2] or x[3][3])
        return a, b

    r = (0, 1, 0, 1)
    pos = [(x, r, r, y) for x, y in product(rows, repeat=2)]
    neg = [(x, r, r, y) for x, y in product(columns, rows)]
    assert {transcript(x) for x in pos} == {(1, 1)}
    assert {transcript(x)[0] for x in neg} == set(BITS)
    print("bypass settings, positive and negative certificate cases", 16, len(pos), len(neg))


if __name__ == "__main__":
    star_checks()
    signed_checks()
    product_checks()
