"""Finite structural checks. No circuit minimization or decision procedure."""
from collections import Counter
from itertools import combinations, product
from random import Random


def marking(r, polynomial, k):
    """Compare the union of images to binary span on every tuple."""
    q = 1 << r

    def mul(a, b):
        # Fixed small field tables in the polynomial basis.
        out = 0
        for i in range(r):
            if (b >> i) & 1:
                out ^= a << i
        while out >= q:
            out ^= polynomial << (out.bit_length() - r - 1)
        return out

    square = [mul(x, x) for x in range(q)]
    columns = {}
    marks = set()
    for c in range(1, q):
        values = [x ^ mul(c, square[x]) for x in range(q)]
        assert set(Counter(values).values()) == {2}
        marks.update(product(set(values), repeat=k))
    assert len(marks) * (1 << k) <= (q - 1) * q**k
    shifts = 0
    for a in product(range(q), repeat=k):
        span = {0}
        for x in a:
            span |= {v ^ x for v in span}
        assert (a in marks) == (len(span) < q)
        if a in marks:
            continue
        # The spare partners here occur in reversed address order.
        size = r * k
        full = (1 << size) - 1
        anchor = sum(x << (i * r) for i, x in enumerate(a))

        def reverse(x):
            return int(f"{x:0{size}b}"[::-1], 2)

        def move(pair, mask):
            left, right = pair
            change = (left ^ reverse(right)) & mask
            return left ^ change, right ^ reverse(change)

        root = anchor, reverse(full ^ anchor)
        masks = [sum(mul(c, square[x]) << (i * r) for i, x in enumerate(a))
                 for c in range(q)]
        line = [move(root, mask) for mask in masks]
        assert len(set(line)) == q and line[0] == root
        for s, e in product(range(q), repeat=2):
            assert move(line[s], masks[e]) == line[s ^ e]
            shifts += 1
        for word, spare in line[1:]:
            assert tuple((word >> (i * r)) % q for i in range(k)) in marks
            assert reverse(spare) ^ word == full
        columns[a] = len(line)
    print("field", q, "anchors", len(columns), "marked", len(marks), "moves", shifts)


def intervals():
    """All tables for a toy projection catalog, with two or four bits."""
    length, width = 4, 2
    N = length * width
    full = (1 << N) - 1
    blocks = [3 << (width * p) for p in range(length)]
    # One free bit per block, the other is fixed separately in each face.
    free = 0x55
    P = free.bit_count()
    Y = {x for x in range(1 << N) if x.bit_count() in (0, 1, 7, 8)} | {51, 90, 165, 204}
    weight = {x: (x & free).bit_count() for x in Y}
    code = [{x & b for x in Y} for b in blocks]
    for a in (1, 2):
        # Numerators over den, equivalent to the midpoint grid in two.md.
        den = 2 * a * length
        grids = [[0] + [2 * (i * length + p) + 1 for i in range(a)] + [den]
                 for p in range(length)]
        tests, messages = {}, {}
        for p, b in enumerate(blocks):
            other = full ^ b
            for y in range(1 << N):
                if y & b:
                    continue
                bits, bounds = [], []
                for c in grids[p][1:-1]:
                    hi = [x for x in Y if weight[x] * den <= P * c and y & ~x == 0]
                    lo = [x for x in Y if weight[x] * den >= P * c and x & other & ~y == 0]
                    bits.extend([not hi, bool(lo)])
                    bounds.append((hi, lo))
                tests[p, y] = tuple(bits)
                first = None
                for h, (l, u) in enumerate(zip(grids[p], grids[p][1:])):
                    lower = [0] if not l else bounds[h-1][1]
                    upper = [full] if u == den else bounds[h][0]
                    if lower and upper:
                        first = l, u, lower[0], upper[0]
                        break
                messages[p, y] = first
                if a == 1:
                    assert (first is None) == (tuple(bits) == (True, False))

        comparisons = 0
        for (p, y), bits in tests.items():
            for i in range(N):
                if (y | blocks[p]) >> i & 1:
                    continue
                larger = tests[p, y | (1 << i)]
                assert all(b <= c for b, c in zip(bits, larger))
                comparisons += 1
        seen, fibers = {}, {}
        enabled_inputs = 0
        for x in range(1 << N):
            active, output = {}, []
            for p, b in enumerate(blocks):
                item = messages[p, x & ~b]
                if item is None:
                    output.append(-2)
                else:
                    active[p] = item
                    output.append((x & b) if (x & b) in code[p] else -1)
            output = tuple(output)
            assert seen.setdefault(output, x in Y) == (x in Y)
            if x in Y:
                assert len(active) == length and min(output) >= 0
            if not active:
                continue
            enabled_inputs += 1
            i = max(active, key=lambda p: active[p][0])
            j = min(active, key=lambda p: active[p][1])
            alpha, _, lo, _ = active[i]
            _, beta, _, hi = active[j]
            ones = free & lo & ~blocks[i]
            zeros = free & ~hi & ~blocks[j]
            assert not (ones & ~x or zeros & x)
            W = free & ~(ones | zeros)
            assert den * W.bit_count() <= P * max(0, beta - alpha) + 2 * den
            eligible = 0
            for p in range(length):
                if not any(alpha < c < beta for c in grids[p]):
                    eligible |= blocks[p]
                else:
                    assert p not in active
            desc = (i, j, alpha, beta, lo, hi, tuple(active), x & ~free, x & W & eligible)
            assert fibers.setdefault(desc, output) == output
        print("selectors", 2 * a, "comparisons", comparisons, "enabled", enabled_inputs,
              "messages", len(seen), "descriptions", len(fibers))

    # Check the endpoint convention and the probability estimate on all grid gaps.
    count = 0
    for length in range(1, 16):
        for a in range(1, 6):
            den = 2 * length * a
            for l, u in combinations([0, *range(1, den, 2), den], 2):
                avoided = sum(not any(l < 2 * (i * length + p) + 1 < u for i in range(a))
                              for p in range(length))
                assert 2 * avoided <= max(0, 2 * length - (u - l)) + 2
                count += 1
    print("grid gaps", count)


def guard():
    """All grouped assignments and deviations for four groups of size three."""
    total, collisions = 0, 0

    def compute(x, other):
        inside, flags = [], []
        for j in range(4):
            g = (x >> (3 * j)) & 7
            partial = bool(g & 3)
            inside.extend((partial, partial or bool(g & 4)))
            flags.append(inside[-1])
        z, w = other & 1, other >> 1
        bad = bool(z or not w)
        a, b, c, d = flags
        joins = [a or b, c or d, a and b, c and d, (a or b) and (c or d)]
        G = bad or any(joins[2:])
        assert G == (bad or sum(flags) >= 2)
        masked = x if G else 0
        if not G:
            assert other == 2 and x.bit_count() <= 3
        return inside, joins, bad, G, masked, other

    for x, other in product(range(4096), range(4)):
        compute(x, other)
        total += 1
    for i in range(12):
        x = 7 << (3 * (i // 3))
        assert compute(x, 2) == compute(x ^ (1 << i), 2)
        collisions += 1
    print("guard inputs", total, "raw omissions", collisions)


if __name__ == "__main__":
    marking(1, 3, 3)
    marking(2, 7, 3)
    marking(3, 11, 4)
    intervals()
    guard()
