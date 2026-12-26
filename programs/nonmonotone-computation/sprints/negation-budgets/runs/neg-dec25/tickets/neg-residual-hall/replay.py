"""Deterministic checks of the Hall separation argument. Python 3.12+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, perm, prod

counts = Counter()


def matchings(n, t):
    for rows in combinations(range(n), t):
        for cols in permutations(range(n), t):
            yield tuple(zip(rows, cols))


def ends(edges):
    return {i for i, _ in edges}, {j for _, j in edges}


def valid(edges):
    rows, cols = ends(edges)
    return len(rows) == len(cols) == len(edges)


def moments(n):
    """Enumerate groups and compare the moments with the pair formula."""
    for size in range(1, n+1):
        groups = list(matchings(n, size))

        def hit(t):
            return Fraction(perm(size, t), perm(n, t)**2)

        for t in range(1, min(size, 3)+1):
            # A fixed irregular subfamily, no spread hypothesis.
            all_terms = list(matchings(n, t))
            family = set(all_terms[::1 + len(all_terms)//65])
            mult = [sum(a in family for a in combinations(q, t)) for q in groups]
            assert sum(mult) == len(groups)*len(family)*hit(t)
            pairs = Counter()
            for a, b in product(family, repeat=2):
                both = set(a) | set(b)
                if valid(both):
                    pairs[len(both)] += 1
                else:
                    counts["conflicting term pairs"] += 1
            predicted = sum(times*hit(j) for j, times in pairs.items())
            assert sum(x*x for x in mult) == len(groups)*predicted
            counts["group moment identities"] += 2
        # Multiplicative version of the sampling-without-replacement bound.
        factor = [1+i*(i+2) for i in range(n)]
        avg = Fraction(sum(prod(factor[i] for i in a)
                           for a in combinations(range(n), size)), comb(n, size))
        assert avg <= prod(1+Fraction(size, n)*(x-1) for x in factor)
        counts["endpoint product inequalities"] += 1


def large_parameters(b):
    """Integer majorants for n = 2^b. R is between 20kb and 40kb."""
    n = 1 << b
    root = 1 << (b//2)
    for k in (200, b, 1 << (b//16)):
        lower = (n-k)//(32*k*40*k*b)
        assert lower >= 2*k and 33*k*b <= root
        # Bound the falling-factorial ratio by (1-2k²/L)^(-4)
        # and (1+x)^k by (1-kx)^(-1).
        loss = Fraction(2*k*k, lower)
        extra = Fraction(k*root, lower)
        assert loss < 1 and extra < 1
        ratio = (1 + 2*extra/(1-extra))/(1-loss)**4
        assert ratio < 2
        assert (18*k**4)**10 <= n**3
        h = (k+7)//8
        assert 6*(h-1) < k-1 and (20*h-k)*b > 300
        counts["large parameter triples"] += 1


def minimal(family, p):
    """Exact residual antichain of a union of cylinders after p."""
    choices = {a-p for a in family if valid(p | a)}
    return [a for a in choices if not any(b < a for b in choices)]


def replies(p, term, rows, cols):
    """All ordered branches when every endpoint of term is queried."""
    left, right = ends(term)
    questions = [(True, i) for i in sorted(left)] + [(False, j) for j in sorted(right)]

    def visit(q, z):
        if z == len(questions):
            x, y = ends(q)
            assert left <= x and right <= y and valid(q)
            yield q
            return
        row, v = questions[z]
        a, b = ends(q)
        if v in (a if row else b):
            yield from visit(q, z+1)
        elif row:
            for j in cols-b:
                yield from visit(q | {(v, j)}, z+1)
        else:
            for i in rows-a:
                yield from visit(q | {(i, v)}, z+1)

    yield from visit(p, 0)


def paths(family, rows, cols, p, total, h):
    """Enumerate all tie choices, stopping before replies on the failed attempt."""
    used_x, used_y = ends(p)
    for a in minimal(family, p):
        if not a:
            return
        x, y = ends(a)
        assert not (x & used_x or y & used_y)
        if not (x <= rows and y <= cols):
            continue
        if total + len(a) >= h:
            yield len(x | used_x), len(y | used_y), total+len(a)
        else:
            for q in replies(p, a, rows, cols):
                yield from paths(family, rows, cols, q, total+len(a), h)


def restrictions(n, k, h):
    """Count failures twice, first within every restriction, then by path support."""
    indices = set(range(n))
    families = [
        [frozenset({(i, i)}) for i in indices],
        [frozenset({(i, 0)}) for i in indices],
        [frozenset({(i, i), ((i+1) % n, (i+2) % n)}) for i in indices],
        [frozenset({(0, 0), (1, 1)}), frozenset({(0, 0), (2, 2)}),
         frozenset({(3, 3)}), frozenset({(4, 3)})],
    ]
    for family in families:
        actual = Counter()
        for u, v in product(combinations(indices, k), combinations(indices, k-1)):
            actual.update(paths(family, set(u), set(v), frozenset(), 0, h))
            counts["restricted path counts"] += 1
        predicted = Counter()
        for a, b, j in paths(family, indices, indices, frozenset(), 0, h):
            if a > k or b > k-1:
                continue
            ways = comb(n-a, k-a)*comb(n-b, k-1-b)
            predicted[a, b, j] += ways
            prob = Fraction(ways, comb(n, k)*comb(n, k-1))
            assert prob <= Fraction(k, n)**(a+b)
            assert a >= j and b >= j
            counts["ambient trace weights"] += 1
        assert actual == predicted
        counts["failed paths with multiplicity"] += sum(actual.values())
    # If only the first endpoint is queried, an avoided column can recur.
    f = families[1]
    first = frozenset({(0, 0)})
    assert first in minimal(f, frozenset())
    second = frozenset({(1, 0)})
    assert second in minimal(f, frozenset({(0, 1)}))
    assert ends(first)[1] == ends(second)[1]
    # With too little room two locally forced answers are inconsistent.
    assert not valid({(0, 0), (1, 0)})
    assert valid({(0, 0)}) and valid({(1, 0)})


def layer_check(n, r):
    """Try every board in a small square, filling to each permissible weight."""
    size = r*r
    edges = list(product(range(r), repeat=2))
    diag = {(i, i) for i in range(r, n)}
    all_edges = set(product(range(n), repeat=2))
    ps = [set(p) for p in matchings(n, n)]
    small = [set(p) for p in matchings(r, r)]
    for mask in range(1 << size):
        x = {e for i, e in enumerate(edges) if mask >> i & 1}
        low = x | diag
        if any(p <= x for p in small):
            assert any(p <= low for p in ps)
            counts["padded positives"] += 1
            continue
        # Check all deficient rectangles, choosing the extension on the column side.
        for a in range(1, r+1):
            for rows in combinations(range(r), a):
                for cols in combinations(range(r), r+1-a):
                    if x & set(product(rows, cols)):
                        continue
                    high = all_edges - set(product(rows, cols + tuple(range(r, n))))
                    assert low <= high and len(high) == n*n-a*(n+1-a)
                    assert not any(p <= high for p in ps)
                    counts["padded Hall rectangles"] += 1
                    trial = low.copy()
                    for e in [None] + sorted(high-low):
                        if e is not None:
                            trial.add(e)
                        assert low <= trial <= high
                        counts["attainable layer weights"] += 1


def ranges():
    for n in range(4, 129):
        for b in range(n, n*n+1):
            if 2*b < n*n:
                r = min((b-n)//2, n//2)
                assert n+2*r <= b <= n*n-n*r
            else:
                r = n//2
                k = min((n*n-b)//n, r)
                if k:
                    assert r*r+n-r <= b <= n*n-k*(n+1-k)
            counts["layer range checks"] += 1
        for mod in range(1, n*n//4+1):
            j = (n*n+4*mod-1)//(4*mod)
            assert n*n <= 4*j*mod < 2*n*n
            assert n+j*mod <= n*n
            counts["small modulus witnesses"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for side in range(2, 8):
        moments(side)
    for bits in (256, 512, 1024, 4096):
        large_parameters(bits)
    restrictions(6, 4, 2)
    restrictions(7, 5, 3)
    for side in range(2, 7):
        for core in range(1, side//2+1):
            layer_check(side, core)
    ranges()
    for key, count in sorted(counts.items()):
        print(f"{key}: {count:,}")
