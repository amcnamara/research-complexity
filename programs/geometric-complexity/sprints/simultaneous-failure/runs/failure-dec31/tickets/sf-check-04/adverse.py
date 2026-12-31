"""Exact stress tests of the pinned rank and prefix arguments, on abstract data."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product


def rank(a, b):
    """Two rows. Test every order-two minor."""
    if any(a[i]*b[j] != b[i]*a[j] for i, j in combinations(range(len(a)), 2)):
        return 2
    return int(any(a) or any(b))


def residual():
    # Two groups of two columns, one column per label at each drop.
    # The first newly tight row vanishes on the second group.
    count = 0
    for a, b, c, d, e, f in product((-1, 0, 1), repeat=6):
        first, second = (a, b, 0, 0), (c, d, e, f)
        charge = int(any(first)) + int(any(second[2:]))
        assert charge <= rank(first, second)
        count += 1
    # Each vertex can have its own rank-one matrix. Splicing the two
    # nonzero rows into one matrix would give a false rank charge.
    u, v, z = (1, 1, 0, 0), (0, 0, -1, 1), (0,)*4
    assert rank(u, z) == rank(z, v) == 1 and rank(u, v) == 2
    # Without the vanishing block both local ranks can be one at rank one.
    w = (1,)*4
    assert rank(w, w) == 1 and any(w) and any(w[2:])
    print(f"{count} masked residuals, separate vertices and missing-zero controls")


# In a plane, 0 means zero, 1,2,3 are distinct lines, and 4 is the plane.
def span(spaces):
    result = 0
    for a in spaces:
        if a and result and result != a:
            return 4
        result = a or result
    return result


def dim(a):
    return 2 if a == 4 else int(a != 0)


def tree(p, t, leaf):
    # Leaf data are the evaluation lines at all payload coordinates.
    b = {}
    for j in range(p):
        for x in range(2**t):
            b[j, t, x] = span(leaf(j, x))
        for h in reversed(range(t)):
            for x in range(2**h):
                b[j, h, x] = span(b[j, h+1, 2*x+a] for a in (0, 1))
    return b


def counts(b, t, words, labels):
    """Bit masks of escapes and flags for strict drops for one subset."""
    parent = {j: b[j, 0, 0] for j in labels}
    old = span(parent.values())
    for h in range(1, t+1):
        child = {j: b[j, h, words[j] >> (t-h)] for j in labels}
        new = span(child.values())
        assert span([old, new]) == old
        mask = sum(1 << j for j in labels if span([parent[j], new]) != new)
        assert not mask or dim(old) > dim(new)
        yield mask, dim(old) > dim(new)
        old, parent = new, child


def check(p, t, leaves, d):
    """Enumerate the independent fair histories and every split, exactly."""
    L = len(leaves)
    trees = [tree(p, t, f) for f in leaves]
    assert max(dim(span(b[j, 0, 0] for j in range(p))) for b in trees) == d
    all_labels = (1 << p) - 1
    subsets = {u: [j for j in range(p) if (u >> j) & 1] for u in range(2**p)}
    # Integer weights for (4/3)^k, with common denominator 3^p.
    weight = [4**k * 3**(p-k) for k in range(p+1)]
    moment = defaultdict(int)
    selected = defaultdict(int)
    held = defaultdict(int)
    maxima = [0]*L
    total = peak = 0
    for words in product(range(2**t), repeat=p):
        data = {}
        A = 0
        for l, b in enumerate(trees):
            for u, labels in subsets.items():
                table = tuple(counts(b, t, words, labels))
                data[l, u] = table
                assert sum(drop for _, drop in table) <= d
                for h, (mask, _) in enumerate(table):
                    # Condition on the previous prefixes of these labels.
                    key = l, u, h, tuple(words[j] >> (t-h) for j in labels)
                    moment[key] += weight[mask.bit_count()] - 2**d * weight[0]
            best = max((mask for mask, _ in data[l, all_labels]), key=int.bit_count)
            maxima[l] += best.bit_count()
            if best.bit_count() > A.bit_count():
                A = best
        M = A.bit_count()
        total += M
        peak = max(peak, M)
        sum_z = sum_weights = 0
        for T in subsets:
            z = 0
            for l in range(L):
                for h, (_, drop) in enumerate(data[l, T]):
                    if drop:
                        c = data[l, all_labels ^ T][h][0].bit_count()
                        selected[T, l, h] += weight[c] - 2**d * weight[0]
                        z = max(z, c)
            assert not (T & A) or (A & ~T).bit_count() <= z
            sum_z += z
            sum_weights += weight[z]
            held[T] += weight[z]
        if M >= 2:
            assert (2**p)*M <= 4*sum_z
        assert (2**p)*Fraction(7, 6)**M <= 2**p + Fraction(sum_weights, weight[0])
    size = 2**(p*t)
    assert max(moment.values()) <= 0
    assert all(v <= 0 for v in selected.values())
    assert max(held.values()) <= size*weight[0]*(1 + L*d*2**d)
    print(f"p={p} t={t} L={L} d={d}, {size} histories x {2**p} splits, "
          f"max M={peak}, mean M={Fraction(total, size)}, "
          f"largest fixed-system mean={Fraction(max(maxima), size)}")
    return peak, total > max(maxima)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    residual()
    assert check(1, 1, [lambda j, x: (0,)], 0) == (0, False)

    def left(j, x):
        return (int(x == 0),)

    def right(j, x):
        return (int(x == 7),)

    def mixed(j, x):
        # Coincident lines at even labels, independent at odd labels.
        return (1+j%3, 1+(x+j%2)%3) if x == j else (0, 0)

    assert check(1, 1, [left], 1) == (1, False)
    assert check(4, 3, [left], 1) == (4, False)
    assert check(4, 3, [left, right], 1) == (4, True)
    assert check(4, 3, [left, right, mixed], 2) == (4, True)
