"""Test large padding ratios and collinear responses in the pinned construction."""
from fractions import Fraction
from itertools import combinations, product

M = 4
VARS = set(range(3 * M))
PAIRED = range(2 * M)
MARKER = 3 * M
HELPERS = {MARKER + 1, MARKER + 2}
ACTIVE = range(4 * M - 1)
CUTS = [{2*i + b for i, b in enumerate(bits)} | {MARKER}
        for bits in product(range(2), repeat=M)]


def incidence(masks, k):
    # One bit per occurrence, including any repeated masks.
    seen = [0] * k
    for j, mask in enumerate(masks):
        for v in mask:
            seen[v] |= 1 << j
    return seen


def cover(r):
    k = 3 * r
    fillers = sorted(set(range(k)) - set(PAIRED) - {MARKER})
    step = (r - 3) // 2
    groups = [set(fillers[i:i+step]) for i in range(0, len(fillers), step)]
    assert len(groups) <= 12
    masks = []

    def finish(base):
        assert len(base) <= r
        for v in fillers:
            if len(base) == r:
                break
            base.add(v)
        assert len(base) == r and all(len(base & s) in (1, 2) for s in CUTS)
        masks.append(base)

    for size in (1, 2):
        for gs in combinations(groups, size):
            finish({MARKER}.union(*gs))
    for v, g in product(PAIRED, groups):
        finish({MARKER, v} | g)
    for i, j in combinations(PAIRED, 2):
        finish({i, j, i ^ 1})
    seen = incidence(masks, k)
    assert 0 < len(masks) < 1000 * (M + 1)**2
    count = 0
    for i, j in combinations(range(k), 2):
        assert seen[i] & seen[j]
        count += 1
    return count, seen


def compensated(r):
    # Identical signatures need only one representative, plus a second
    # representative to test within-class multiplicity.
    k = 3 * r
    padding = set(range(len(ACTIVE), len(ACTIVE) + r - M))
    outside = set(range(k)) - set(ACTIVE) - padding
    representatives = list(ACTIVE) + sorted(padding)[:2] + sorted(outside)[:2]
    fixed = {}
    tested = 0
    for a in combinations(range(3*M), M):
        a = set(a)
        masks = [a | padding] + [padding | HELPERS | {MARKER, i} for i in VARS - a]
        assert all(len(mask) == r for mask in masks)
        assert all(1 <= len(mask & s) <= 2 for mask in masks[1:] for s in CUTS)
        seen = incidence(masks, k)
        assert all(seen[i] == (1 << (2*M+1)) - 1 for i in padding)
        assert all(seen[i] == 0 for i in outside)
        for i, j in combinations(representatives, 2):
            value = (seen[i] & seen[j]).bit_count()
            if i in VARS and j in ACTIVE:
                assert value == ((i in a and j in a) if j in VARS else i not in a)
            else:
                assert value == fixed.setdefault((i, j), value)
                assert 0 <= value <= 2*M + 1
            tested += 1
    return tested


def read(word, p, q, decoded):
    x, y = word
    return (sum(p[i] for i in range(x.bit_length()) if x >> i & 1)
            + sum(q[i] for i in range(y.bit_length()) if y >> i & 1)
            + decoded * (x-y))


def parallel(r, seen):
    b, t = 15, 21
    # Every scalar switch value v represents the column (-3v,0,5v).
    # Rows additionally read arbitrary decoded terms of much larger size.
    rows = [(-3, 1 << 1024), (0, -(1 << 1500)), (5, 1 << 2048)]
    targets = []
    for e, (i, j) in enumerate(combinations(ACTIVE, 2)):
        if i not in VARS:
            continue
        p = [(-1)**(h+e) * (1 << (h*h+e)) for h in range(t+1)]
        q = [(-1)**e * (1 << (h+e)) for h in range(t+1)]
        price = [(p[h]+q[h], p[h+1]+q[h]-p[h]) for h in range(b, t)]
        targets.extend(x for pair in price for x in pair)
        bound = sum(abs(x) for pair in price for x in pair)
        for payload in range((1 << (t-b)) + 2):
            actual = read((payload << b, 0), p, q, 0)
            assert abs(actual - Fraction(payload * p[t], 1 << (t-b))) <= bound
    scale = max(map(abs, targets))
    assert scale > 0 and len(set(map(abs, targets))) > 1000
    discounts = [0] * len(rows)
    # Use consecutive positions of one padding edge in distinct blocks.
    # Block zero is active and gets the odd, maximal fixed multiplicity.
    i, j = len(ACTIVE), len(ACTIVE)+1
    u = (seen[i] & seen[j]).bit_count()
    assert 0 < u < (1 << b)
    nblocks = 0
    for target, sign, copy in product(targets, (1, -1), range(2)):
        add = 2*M + 1 if not nblocks else 0
        nblocks += 1
        lo = 1 << (t-1)
        if copy:
            ends = [(lo, lo-u), (2*lo, 2*lo-u)]
        else:
            ends = [(u, 0), (u+lo, lo)]
        ends = [(x + ((add+add%2) << t), y + ((add%2) << t)) for x, y in ends]
        assert all(x-y == u + (add << t) for x, y in ends)
        # Set Q at t-1 to scale. Either kind of move reads scale.
        # The initial endpoint depends on the target and sign only.
        start = int(sign * target >= 0)
        for index, (factor, decoded) in enumerate(rows):
            p, q = [0] * (t+5), [0] * (t+5)
            q[t-1] = factor * scale
            physical = decoded << ((nblocks-1) * (t+5))
            first, second = [read(word, p, q, physical) for word in ends]
            assert second-first == factor * scale
            saving = max(0, (1 if start else -1) * (second-first))
            assert saving >= sign * factor * target
            discounts[index] += saving
    assert all(d >= 2 * abs(f) * sum(map(abs, targets))
               for d, (f, _) in zip(discounts, rows))
    # Even the rough bound w >= d suffices to fit these blocks.
    assert nblocks * (t+5) <= 3*r * (3*r-1) // 2
    return len(targets), nblocks


if __name__ == "__main__":
    for r in (16, 64, 1024):
        count, seen = cover(r)
        print("r", r, "edges", count, "compensated checks", compensated(r))
    print("parallel switches, reserved blocks", parallel(r, seen))
