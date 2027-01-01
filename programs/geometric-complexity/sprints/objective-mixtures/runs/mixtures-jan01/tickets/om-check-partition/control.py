"""Exact finite controls for one subset table. Run with assertions enabled."""
from collections import defaultdict
from math import comb, prod


def capacity():
    # For each row family, include EVERY column compatible with avoiding
    # single hits. Deleting any of these columns cannot raise the count.
    families = high = 0
    for m in range(1, 5):
        words = range(1 << m)
        full = (1 << len(words)) - 1
        safe, low, large = [], [], []
        for a in words:
            safe.append(sum(1 << w for w in words if (a & w).bit_count() != 1))
            low.append(sum(1 << w for w in words if not a & w))
            large.append(sum(1 << w for w in words if (a & w).bit_count() >= 3))
        peak = 0
        for family in range(full + 1):
            rows = [a for a in words if (family >> a) & 1]
            allowed = full
            for a in rows:
                allowed &= safe[a]
            count = sum((allowed & low[a]).bit_count() for a in rows)
            peak = max(peak, count)
            high += any(allowed & large[a] for a in rows)
            families += 1
        assert peak == 2**m
    assert high > 0
    print("row families, including families with high hits", families, high)


def costs():
    layers = dimensions = 0
    for m in range(1, 257):
        b = (2 * (m + 1)**2 - 1).bit_length()
        assert 2 * (m + 1)**2 <= 2**b < 4 * (m + 1)**2
        # Compute the actual expectation times 2**m, including discards.
        cost = tail = 0
        for q in range(m, -1, -1):
            tail += comb(m, q) << q
            assert 2 * (q + comb(q, 2)) <= (1 << b)
            if m <= 32:
                # Given inclusion the quotient has dimension b through b+m-q.
                for r in range(b, b+m-q+1):
                    size = 1 << r
                    assert 2 * prod(size-i for i in range(1, q+1)) >= size**q
                    dimensions += 1
            draws = 4 * (m + 1) * (1 << q)
            assert draws // (2 << q) == 2 * (m + 1)
            cost += (draws * (1 << b) * tail) >> q
            layers += 1
        assert cost == 4 * (m + 1) * (1 << b) * (3 + 2*m) * 3**(m-1)
        unit = (m + 1)**4 * 3**m
        assert 4 * cost <= 64 * unit and 8 * cost <= 128 * unit
        assert 4 * 2**m < 2**(2 * (m + 1))
    print("layers incl. q=0,m and quotient dimensions", layers, dimensions)


def draws(m):
    # Fixed full pools. The active label space uses at most m bits here.
    # A block of length t has exactly one dependence, on all t coordinates.
    yield tuple(range(1, m + 1))
    for t in (3, 4, 5):
        for start in range(m - t + 1):
            v = [1 << i for i in range(m)]
            v[start] = sum(v[start+1:start+t])
            yield tuple(v)
    yield tuple(1 << i for i in range(m))


def colours(v):
    out = [0]
    for x in v:
        out += [z ^ x for z in out]
    return out


def eligible(v, colour, w):
    space = {x for a, x in enumerate(colour) if not (a & w)}
    cosets = {frozenset(x ^ y for y in space)
              for i, x in enumerate(v) if w >> i & 1}
    if len(cosets) == w.bit_count() and frozenset(space) not in cosets:
        return space
    return None


def adverse():
    # For identical A=W, two draws succeed with different raw colours.
    # Paying both would break the partial partition even at these high hits.
    for j in (3, 4):
        w = (1 << j) - 1
        witnesses = set()
        for v in draws(j + 1):
            c = colours(v)
            d = eligible(v, c, w)
            if d is not None and c[w] in d:
                witnesses.add((c[w], frozenset(d)))
        assert len(witnesses) >= 2
        assert any(x == 0 for x, _ in witnesses)
        assert any(x != 0 for x, _ in witnesses)
    print("duplicate-draw controls at three and four hits passed")


def factor(s):
    return 8 * (s // 2) * ((s - 1) // 2)


def full_products():
    cells = products = shared = conflicts = balanced = extreme = 0
    near = [0, 0]
    by_hit = defaultdict(lambda: [0, 0])
    for m in range(1, 9):
        words = range(1 << m)
        assert (2 * (m + 1)**2 - 1).bit_length() >= m
        candidates = list(draws(m))
        book = [colours(v) for v in candidates]
        assigned = defaultdict(dict)
        for w in words:
            good = [(i, d) for i, v in enumerate(candidates)
                    if (d := eligible(v, book[i], w)) is not None]
            conflicts += len(good) > 1
            i, d = good[(m + w) % len(good)]
            assigned[w.bit_count(), i][w] = d

        used = [0] * len(words)
        for (q, i), spaces in assigned.items():
            v, c = candidates[i], book[i]
            assert all(w.bit_count() == q for w in spaces)
            # Form every nonempty rectangle and test disjointness as bitsets.
            for x in set(c):
                rows = sum(1 << a for a in words if c[a] == x)
                columns = [w for w, d in spaces.items() if x in d]
                if not columns:
                    continue
                products += 1
                shared += len(columns) > 1
                for w in columns:
                    assert not used[w] & rows
                    used[w] |= rows

            # Entire row vector for each functional, independent of w.
            readings = [sum(1 << k for k, x in enumerate(v)
                            if (f & x).bit_count() % 2) for f in words]
            table = [[factor((a & z).bit_count()) for a in words] for z in readings]
            for w, d in spaces.items():
                dual = [f for f in words if not readings[f] & ~w]
                n = len(dual)
                assert n * len(d) == 1 << m
                for a in words:
                    h = (used[w] >> a) & 1
                    j = (a & w).bit_count()
                    assert h == int(c[a] in d)
                    if j < 3:
                        assert h == int(j == 0)
                    residual = (j-1)*(j-2)//2 - h
                    assert residual >= 0
                    assert sum(table[f][a] for f in dual) == n * residual
                    by_hit[j][h] += 1
                    balanced += a.bit_count() == q and m - 2*q in (0, 1)
                    extreme += min(a.bit_count(), q) <= 1 and max(a.bit_count(), q) >= m-1
                    free = m - (a | w).bit_count()
                    if free <= 1 and j in (3, 4):
                        near[free] += 1
                    cells += 1
    assert all(all(by_hit[j]) for j in (3, 4))
    assert shared and conflicts and balanced and extreme and all(near)
    print("three or four hits with zero or one unused positions", *near)
    print("cells, rectangles, shared, multiply eligible columns", cells, products, shared, conflicts)
    print("central equal-size and extreme entries", balanced, extreme)
    print("rejected, accepted by hits", dict(sorted(by_hit.items())))


def quotient_checks():
    # All subsets of the fifteen nonzero four-bit labels as hits.
    # Test every possible dependence pattern in this quotient.
    counts = [0, 0]
    values = tuple(range(1, 16))
    tests = [sum(1 << k for k, x in enumerate(values)
                 if (x & f).bit_count() % 2) for f in range(16)]
    for hits, total in enumerate(colours(values)):
        j = hits.bit_count()
        h = int(total == 0)
        bits = [(hits & test).bit_count() for test in tests]
        assert sum(2*s*(j-s) for s in bits) == 8*j*(j-1)
        assert sum((s-1)**2 // 4 for s in bits) == (j-1)*(j-2) - 2*h
        counts[h] += 1
    print("four-bit hit sets rejected, accepted", *counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    capacity()
    costs()
    adverse()
    full_products()
    quotient_checks()
