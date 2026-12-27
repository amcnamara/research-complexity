"""Finite checks of the structural bounds. No circuit search or MCSP evaluation."""

from functools import cache
from itertools import combinations, permutations, product
from math import comb


def choices(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def cube(n):
    mask = (1 << (1 << n)) - 1
    inputs = tuple(
        sum(1 << x for x in range(1 << n) if (x >> i) & 1)
        for i in range(n)
    )
    return mask, inputs


@cache
def expansion(n, f):
    """Real multilinear coefficients, computed by integer differences."""
    a = [(f >> x) & 1 for x in range(1 << n)]
    for i in range(n):
        for x in range(1 << n):
            if x & (1 << i):
                a[x] -= a[x ^ (1 << i)]
    return tuple(x for x, c in enumerate(a) if c)


def degree(n, f):
    return max((m.bit_count() for m in expansion(n, f)), default=0)


def joint(n, signals):
    best = 0
    full = (1 << (1 << n)) - 1
    for chosen in choices(signals):
        f = full
        for g in chosen:
            f &= g
        best = max(best, degree(n, f) - len(chosen))
    return best


def all_tests(n, signals):
    """Each answer is any union of fibers of the specified signal list."""
    cells = [(1 << (1 << n)) - 1]
    for g in signals:
        cells = [x for c in cells for x in (c & g, c & ~g) if x]
    answers = [0]
    for c in cells:
        answers += [h | c for h in answers]
    return answers


def widths(n, signals):
    out = {}
    for chosen in choices(signals):
        for h in all_tests(n, chosen):
            out.setdefault(h, len(chosen))
    return out


def check_outputs():
    # Truth-table order on a two-bit test is 00, 01, 10, 11 (low bit first).
    total = 0
    for n in (1, 2, 3):
        full, raw = cube(n)
        for a, b in product(range(full + 1), repeat=2):
            cost = joint(n, (a, b))
            assert cost <= n - 1
            cells = (full & ~a & ~b, a & ~b, ~a & b, a & b)
            outer = [0]
            for c in cells:
                outer += [y | c for y in outer]
            assert max(degree(n, y) - degree(2, h)
                       for h, y in enumerate(outer)) == cost
            total += 1
        assert joint(n, raw) == 0
    _, (x, y, z, t) = cube(4)
    assert joint(4, (x & y, x & z)) == 1
    assert joint(4, (x & y, z & t)) == 2
    assert joint(4, (x & y & z,)) == 2
    print(f"two-output maps {total}, all 16 Boolean tests per map")


def check_contexts():
    full, raw = cube(3)
    x, y, z = raw
    old = raw + (x & y, y | z)
    before = widths(3, old)
    old_cost = joint(3, old)
    count = 0
    # Additional outputs on the same two correlated pins, including repetitions.
    for u, v in product(old, repeat=2):
        cells = (full & ~u & ~v, u & ~v, ~u & v, u & v)
        outputs = [0]
        for c in cells:
            outputs += [y0 | c for y0 in outputs]
        for a, b in product(range(16), repeat=2):
            step = old + (outputs[a], outputs[b])
            assert joint(3, step) <= old_cost + joint(2, (a, b))
            count += 1
        # Compare all answer widths for two pairs of outputs on these pins.
        for u0, v0 in [(outputs[6], outputs[8]), (outputs[7], outputs[14])]:
            state = old + (u0, v0)
            after = widths(3, state)
            assert max(before[h] - after[h] for h in after) <= 1
            assert max(degree(3, h) - after[h] for h in after) == joint(3, state)
    print(f"correlated and repeated input substitutions {count}, width comparisons 50")


def check_blocks():
    n = 3
    full, _ = cube(n)
    # Blocks are nonempty subsets of the three input coordinates.
    perms = []
    for p in permutations(range(n)):
        image = tuple(sum((1 << p[i]) for i in range(n) if (m >> i) & 1)
                      for m in range(1 << n))
        perms.append(image)
    total = 0
    for f in range(1, full + 1):
        h = (f.bit_count() - 1).bit_length()
        assert degree(n, f) >= n - h
        sym = [p for p in perms if all(((f >> p[x]) ^ (f >> x)) & 1 == 0
                                       for x in range(1 << n))]
        for block in range(1, 1 << n):
            copies = set(p[block] for p in sym)
            if not any(sum(x.bit_count() for x in pack) ==
                       sum(any((x >> i) & 1 for x in pack) for i in range(n))
                       for pack in combinations(copies, h + 1)):
                continue
            # Find an outside fixing with unequal even/odd accepting counts.
            def imbalance(z):
                return sum((-1) ** x.bit_count() * ((f >> (x | z)) & 1)
                           for x in range(1 << n) if x & ~block == 0)
            assert any(imbalance(z) for z in range(1 << n) if z & block == 0)
            total += 1
    print(f"sparse supports {full}, qualifying symmetry/block pairs {total}")


def ledger(n, packed, compact):
    """Count explicitly by layer and independently from directed tree edges."""
    N = 1 << n
    s = n * n
    H = ((s + 1) * (n + s) * pow(5 * (n + s) ** 2, s) - 1).bit_length()
    w = 1 + (H if compact else s + n + s + s * (3 + 2 * (n + s)))
    h = 3 * n + 4 + w.bit_length()
    u = s.bit_length() - 1 if packed else 1
    v = 3 * u if packed else 1
    b = 1 << v
    p = n - v
    assert p > 0
    layers = [((1 << p), b)]
    while p:
        shift = min(u, p)
        p -= shift
        layers.append((1 << p, w << shift))
    I = sum(count for count, _ in layers)
    q = W = price = 0
    for count, pins in layers:
        queries = count * (1 if count == 1 else w)
        q += queries
        W += queries * (h + pins)
        price += count * (pins - 1)
    d = layers[-1][1] // w
    assert W == q * h + w * N + w * w * (I - 1 - d) + w * d
    assert q == w * (I - 1) + 1
    assert price == N - 1 + (w - 1) * (I - 1)
    assert len(layers) == 1 + (n - v + u - 1) // u
    assert max(r for _, r in layers) <= max(b, w << u)
    if packed:
        assert b > H + 2
        assert N - H - w * (N // b) <= (N // b) * (b - 1)
        assert q <= 64 * N // s
        if n == 512:
            assert comb(n - v, 3) > H
    return q, W, price


def check_ledger():
    for n in (64, 65, 93, 128, 193, 512):
        for packed, compact in product((False, True), repeat=2):
            ledger(n, packed, compact)
    print("24 tree ledgers, binary and packed, both widths")


if __name__ == "__main__":
    check_outputs()
    check_contexts()
    check_blocks()
    check_ledger()
