"""Finite structural checks. Python 3.12+, no third-party packages."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product

counts = Counter()


def names(m, shared):
    return tuple(range(shared)) + tuple(range(m, 2*m-shared))


def masks(rows, cols, bit):
    """List every permitted permutation as a bit mask, directly."""
    return [sum(bit[i, j] for i, j in zip(rows, p)) for p in permutations(cols)]


def value(x, ps):
    return any(x & p == p for p in ps)


@cache
def square(k):
    s = range(k)
    bit = {(i, j): 1 << (k*i+j) for i in s for j in s}
    return bit, masks(s, s, bit)


def subsets(mask):
    x = mask
    while True:
        yield x
        if not x:
            break
        x = (x-1) & mask


def check_exteriors(m, t, u):
    """Reject an exterior as soon as some data word has the wrong output."""
    s = tuple(range(m))
    a, b = names(m, t), names(m, u)
    edges = sorted(set(product(s, s)) | set(product(a, b)))
    bit = {e: 1 << j for j, e in enumerate(edges)}
    n = len(edges)
    assert n == 2*m*m-t*u
    all_bits = (1 << n)-1
    ps = masks(s, s, bit) + masks(a, b, bit)
    target = bytes(value(x, ps) for x in range(1 << n))
    # By symmetry take the square in the first panel. No condition on
    # which panel supplies a particular yes answer.
    for k in range(1, m+1):
        for rows, cols in product(combinations(s, k), repeat=2):
            free = sum(bit[e] for e in product(rows, cols))
            ext = all_bits ^ free
            perm = masks(rows, cols, bit)
            want = {x: value(x, perm) for x in subsets(free)}
            bad = bytearray(1 << n)
            for x, answer in enumerate(target):
                if answer != want[x & free]:
                    bad[x & ext] = 1
            counts["global data and exterior comparisons"] += len(target)
            unused = zip(sorted(set(s)-set(rows)), sorted(set(s)-set(cols)))
            pad = sum(bit[e] for e in unused)
            assert not bad[pad] and pad.bit_count() == m-k
            w = k*k+m-k-n//2-1
            for fixed in subsets(ext):
                counts["exteriors"] += 1
                if bad[fixed]:
                    continue
                counts["legal exteriors"] += 1
                ones = fixed.bit_count()
                zeros = ext.bit_count()-ones
                assert ones >= m-k
                if k < m:
                    assert zeros >= m-1
                elif t < m:
                    assert zeros >= m
                if k*k < (n+1)//2:
                    assert w < k
                    continue
                assert ones+k <= n//2
                assert ones+k*k-w > n//2
                for x, f in want.items():
                    g = ones+x.bit_count() > n//2
                    if not f and k*k-x.bit_count() <= w:
                        assert g
                    if x in perm:
                        assert not g and f
                    if fixed == pad:
                        assert g == (k*k-x.bit_count() <= w)
                    counts["legal median points at or above half"] += 1


def d_limit(k, w):
    return max([0] + [j for j in range(1, (k+1)//2+1)
                      if j*(k+1-j) <= w])


def hall_tests(k):
    bit, _ = square(k)
    for j in range(1, (k+1)//2+1):
        for group in combinations(range(k), j):
            for transpose in (False, True):
                yield j, [sum(bit[b, a] if transpose else bit[a, b]
                              for a in group) for b in range(k)]


def check_dense(k):
    bit, ps = square(k)
    limit = 1 << (k*k)
    table = bytes(value(x, ps) for x in range(limit))
    tests = list(hall_tests(k))
    for x, f in enumerate(table):
        first = next((j for j, neigh in tests if sum(bool(y & x) for y in neigh) < j),
                     k+1)
        assert f == (first == k+1)
        d = d_limit(k, k*k-x.bit_count())
        assert f == (first > d)
        counts["Hall points"] += 1
    # Fewest missing cells of an arbitrary negative supergraph. This is
    # computed on the entire cube with no restriction on missing rectangles.
    need = [k*k+1 if f else k*k-x.bit_count() for x, f in enumerate(table)]
    for y in reversed(range(limit)):
        zero = limit-1-y
        while zero:
            one = zero & -zero
            need[y] = min(need[y], need[y | one])
            zero ^= one
    for ell in range(1, k+1):
        core = sum(bit[e] for e in product(range(ell), repeat=2))
        diag = sum(bit[i, i] for i in range(ell, k))
        small = masks(range(ell), range(ell), bit)
        worst = 0
        for y in subsets(core):
            yes = value(y, small)
            assert table[y | diag] == yes
            if not yes:
                worst = max(worst, need[y | diag])
            counts["diagonal embeddings"] += 1
        for w in range(k*k+1):
            assert (worst <= w) == (ell <= 2*d_limit(k, w))
            counts["exact dense core cutoffs"] += 1


def correction(g, m, h):
    return (g and m) or ((g or m) and h)


def check_bits():
    for g, t, m, a, b in product((False, True), repeat=5):
        h = (a, b)
        if h[not g] != t:
            continue
        if g == t or m == t:
            assert correction(g, m, h[m]) == t
            if a <= b:
                assert h[m] == t
            counts["legal bit tests"] += 1
    for g, t, a, b in product((False, True), repeat=4):
        split = (g and t) or ((a and (g or t)) and b)
        if a == b == (not g):
            assert split == t
        if g != t:
            assert split == (a and b)


def full_panel():
    """Side five, three common rows, five common columns, all private Q edges off."""
    k, w = 5, 7
    bit, ps = square(k)
    full = (1 << (k*k))-1
    lines = [sum(bit[i, j] for i in range(k)) for j in range(k)]
    lines += [sum(bit[i, j] for j in range(k)) for i in range(k)]
    assert d_limit(k, w) == 1
    for missing in range(w+1):
        for deleted in combinations(bit.values(), missing):
            x = full ^ sum(deleted)
            m = all(x & line for line in lines)
            t = value(x, ps)
            assert t == m and x.bit_count() > (2*k*k-3*k)//2
            counts["side five dense points"] += 1
            counts["side five dense negatives"] += int(not t)
    # At a permutation and at the complete graph, this legal continuation
    # requires opposite values on both reconverging branches.
    def reply(g, z):
        return (g or z) and not (g and z)
    for p in ps:
        assert p & full == p and p.bit_count() <= (2*k*k-3*k)//2
        for low, high in ((False, False), (False, True), (True, True)):
            assert not (reply(False, low) and reply(True, high))
            counts["failed substitution pairs"] += 1
        assert correction(False, True, reply(False, True))
        assert correction(True, True, reply(True, True))
    # A row of zeros supplies a high negative, so neither constant works.
    x = full ^ lines[-1]
    assert not value(x, ps) and x.bit_count() > (2*k*k-3*k)//2


def check_nested(m, t, u, sizes):
    p = t//2+1
    cap = m-(t+1)//2
    shared = set(product(range(t), range(u)))

    def g(x):
        return 2*sum(2*sum((i, j) in x for j in range(u)) > u
                     for i in range(t)) > t

    for k in range(cap+1, m+1):
        ell = k-p
        if k == cap+1 and t == u and t % 2 and m-t < p:
            r, c = tuple(range(k)), tuple(range(p)) + tuple(range(t, m))
            omitted = tuple(range(p, t))
            pad = set(zip(range(k, m), omitted)) | set(product(r, omitted))
            # Q has no private edges enabled. Test all yes permutations
            # and every input up to side four on this exceptional face.
            assert len(c) == k and k <= t
            for matching in permutations(c):
                assert g(pad | set(zip(r, matching)))
                counts["exceptional permutations"] += 1
            if k <= 4:
                s = tuple(range(m))
                q = names(m, t)
                bit = {e: 1 << z for z, e in enumerate(sorted(
                    set(product(s, s)) | set(product(q, q))))}
                ps = masks(s, s, bit) + masks(q, q, bit)
                core = masks(r, c, bit)
                fixed = sum(bit[e] for e in pad)
                cells = list(product(r, c))
                free = sum(bit[e] for e in cells)
                ps = [p for p in ps if not p & ~(fixed | free)]
                for y in subsets(free):
                    f = value(y, core)
                    assert f == value(fixed | y, ps)
                    if f:
                        assert g(pad | {e for e in cells if y & bit[e]})
                    counts["exceptional assignments"] += 1
            continue
        sizes.add((k, ell))
        for r, c in product(combinations(range(m), k), repeat=2):
            free = set(product(r, c))
            dummy_rows = [i for i in r if i < t][:p]
            dummy_cols = sorted(c, key=lambda j: j < u)[:p]
            assert len(dummy_rows) == len(dummy_cols) == p
            core = set(product(set(r)-set(dummy_rows), set(c)-set(dummy_cols)))
            assert len(core) == ell*ell
            # Worst exterior and core at each of two ordered points.
            lo = set(zip(dummy_rows, dummy_cols)) | core
            hi = set(product(dummy_rows, c))
            assert not g((shared-free) | lo) and g(hi)
            counts["nested majority placements"] += 1


def check_degree_bound(k):
    bit, ps = square(k)
    tests = list(hall_tests(k))
    lines = [sum(bit[i, j] for j in range(k)) for i in range(k)]
    for x in range(1 << (k*k)):
        if value(x, ps):
            continue
        first = next(j for j, neigh in tests if sum(bool(y & x) for y in neigh) < j)
        degrees = sorted(((x & line).bit_count() for line in lines), reverse=True)
        for p, d in enumerate(degrees, 1):
            if d >= p:
                assert first <= k-p
                counts["negative degree tests"] += 1


def check_padding(k, ell):
    bit, ps = square(k)
    ybits = sum(bit[e] for e in product(range(ell), repeat=2))
    yp = masks(range(ell), range(ell), bit)
    diag = sum(bit[i, i] for i in range(ell, k))
    rows = sum(bit[e] for e in product(range(ell, k), range(k)))
    # Filter only by fixed zeros, before seeing any assignment to the core.
    ps = [p for p in ps if not p & ~(rows | ybits)]
    # Permutation and complete/empty checks beyond side four of the core.
    cases = subsets(ybits) if ell <= 4 else [0, ybits, *yp]
    for y in cases:
        lo, hi = y | diag, y | rows
        assert lo & hi == lo
        assert value(lo, ps) == value(y, yp) == value(hi, ps)
        counts["paired square assignments"] += 1


def check_literal(m):
    bit, ps = square(m)
    for i, j in bit:
        other = (j+1) % m
        r = sorted(set(range(m))-{i})
        c = sorted(set(range(m))-{other})
        yp = masks(r, c, bit)
        for y in subsets(sum(bit[e] for e in product(r, c))):
            lo = y | bit[i, other]
            hi = lo | bit[i, j]
            assert not lo & bit[i, j] and hi & bit[i, j]
            assert value(lo, ps) == value(y, yp) == value(hi, ps)
            counts["single shared edge pairs"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check_bits()
    for m in range(2, 4):
        for t in range(m+1):
            for u in range(t, m+1):
                check_exteriors(m, t, u)
    for k in range(1, 5):
        check_dense(k)
        check_degree_bound(k)
        if k > 1:
            check_literal(k)
    full_panel()
    sizes = set()
    for m in range(2, 8):
        for t in range(1, m+1):
            for u in range(t, m+1):
                check_nested(m, t, u, sizes)
    for size in sorted(sizes):
        check_padding(*size)
    for key, count in sorted(counts.items()):
        print(f"{key}: {count:,}")
