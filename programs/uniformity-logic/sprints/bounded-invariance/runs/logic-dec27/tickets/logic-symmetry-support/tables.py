"""Finite controls for projection.md. Compare the pin tests with direct encodings.

Use zero-based ranks and row-major bit strings. 'ends' tests for one point
last in order one and first in order two. 'colour' adds a unary predicate.
Both have the form exists u, not exists v, bad(u,v).
"""

from collections import Counter
from itertools import permutations, product
from math import factorial


def generated(labels, order, colours):
    """One source model candidate, using the direct integer ranks only."""
    m = len(order)
    L, R = labels[:m], labels[m:]
    pos = [order.index(i) for i in range(m)]

    def bad(u, v):
        if colours is None:
            return u+1 == v or pos[v]+1 == pos[u]
        return ((u == v and not colours[v])
                or (u+1 == v and pos[v]+1 != pos[u])
                or (pos[v] < pos[u] and colours[u] and colours[v]))

    inner = [any(bad(u, v) for v in range(m)) for u in range(m)]
    if all(inner):
        return None
    edges = {(L[i], L[j]) for i in range(m) for j in range(i, m)}
    edges |= {(R[i], R[j]) for i in order for j in order if pos[i] < pos[j]}
    edges |= set(zip(L, R, strict=True))
    for i in range(m):
        row = [] if colours is None else [colours[i]]
        if m >= len(row) + 2:
            row += [inner[i], True]
        edges.update((R[i], L[j]) for j, bit in enumerate(row) if bit)
    return sum(1 << (2*m*i+j) for i, j in edges)


def pin_answers(n, table, coloured):
    """Implement the checks at each possible pin, with no order promised."""
    E = lambda i, j: (table >> (n*i+j)) & 1
    L = {i for i in range(n) if E(i, i)}
    R = set(range(n)) - L
    if not L or not R:
        return frozenset()

    def mates(a):
        return {y for y in R if E(a, y)}

    if (any(not mates(a) for a in L)
            or any(not any(E(x, y) for x in L) for y in R)
            or any(E(x, y) == E(y, x) for side in (L, R)
                   for x in side for y in side if x != y)):
        return frozenset(L)

    def lt(x, y):
        return x != y and (x in L) == (y in L) and E(x, y)

    # Unary rank predicates, with their actual chain semantics even on cycles.
    C = [L]
    for _ in range(3):
        C.append({x for x in L if any(lt(w, x) for w in C[-1])})
    h = int(coloured)
    large = bool(C[h+1])
    width = h+2 if large else h
    if any(E(r, x) for r in R for x in C[width]):
        return frozenset(L)

    def bit(r, j):
        return any(E(r, x) for x in C[j] - C[j+1])

    def fails(a):
        B = mates(a)
        if len(B) > 1 or any(E(x, y) and x != a for x in L for y in B):
            return True
        b, = B
        for base, side in ((a, L), (b, R)):
            if any(lt(base, x) and lt(x, y) and not lt(base, y)
                   for x in side for y in side):
                return True

        def bad(x, y):
            forward = lt(a, x) and not any(lt(a, w) and lt(w, x) for w in L)
            backward = lt(y, b) and not any(lt(y, w) and lt(w, b) for w in R)
            if not coloured:
                return forward or backward
            return ((x == a and not bit(y, 0))
                    or (forward and not backward)
                    or (lt(y, b) and bit(b, 0) and bit(y, 0)))

        # Below the column threshold use the rank disjunction. For these two
        # small examples we spell out the conditions on the matched ranks.
        if not large:
            if not coloured:
                return False  # The only possibility on orders has size one.
            if not C[1]:
                return not bit(b, 0)
            # Two points. The last first-order point works if flagged and
            # there is no earlier flag in order two. The first works iff
            # flagged, the orders reverse and its mate has no earlier flag.
            def small_good(x, y):
                return (bit(y, 0) and not any(lt(z, y) and bit(z, 0) for z in R)
                        and (x in C[1] or any(lt(z, y) for z in R)))
            return not any(small_good(x, y) for x in L for y in mates(x))

        inner = any(bad(x, y) for x in L for y in mates(x))
        outer = any(not bit(y, h) for x in L for y in mates(x))
        return bit(b, h) != inner or bit(b, h+1) != outer or not bit(b, h+1)

    return frozenset(a for a in L if fails(a))


def universe(n):
    return (2**n - 2) << (n*(n-1))


def all_small(n, coloured):
    words = list(permutations(range(n)))
    # Recover first points from actual successor tables, including n=1.
    def first(word):
        arcs = set(zip(word, word[1:]))
        f, = set(range(n)) - {y for _, y in arcs}
        return f
    starts = [first(w) for w in words]
    assert Counter(starts) == {i: factorial(n-1) for i in range(n)}
    good = set()
    source_count = 0
    if n % 2 == 0:
        m = n//2
        for order in permutations(range(m)):
            for colours in (product([False, True], repeat=m) if coloured else [None]):
                if generated(words[0], order, colours) is None:
                    continue
                source_count += 1
                encodings = {generated(w, order, colours) for w in words}
                assert len(encodings) == factorial(n) and not good & encodings
                good |= encodings

    hist = Counter()
    support = mass = 0
    for table in range(1 << (n*n)):
        hits = pin_answers(n, table, coloured)
        true = sum(a in hits for a in starts)
        assert true == len(hits)*factorial(n-1)
        changes = 0 < true < len(words)
        if n >= 2:
            assert changes == any((w[0] in hits) != (w[1] in hits) for w in words)
        mixed = len({(table >> ((n+1)*i)) & 1 for i in range(n)}) == 2
        assert changes == (mixed and table not in good), (table, hits, n, coloured)
        support += changes
        mass += 2*true*(len(words) - true)
        hist[len(hits)] += 1

    assert universe(n) - support == factorial(n)*source_count
    print("colour" if coloured else "ends", n, "source", source_count,
          "support", support, "pair mass", mass, "by detecting starts", dict(sorted(hist.items())))


def reverse_columns(m, coloured):
    """Every reverse block at m=3. At m=4 flip each bit separately."""
    labels = tuple(range(2*m))
    masks = [1 << (2*m*i+j) for i in range(m, 2*m) for j in range(m)]
    tested = passed = 0
    for order in permutations(range(m)):
        good = set()
        for colours in (product([False, True], repeat=m) if coloured else [None]):
            table = generated(labels, order, colours)
            if table is not None:
                assert table not in good
                good.add(table)
        if m == 3:
            fixed = sum(1 << (2*m*i+j) for i in range(m) for j in range(i, m))
            fixed |= sum(1 << (2*m*(m+i)+m+j) for i in order for j in order
                         if order.index(i) < order.index(j))
            fixed |= sum(1 << (2*m*i+m+i) for i in range(m))
            cases = {fixed + sum(mask*bit for mask, bit in zip(masks, row, strict=True))
                     for row in product([0, 1], repeat=m*m)}
        else:
            cases = good | {x ^ mask for x in good for mask in masks}
        for case in cases:
            hits = pin_answers(2*m, case, coloured)
            assert (not hits) == (case in good)
            tested += 1
            passed += not hits
        # Reverse a comparison between nonconsecutive ranks on each side.
        for x in good:
            for i, j in [(0, 2), (m+order[0], m+order[2])]:
                cycle = x ^ (1 << (2*m*i+j)) ^ (1 << (2*m*j+i))
                assert pin_answers(2*m, cycle, coloured)
    print("colour" if coloured else "ends", m, "reverse blocks", tested, "passed", passed)


if __name__ == "__main__":
    for use_colour in (False, True):
        for n in range(1, 5):
            all_small(n, use_colour)
        for m in (3, 4):
            reverse_columns(m, use_colour)
