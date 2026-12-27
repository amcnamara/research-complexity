"""Finite controls for the two-affine-bit branch argument. Standard library only."""

from itertools import combinations, permutations, product
from math import comb


def translate(mask, offset):
    return sum(1 << (x ^ offset) for x in range(8) if mask >> x & 1)


def is_flat(mask):
    points = [x for x in range(8) if mask >> x & 1]
    return all(mask >> (x ^ y ^ z) & 1 for x in points for y in points for z in points)


def guards():
    # For each of three labels list all attainable fibers of two affine
    # forms on the other two raw bits. Deduplicate by the enabled set.
    full = 255
    choices = []
    nonlinear = 0
    for label in range(3):
        forms = []
        for col in range(8):
            if col >> label & 1:
                continue
            for rhs in range(2):
                forms.append(sum(1 << x for x in range(8)
                                 if (x & col).bit_count() % 2 == rhs))
        masks = {a & b for a in forms for b in forms if a & b}
        for mask in masks:
            assert is_flat(mask)
            assert mask == translate(mask, 1 << label)
            nonlinear += not is_flat(full ^ mask)
        choices.append(sorted(masks))
    assert nonlinear

    systems = walks = stale = changed = 0
    flat = [is_flat(m) for m in range(256)]
    shifted = [[translate(m, z) for z in range(8)] for m in range(256)]
    orders = [p for k in range(1, 4) for p in permutations(range(3), k)]
    for masks in product(*choices):
        systems += 1
        # Delete light vertices using the actual mean degree.
        degree_sum = sum(m.bit_count() for m in masks)
        live = set(range(8))
        while True:
            def degree(x):
                return sum(1 for i, m in enumerate(masks)
                           if (m >> x & 1) and (x ^ (1 << i)) in live)
            low = [x for x in live if 32 * degree(x) < degree_sum]
            if not low:
                break
            live.remove(low[0])
        assert 6 * len(live) >= degree_sum

        for order in orders:
            event = static = full
            offset = 0
            for i in order:
                event &= shifted[masks[i]][offset]
                static &= masks[i]
                offset ^= 1 << i
            assert flat[event]
            walks += 1
            stale += event != static
            for x in range(8):
                state = x
                for i in order:
                    if not masks[i] >> state & 1:
                        break
                    state ^= 1 << i
                else:
                    assert event >> x & 1 and state ^ x == offset
                    continue
                assert not event >> x & 1

        # The inverse image under a conditional flip can fail to be affine.
        for i, j in permutations(range(3), 2):
            pre = sum(1 << x for x in range(8)
                      if masks[j] >> (x ^ (((masks[i] >> x) & 1) << i)) & 1)
            changed += not flat[pre]
    assert stale and changed
    print("guard systems", systems, "ordered tests", walks,
          "stale failures", stale, "nonflat inverse images", changed)


def independent(cols):
    # Small binary matroid, with columns represented by their bit masks.
    span = {0}
    for c in cols:
        if c in span:
            return False
        span |= {x ^ c for x in span}
    return True


def scaled_minors():
    matrices = witnesses = unscaled_failures = 0
    for r in (2, 3):
        for columns in product(range(1 << r), repeat=4):
            bases = [e for e in combinations(range(4), r)
                     if independent([columns[i] for i in e])]
            if not bases:
                continue
            matrices += 1
            first = bases[0]  # Lexicographically first, equivalently greedy.
            assert all(sum(first) < sum(e) for e in bases[1:])

            def monomial(e):
                return tuple(sum((x >> b) & 1 for x in e) for b in range(2))

            for slots in product(range(r), repeat=4):
                if len({slots[i] for i in first}) < r:
                    continue
                witnesses += 1
                # Modulo two every sign is +1. For a bucket matrix a minor
                # contributes exactly when this basis has distinct slots.
                terms = [monomial(e) for e in bases if len({slots[i] for i in e}) == r]
                assert terms.count(monomial(first)) == 1
                unscaled_failures += len(terms) % 2 == 0
    assert unscaled_failures
    print("independent row systems", matrices, "separated bases", witnesses,
          "losses without scaling", unscaled_failures)


def buckets():
    # Check the elementary counting step for arbitrary occupancy guesses.
    samples = 0
    for q in range(2, 9):
        L = 1 << (q - 1).bit_length()
        assert comb(q + L, L) <= 1 << (3 * q)

        def visit(left, depth, squares, slots):
            nonlocal samples
            if not depth:
                if squares <= 4 * q:
                    assert slots <= 10 * q
                    samples += 1
                return
            for m in range(left + 1):
                size = 1 << (max(1, m * m) - 1).bit_length()
                assert 2 * comb(m, 2) < size
                visit(left - m, depth - 1, squares + m * m, slots + size)

        visit(q, L, 0, 0)
    print("valid guessed occupancy vectors", samples)


def oracle():
    # Two four-bit blocks. A toy accepted set contains all inputs of weight
    # at most two, plus two weight-four inputs, to exercise live joins.
    yes = {x for x in range(256) if x.bit_count() <= 2} | {85, 170}
    live = sorted({x & 15 for x in yes} | {x >> 4 for x in yes})

    def label(part):
        return live.index(part) + 1 if part in live else 0

    def join(c, d):
        return bool(c and d and (live[c - 1] | (live[d - 1] << 4)) in yes)

    def tests(part):
        return int(part != 0), int(part.bit_count() >= 2)

    def masked(part, other):
        # A pair of exterior raw bits masks alternating index positions.
        mask = (5 if other & 1 else 0) ^ (10 if other & 2 else 0)
        return label(part) ^ mask, mask

    def trace(x):
        a, b = x & 15, x >> 4
        h, j = tests(a)
        k, m = tests(b)
        decision_guard = j | m | (h & k)
        p = label(a if decision_guard else 0)
        q = label(b if decision_guard else 0)
        return h, j, k, m, h | k, decision_guard, p, q, join(p, q)

    for x in range(256):
        a, b = x & 15, x >> 4
        p, zp = masked(a, b)
        q, zq = masked(b, a)
        assert join(p ^ zp, q ^ zq) == (x in yes)
        assert trace(x)[-1] == (x in yes)
    for base in (0, 4):
        assert len({trace(1 << j) for j in range(base, base + 4)}) == 1
    vectors = 0
    for taps in range(256):
        ok = all(len({(trace(1 << j), taps & (1 << j))
                      for j in range(base, base + 4)}) == 4 for base in (0, 4))
        if ok:
            assert taps.bit_count() >= 6
            vectors += 1
    assert vectors == 25
    print("toy decisions", 256, "raw tap subsets preserving unit separation", vectors)


def parameters():
    # Conservative integral comparisons. Test the asymptotic choices,
    # without treating the estimates as explicit thresholds for gates.
    cases = 0
    for e in (12, 16, 24, 32, 40, 64, 80, 128, 200):
        n = 1 << e
        for r in (0, 2, 1 << (e // 5)):
            k = 64 * n * e
            assert k * (n // 5 - r - 3 - (k - 1).bit_length()) - r - 2 > (
                n * n + 1) * (2 * (n + n * n).bit_length() + 3)
            assert n // 5 - r - 3 >= (k - 1).bit_length()
            cases += 1
    for C in (1, 100, 10**4, 10**6):
        g = 1000 * (C + 1)
        for e in (128, 256, 512, 1024):
            n = 1 << e
            k = (16 * n * n + g - 1) // g
            q = 2 * k
            assert n <= q <= n * n and C * (q + n * e * e) + 24 * n < n * n // 4
            gap = g * (e - (4 * g - 1).bit_length()) - 5 - (k - 1).bit_length()
            assert k * gap - 5 * q - 6 > 6 * n * n * e
            cases += 1
    print("parameter checks", cases)


if __name__ == "__main__":
    guards()
    scaled_minors()
    buckets()
    oracle()
    parameters()
