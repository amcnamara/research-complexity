"""Exact chain projection and degree-bounded triangle corrections. Python 3."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial

EMPTY = frozenset()


def cycle(e):
    return any((z, x) in e for x, y in e for j, z in e if y == j)


def star(v, labels):
    return frozenset((v, w) for w in labels if w != v)


def pair(e):
    return tuple(sorted(e))


def ends(matching):
    return frozenset(x for e in matching for x in e)


def clean(d):
    return Counter({k: v for k, v in d.items() if v})


def plus(d, key, coeff):
    if coeff and all((b, a) not in key for a, b in key):
        d[key] += coeff


def inc(d, f, coeff=1):
    for k, value in f.items():
        d[k] += coeff*value


def greedy(edges):
    seen = set()
    for e in sorted(edges, key=pair):
        if not seen.intersection(e):
            seen.update(e)
    return frozenset(seen)


def records(w, k):
    """(probability, signs, remaining literals). Sign variables face as in w."""
    def scan(rows, yes, left, prob):
        for index, e in enumerate(left):
            if rows.intersection(e):
                continue
            rest = left[index+1:]
            if len(yes) < k:
                yield from scan(rows.union(e), yes | {e}, rest, prob/2)
            prob /= 2
        unread = frozenset(e for e in w if e not in yes and
                           any(v in rows and pair(f) < pair(e)
                               for f in yes for v in e if v in f))
        yield prob, yes, unread

    yield from scan(EMPTY, EMPTY, sorted(w, key=pair), Fraction(1))


def chain(order):
    return frozenset(zip(order, order[1:]))


def orient(order):
    return frozenset(combinations(order, 2))


def local(order, signs, literals):
    tournament = orient(order)
    if not literals <= tournament:
        return 0
    return (-1)**len(signs - tournament)


def leaf(order, v, signs, literals):
    # Coefficients of the constant and the variables x_{center,v}.
    g = [local(order[:j]+(v,)+order[j:], signs, literals)
         for j in range(len(order)+1)]
    if g[0]:
        yield EMPTY, g[0]
    for j, a in enumerate(order):
        if g[j] != g[j+1]:
            yield frozenset({(a, v)}), g[j+1]-g[j]


def leaves(labels, order, signs, literals):
    out = {EMPTY: 1}
    for v in sorted(set(labels)-set(order)):
        factors = list(leaf(order, v, frozenset(e for e in signs if v in e),
                             frozenset(e for e in literals if v in e)))
        out = {key | e: c*b for key, c in out.items() for e, b in factors}
        if not out:
            break
    return out.items()


def inside(subset, edges):
    return frozenset((i, j) for i, j in edges if i in subset and j in subset)


def project(labels, cover, signs, literals, add=None):
    """P_cover or the triangle list for P_(cover+add) minus P_cover."""
    assert all(set(e) & cover for e in signs | literals)
    out = Counter()
    group = cover if add is None else cover | {add}
    sig, lit = inside(group, signs), inside(group, literals)
    for order in permutations(sorted(cover)):
        if add is None:
            multipliers = [(chain(order), local(order, sig, lit))]
        else:
            multipliers = []
            for j in range(1, len(order)):
                val = local(order[:j]+(add,)+order[j:], sig, lit)
                a, b = order[j-1:j+1]
                rest = chain(order)-{(a, b)}
                cyc = frozenset({(a, b), (b, add), (add, a)})
                multipliers.extend([(rest | cyc, val),
                                    (rest | {(y, x) for x, y in cyc}, val)])
        for f, c in leaves(set(labels) - {add}, order, signs, literals):
            for edges, v in multipliers:
                if v:
                    out[edges | f] += v*c
    return clean(out)


def transfer(labels, w, k, cover=None):
    """Truncated map in forests, or a triangle expansion if supplied a small cover."""
    total = Counter()
    if cover is not None:
        assert len(cover) <= k and cycle(w)
        assert all(set(e) & cover for e in w)
        assert not project(labels, cover, EMPTY, w)
    for prob, signs, lit in records(w, k):
        active = ends(signs)
        if cover is None:
            inc(total, project(labels, active, signs, lit), prob)
        else:
            for c, coeff in ((cover, prob), (active, -prob)):
                for v in sorted((cover | active)-c):
                    change = project(labels, c, signs, lit, v)
                    assert all(len(f) <= len(labels) and cycle(f) for f in change)
                    inc(total, change, coeff)
                    c = c | {v}
    return clean(total)


def evaluate(f, x):
    return sum(c for w, c in f.items() if w <= x)


def orientations(labels):
    pairs = list(combinations(labels, 2))
    for bits in product((False, True), repeat=len(pairs)):
        yield frozenset(e if v else e[::-1] for e, v in zip(pairs, bits))


def check_forest(labels, f):
    for e in f:
        assert len(e) < len(labels)
        assert len({j for i, j in e}) == len(e)
        used = set()
        for _ in labels:
            used.update(v for v in labels if all(b != v or a in used for a, b in e))
        assert used == set(labels)


def exhaustive(n):
    labels = tuple(range(n))
    pairs = tuple(combinations(labels, 2))
    cube = tuple(orientations(labels))

    @cache
    def brute(mask):
        # No grouping: read every subset in the sign expansion. Use one reference
        # direction per pair, including on the characters of reversed literals.
        rows = greedy(mask)
        f = project(labels, rows, mask, EMPTY)
        return tuple(evaluate(f, x) for x in cube)

    seen = triangles = compared = 0
    for ternary in product((0, 1, -1), repeat=len(pairs)):
        w = frozenset(e if b == 1 else e[::-1] for e, b in zip(pairs, ternary) if b)
        checks = []
        for i in range(len(w)+1):
            for s in combinations(w, i):
                mask = frozenset(pair(e) for e in s)
                checks.append((len(greedy(mask))//2, (-1)**sum(a > b for a, b in s),
                               brute(mask)))
        for k in sorted({1, n//2}):
            f = transfer(labels, w, k)
            check_forest(labels, f)
            for j, x in enumerate(cube):
                actual = evaluate(f, x)
                assert actual * 2**len(w) == sum(c*r[j] for h, c, r in checks if h <= k)
                if any(w <= star(v, labels) for v in labels):
                    assert actual == int(w <= x)
            seen += 1
        if cycle(w):
            triangles += 1
            for cut in range(2, n+1):
                for a in combinations(labels, cut):
                    cover = frozenset(a)
                    if not all(set(e) & cover for e in w):
                        continue
                    g = transfer(labels, w, cut, cover)
                    assert all(evaluate(g, x) == evaluate(f, x) for x in cube)
                    compared += 1
    print(n, "scans", seen, "triangle patterns", triangles, "cover expansions", compared)


def adversaries(n=7):
    labels = tuple(range(n))
    common = star(0, labels[2:]) | star(1, labels[2:])
    triangle = frozenset({(0, 1), (1, 2), (2, 0)})
    for w in (common - {(0, 2)} | triangle,
              common - {(0, 2), (0, 3)} | triangle | {(3, 0)}):
        assert len(w) > n
        f = transfer(labels, w, 2)
        g = transfer(labels, w, 2, frozenset({0, 1}))
        assert all(len(e) <= n and cycle(e) for e in g)
        # Compare as multilinear polynomials, not just on a sample of inputs.
        assert reduce_poly(f) == reduce_poly(g)
        print("overlap", n, len(w), "forest terms", len(f), "triangles", len(g),
              "mass", sum(map(abs, g.values())), "max degree", max(map(len, g), default=0))


def reduce_poly(f):
    out = Counter()
    for w, c in f.items():
        pos = frozenset((a, b) for a, b in w if a < b)
        neg = [(b, a) for a, b in w if a > b]
        for i in range(len(neg)+1):
            for s in combinations(neg, i):
                out[pos | set(s)] += (-1)**i*c
    return clean(out)


if __name__ == "__main__":
    for size in (3, 4):
        exhaustive(size)
    adversaries()
