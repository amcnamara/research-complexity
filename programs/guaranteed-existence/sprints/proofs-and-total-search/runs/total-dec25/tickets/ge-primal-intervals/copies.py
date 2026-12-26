"""Test diagonal substitutions, including identifications, contradictions and guard."""
from collections import Counter
from itertools import combinations, permutations
from math import comb
from fractions import Fraction

import coherent as co
from joint import cyclic
from exceptions import add


def substitute(i, j, m, q, count):
    """A pair literal becomes a constant or an ordered pair on m labels."""
    row, s = divmod(i, q*m)
    col, t = divmod(j, q*m)
    if row != col or row >= count or s//q == t//q:
        return i < j
    return (s//q, t//q)


def project(edges, m, q, count):
    seen = set()
    for i, j in edges:
        literal = substitute(i, j, m, q, count)
        if literal is True:
            continue
        if literal is False or literal[::-1] in seen:
            return None
        seen.add(literal)
    return frozenset(seen)


def lift(x, n, m, q, count):
    out = set()
    for i, j in combinations(range(n), 2):
        literal = substitute(i, j, m, q, count)
        out.add((i, j) if literal is True or literal in x else (j, i))
    return out


def check():
    m, q, count, n = 4, 2, 2, 21
    roots = tuple(range(m))
    v, a = tuple(range(n)), tuple(range(n-4))
    small = (co.tournament(roots, b) for b in range(1 << comb(m, 2)))
    rows = [(x, lift(x, n, m, q, count)) for x in small]
    full = (1 << len(rows))-1
    source = {e: sum(1 << j for j, (x, _) in enumerate(rows) if e in x)
              for e in permutations(roots, 2)}
    target = {e: sum(1 << j for j, (_, y) in enumerate(rows) if e in y)
              for e in permutations(v, 2)}

    def mask(lut, edges):
        value = full
        for edge in edges:
            value &= lut[edge]
        return value

    totals = Counter()
    for triple in combinations(v, 3):
        for triangle in cyclic(triple):
            base = mask(target, triangle)
            for e, hits in target.items():
                result = project(triangle | {e}, m, q, count)
                actual = hits & base
                if result is None:
                    assert actual == 0
                    totals["zero"] += 1
                else:
                    assert actual == mask(source, result) and co.cycle(result)
                    totals[len(result)] += 1
    for i in v:
        star = co.star(v, i)
        for e, hits in target.items():
            result = project(star | {e}, m, q, count)
            actual = hits & mask(target, star)
            if result is None:
                assert actual == 0
            else:
                assert actual == mask(source, result)
                assert any(co.star(roots, j) <= result for j in roots)
    print("projected triangles plus one edge", dict(totals), "stars", n*len(target))

    # Check by evaluating factors. The fixed center is last in the transitive tail.
    co.appendix = co.pinned(co.BASE, "ge-primal/verify.py")["appendix"]
    ga, gv = co.listing(a, 3), co.listing(v, 3)
    hits = 0
    for x, y in rows:
        assert all((i*q, j*q) in y for i, j in x)
        if len({j for _, j in x}) < m:
            continue
        assert min(sum(b == i and j in a for j, b in y) for i in a) >= q
        assert min(sum(b == i for _, b in y) for i in v) >= q
        assert co.score(ga, y) == co.score(gv, y) == 0
        assert not any(i == n-1 for i, _ in y)
        hits += 1

    # Attach an error on a tournament with a source. Use both blocks and mix
    # literals across them. Coefficients collide after projection.
    def shift(edges, k):
        return frozenset((i*q+k, j*q+k) for i, j in edges)

    lifted = Counter()
    for c, term in co.appendix(list(roots)):
        for k, weight in [(0, Fraction(4, 3)), (m*q, Fraction(-1, 3))]:
            add(lifted, weight*c, shift(term, k) | shift([min(term)], m*q-k))
    error = co.star(roots, 3) | cyclic((0, 1, 2))[0]
    add(lifted, 1, shift(error, 0))
    add(lifted, 7, shift(error, 0) | shift([(1, 0)], m*q))
    pulled = Counter()
    for e, weight in lifted.items():
        h = project(e, m, q, count)
        if h is not None:
            assert co.cycle(h)
            pulled[h] += weight
    guarded = pulled.copy()
    for i in roots:
        star = co.star(roots, i)
        add(guarded, 1, star)
        for e, weight in pulled.items():
            add(guarded, -weight, e | star)
    guarded = co.compact(guarded)
    errors = 0
    for x, y in rows:
        value = co.score(pulled, x)
        assert value == co.score(lifted, y)
        assert value == int(len({j for _, j in x}) == m) + int(error <= x)
        errors += int(error <= x)
        assert co.score(guarded, x) == 1
    assert sum(map(abs, guarded.values())) <= m+(m+1)*sum(map(abs, pulled.values()))
    assert errors == 1 and hits == 32
    union_test(roots, pulled)
    print("mixed misses", hits, "source errors corrected", errors,
          "terms before, pulled, guarded", len(lifted), len(pulled), len(guarded))


def union_test(u, pulled):
    """Test both routes for the union, including inputs outside both domains."""
    from exceptions import array
    v = tuple(range(6))
    old = co.listing(v, 3)
    for i in v:
        old[co.star(v, i)] += 1
    via_guard = pulled.copy()
    direct = Counter()
    for c, e in co.appendix(list(u)):
        direct[frozenset(e)] += c
    for i in u:
        star = co.star(u, i)
        for e, c in old.items():
            add(via_guard, c, e | star)
            add(direct, c, e | star)
        for e, c in pulled.items():
            add(via_guard, -c, e | star)
    via_guard, direct = map(co.compact, (via_guard, direct))

    def values(table):
        tri = Counter()
        rest = Counter()
        for e, c in table.items():
            assert len(e) <= len(v)+len(u)-1
            if co.cycle(e):
                tri[e] = c
            else:
                assert any(co.star(v, i) <= e for i in v)
                rest[e] = c
        for bits, val in enumerate(array(v, tri, len(v)+len(u)-1)):
            yield val + co.score(rest, co.tournament(v, bits))

    added = 0
    for bits, triple in enumerate(zip(values(old), values(via_guard), values(direct))):
        x = co.tournament(v, bits)
        oldval, new, alt = triple
        won = any(co.star(u, i) <= x for i in u)
        assert new == alt == (oldval if won else 1)
        added += int(not won and oldval != 1)
    assert added
    print("six-label union with four representatives", "corrected", added,
          "guarded support", len(via_guard), "direct support", len(direct))


if __name__ == "__main__":
    check()
