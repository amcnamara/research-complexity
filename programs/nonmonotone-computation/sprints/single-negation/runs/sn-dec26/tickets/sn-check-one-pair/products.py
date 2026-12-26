"""Exhaust every set family on three proofs and all 3 x 3 product queries.

Bit masks use the first three positions for mode 0 and the next three for
mode 1. Mixed lifts are rejected. Empty and duplicate columns can be
dropped because they never affect a prime or a nonempty product cover.
"""
from functools import cache
from itertools import product


def union(masks):
    z = 0
    for m in masks:
        z |= m
    return z


def primes(family):
    return tuple(sorted(m for m in family
                        if union(j for j in family if j != m and j & m == j) != m))


def profiles():
    """Distinguish bare, non-bare, and both representatives of a maximum."""
    for choice in range(128):
        old = {i + 1 for i in range(7) if choice >> i & 1}
        basis = primes(old)
        maximum = union(old)
        modes = [(None, old)]
        if maximum in old:
            modes += [(maximum, old), (maximum, old - {maximum})]
        for bare, side in modes:
            new = {x << shift for x in side for shift in (0, 3)}
            if bare is not None:
                new.add(bare * 9)
            lifted = primes(new)
            expect = {y for x in basis for y in
                      ((x, x << 3) if x in side else (x * 9,))}
            assert set(lifted) == expect and len(lifted) <= 2 * len(basis)
            yield side, basis, lifted


@cache
def rectangles(left, right, width):
    return tuple(sum(b << (width * i) for i in range(width) if a >> i & 1)
                 for a in left for b in right)


def passes(target, left, right, width):
    return union(z for z in rectangles(left, right, width)
                 if z & target == z) == target


def checks():
    pool = list(profiles())
    tests = misses = 0
    for rel in range(1, 512):
        cells = [(i, j) for i, j in product(range(3), repeat=2)
                 if rel >> (3*i+j) & 1]
        # Every fixed opposite proof gives a context with a sibling.
        rows = {sum(1 << j for i, j in cells if i == a) for a in range(3)} - {0}
        cols = {sum(1 << i for i, j in cells if j == b) for b in range(3)} - {0}
        left = {(l, t) for ext, l, t in pool if cols <= ext}
        right = {(r, t) for ext, r, t in pool if rows <= ext}
        low = sum(1 << (6*i+j) for i, j in cells)
        high = low << 21
        assert left and right
        for (l, tl), (r, tr) in product(left, right):
            ok = passes(rel, l, r, 3)
            # Check each pure parent column and the combined one.
            for target in (low, high, low | high):
                assert passes(target, tl, tr, 6) == ok, (rel, l, r, tl, tr, target)
            tests += 1
            misses += int(not ok)
    print(f"family profiles={len(pool)}  relations=511  product cases={tests}"
          f"  failing before tags={misses}")


def repeated():
    # Each child has a choice of three labels. One context accepts
    # unequal choices K and another accepts all pairs. Extra occurrences
    # share a physical gate, but subproofs are chosen independently.
    K = sum(1 << (3*i+j) for i, j in product(range(3), repeat=2) if i != j)
    all_pairs = (1 << 9) - 1
    basis = primes({3, 5, 6, 7})
    assert not passes(K, basis, basis, 3) and passes(all_pairs, basis, basis, 3)
    # In a family with both kinds of representative of K, the
    # combined column splits. With only a bare representative it cannot.
    assert primes({K, K << 9, K | (K << 9)}) == (K, K << 9)
    assert primes({K | (K << 9)}) == (K | (K << 9),)

    # V uses three alternatives on each side. The high producer, apart
    # from a private always-rejected completion, is sV + tV + u(VV)V.
    # Its two tagged paths define K. Every u-context gives the full
    # column. The two tags together can affect the guard on raw words.
    s, t, u = 64, 128, 256
    cube = range(512)
    labels = [1 << (j // 3) | 8 << (j % 3) for j in range(9)]

    def guard(d):
        overlap = d & (d >> 3) & 7
        return bool(((d & (s | t)) and overlap) or
                    ((d & s) and (d & t) and (d & 1)))

    good = {a for a in labels if not guard(s | a)}
    assert good == {a for j, a in enumerate(labels) if K >> j & 1}
    assert good == {a for a in labels if not guard(t | a)}
    all_terms = {flag | a for flag, a in product([s, t], labels)}
    all_terms |= {u | a | b | c for a, b, c in product(labels, repeat=3)}

    # At the V occurrences in the u branch use all passing products
    # from K and full. The Python sentinel None marks a hole.
    marked = {(s, 1), (t, 1)}
    unmarked = set()
    partial = fills = 0
    for triple in product([None, *labels], repeat=3):
        e = u | union(z for z in triple if z is not None)
        holes = triple.count(None)
        if not holes:
            unmarked.add(e)
            continue
        marked.add((e, holes))
        for completion in product(good, repeat=holes):
            d = e | union(completion)
            assert d in all_terms and not guard(d)
            fills += 1
        for a in set(labels) - good:
            if any(z in good for z in triple):
                partial += 1
            # Synchronized replacement can shrink the support.
            assert (u | a) in all_terms
            assert (u | a) & (e | a) == u | a
            assert not guard(u | a)

    assert all((u | a) in unmarked for a in labels)

    def enabled(terms):
        return [any((a & x) == a for a in terms) for x in cube]

    f = enabled([d for d in all_terms if not guard(d)])
    high = enabled(all_terms)
    data = enabled(labels)
    ext = enabled({e for e, _ in marked})
    zero = enabled(unmarked)
    miss = enabled(good)
    # The actual circuit ORs in a private branch G times the
    # positive DNF of all accepted supports. It contributes no accepted
    # proof. The resulting increasing target is exactly that DNF.
    c0 = [zero[d] or (guard(d) and f[d]) for d in cube]
    disputes = raw_errors = 0
    for x in cube:
        assert f[x] == (c0[x] or (ext[x] and miss[x]))
        if not guard(x):
            assert f[x] == high[x]
            if high[x] and any((z & x) == z for z in set(labels) - good):
                assert zero[x]
        for y in cube:
            active = data[x] and ext[y]
            d = x | y
            query = guard(s | x)
            rebuilt = guard(d) or (query and c0[d])
            assert not active or high[d]
            assert (active and (c0[d] or not rebuilt)) == (active and f[d])
            raw_errors += (active and (c0[d] or not query)) != (active and f[d])
    for (e, _), a in product(marked, labels):
        d = a | e
        assert d in all_terms
        assert (guard(d) or (guard(s | a) and c0[d])) == (a not in good)
        disputes += guard(d) != (a not in good)
    assert partial and disputes and raw_errors
    print(f"supports with hole counts={len(marked)}  independent good fills={fills}"
          f"  partial replacements keeping a good sibling={partial}")
    print(f"word pairs={len(cube)**2}  union-only proof errors={disputes}"
          f"  representative-only word errors={raw_errors}")


if __name__ == "__main__":
    checks()
    repeated()
