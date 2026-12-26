"""Finite controls for parity.md. Uses exact integer counts and truth tables."""
from itertools import product
from math import comb

from circuits import DAG


def source_and_rewrite(m):
    n = 3*m + 1
    src, dst = DAG(n), DAG(n)
    zero, one = src.zero, src.one
    pairs = [(2*i, 2*i+1) for i in range(m)]
    y = tuple(range(2*m, n))
    join = src.join
    even, odd = one, zero
    for u, v in pairs:
        even, odd = (
            join("|", join("&", u, even), join("&", v, odd)),
            join("|", join("&", u, odd), join("&", v, even)),
        )
    collides = join("|", *(join("&", u, v) for u, v in pairs))
    g = join("|", collides, join("&", *y), even)
    cost = len(src.gates)
    assert cost == 9*m + 1
    q = src.gate("!", g, g)
    t = src.thresholds(range(n))
    h = m + m//2
    arms = [join("&", q, join("&", t[h], i)) for i in pairs[0]]
    root = join("|", t[h+1], *arms)
    s = len(src.gates)
    assert s == cost + n*(n+1) + 7

    replies = [dst.copy(src, root, one, {i: zero}) for i in range(2*m)]
    wires = replies + [one] * (m+1) + [one, zero]
    for op, u, v in src.gates[:cost]:
        wires.append(dst.gate({"|": "&", "&": "|"}[op], wires[u], wires[v]))
    pivot = dst.join("|", dst.copy(src, root, zero, {}), wires[g])
    tests = [dst.copy(src, root, zero, dict.fromkeys(mask, one)) for mask in pairs+[y]]
    out = dst.join("&", dst.copy(src, root, one, {}), pivot, *tests)
    assert len(dst.gates) == (3*m+3)*(s-1) + cost + m+3
    assert len(dst.gates) <= (3*m+4)*s - 2*m - 1
    assert all(op != "!" for op, _, _ in dst.gates)
    wanted = src.evaluate(root)
    assert wanted == dst.evaluate(out)
    for table in (src.evaluate(g), wanted):
        for i in range(n):
            step = 1 << i
            mask = ((1 << (1 << n)) - 1) // ((1 << step) + 1)
            lo, hi = table & mask, (table >> step) & mask
            assert lo & ~hi == 0 and lo != hi
    pins = [(src.evaluate(root, (a, c)) ^ wanted).bit_count()
            for a in arms for c in (0, 1)]
    assert min(pins) > 0
    # Extremal reply vectors suffice by positivity of the separator.
    guard = src.evaluate(g)
    high = lambda w: (guard >> w) & 1
    masks = [sum(1 << i for i in mask) for mask in pairs + [y]]
    data = (1 << (2*m)) - 1
    for x in range(1 << n):
        def test(a0, b0, ins, deletes):
            return b0 and (a0 or not high(data ^ deletes)) and all(ins)
        forced = [high(x | mask) for mask in masks]
        assert test(high(x), True, forced, data & ~x)
        allowed = [bool(mask & ~x) for mask in masks]
        answers = sum(high(x & ~(1 << i)) << i for i in range(2*m))
        assert not test(False, high(x), allowed, answers)
    print("netlist", m, n, s, len(dst.gates), pins)


def ternary(r):
    """Signed sums over intersections of subcubes with all literal terms."""
    full = (1 << (1 << r)) - 1
    even = sum(1 << x for x in range(1 << r) if x.bit_count() % 2 == 0)
    masks = [full]
    for j in range(r):
        low = full // ((1 << (1 << j)) + 1)
        masks = [w & side for w in masks for side in (low, full ^ low, full)]
    assert len(set(masks)) == 3**r
    for term in masks:
        pos = term & even
        neg = term ^ pos
        count = sum((cube & pos).bit_count() != (cube & neg).bit_count()
                    for cube in masks)
        assert count == 2**r
    return len(masks)**2


def faces(m):
    """Enumerate actual fixings and the supported words, with no padding."""
    n = 3*m + 1
    full = (1 << n) - 1
    y0 = 1 << (2*m)
    free_pool = full ^ (2*y0 - 1)
    pairs = [3 << (2*i) for i in range(m)]
    words = []
    for choice in product((1, 2), repeat=m):
        data = sum(bit << (2*i) for i, bit in enumerate(choice))
        for slack in range(1 << m):
            words.append(data | (slack << (2*m+1)))
    assert len(words) == 4**m

    def high(x):
        if all(x & (1 << i) for i in range(2*m, n)):
            return True
        if any(x & p == p for p in pairs):
            return True
        return all(x & p for p in pairs) and sum(bool(x & (2 << (2*i)))
                                                 for i in range(m)) % 2 == 0

    seen = 0
    for pattern in product((-1, 0, 1), repeat=n):
        free = sum(1 << i for i, bit in enumerate(pattern) if bit < 0)
        base = sum(1 << i for i, bit in enumerate(pattern) if bit == 1)
        fixed = full ^ free
        points = [w for w in words if w & fixed == base]
        if not points:
            continue
        seen += 1
        r = sum(free & p == p for p in pairs)
        slack = free & free_pool
        ell = slack.bit_count()
        k = min(r, ell)
        assert len(points) == 2**(r+ell)
        assert 3**k * 2**m * len(words) >= 3**m * 2**k * len(points)
        f = free.bit_count()
        assert sum(comb(f, j) for j in range(ell//2 + 2)) >= 2**k
        selected = sum([1 << i for i in range(n) if slack & (1 << i)][:ell//2])
        middle = [w for w in points if w & slack == selected]
        assert len(middle) == 2**r
        for w in middle:
            assert high(w) == (sum(bool(w & (2 << (2*i))) for i in range(m)) % 2 == 0)
            assert high(w & ~slack) == high(w) == high(w | slack)
            assert (w & slack).bit_count() == ell//2 <= (slack & ~w).bit_count()
    assert seen == 2 * 7**m * 3**m
    return seen


if __name__ == "__main__":
    for size in range(2, 6):
        source_and_rewrite(size)
    print("signed sums", sum(ternary(size) for size in range(8)))
    print("support faces", [faces(size) for size in (2, 3)])
