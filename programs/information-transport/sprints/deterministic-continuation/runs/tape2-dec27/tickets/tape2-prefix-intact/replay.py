"""Finite adverse cases for intact suppliers. Python 3.10+, no external data."""
from itertools import combinations, product
from random import Random

RNG = Random(713022)


def mul(a, b):
    """Binary polynomials, with no reduction."""
    p = 0
    while b:
        if b & 1:
            p ^= a
        a <<= 1
        b >>= 1
    return p


def reverse(a, width):
    return int(format(a, f"0{width}b")[::-1], 2)


def remainder(a, mod):
    while a.bit_length() >= mod.bit_length():
        a ^= mod << (a.bit_length() - mod.bit_length())
    return a


def check_reduction():
    cases = 0
    for n in range(1, 7):
        mask = (1 << n) - 1
        for mod in range(1 << n, 2 << n):
            rev = reverse(mod, n + 1)
            recip = next(r for r in range(mask + 1) if mul(rev, r) & mask == 1)
            for p in range(1 << (2 * n - 1)):
                q = reverse(mul(reverse(p, 2 * n), recip) & mask, n)
                assert p ^ mul(q, mod) == remainder(p, mod)
                cases += 1
    return cases


def times(a, b):
    # F_16, modulus X^4 + X + 1.
    return remainder(mul(a, b), 0b10011)


def evaluate(v, i):
    a = 0
    for x in reversed(v):
        a = times(a, i) ^ x
    return a


def plus(v, w):
    assert len(v) == len(w)
    return tuple(a ^ b for a, b in zip(v, w))


def scale(v, a):
    return tuple(times(x, a) for x in v)


def roots(group):
    out = (1,)
    for i in group:
        out = plus((0,) + out, scale(out + (0,), i))
    return out


def check_lookup():
    # The two Z names include all five low tag bits. Undo the translation
    # in a clean batch, leaving x unchanged. A second check inverts only a
    # low-block permutation, without changing the high ordinal.
    count = 0
    clean = 0b010111011111
    for z in range(1 << 10):
        for x in range(16):
            high = RNG.randrange(16)
            s = RNG.randrange(16)
            offset = evaluate((0, high, z & 15, (z >> 4) & 15, z >> 8), x)
            target = s ^ offset
            fixed = evaluate((0, 0, clean & 15, (clean >> 4) & 15, clean >> 8), x)
            slot = target ^ fixed
            assert evaluate((slot, 0, clean & 15, (clean >> 4) & 15, clean >> 8), x) == target
            for length in (2, 4, 8, 16):
                loc = s ^ (offset & (length - 1))
                assert loc // length == s // length
                assert loc % length == target % length
                assert loc ^ (offset & (length - 1)) == s
                count += 1
    return count


def check_pairs():
    # Exhaust all unordered complementary halves of eight points, with all
    # pairs of scalar errors. This allows discrepancies even on zero units.
    count = 0
    for rest in combinations(range(1, 8), 3):
        a = {0, *rest}
        b = set(range(8)) - a
        u, w = roots(a), roots(b)
        assert [i for i in range(8) if not evaluate(u, i)] == sorted(a)
        assert [i for i in range(8) if not evaluate(w, i)] == sorted(b)
        j = next(i for i in range(4) if u[i] != w[i])
        inv = next(i for i in range(16) if times(i, u[j] ^ w[j]) == 1)
        for x, y in product(range(16), repeat=2):
            v = tuple(RNG.randrange(16) for _ in range(5))
            y1, y2 = plus(v, scale(u, x)), plus(v, scale(w, y))
            # Read just two coefficient positions from each y.
            top, low = y1[4] ^ y2[4], y1[j] ^ y2[j]
            scalar = times(inv, low ^ times(top, w[j]))
            assert scalar == x
            assert plus(y1, scale(u, scalar)) == v
            count += 1
    return count


def check_sample(J):
    # Generate active units with chosen blind sets. On a miss give the
    # supplier an independent hidden error, including on default units.
    K = 16
    r = K // J
    starts = [0] + [s * r + 1 for s in range(1, J)] + [K]
    lengths = [b - a for a, b in zip(starts, starts[1:]) if a < b]
    assert sum(lengths) == K and max(lengths) == r + 1
    zero = lambda length: (0,) * length
    units = []
    for num in range(512):
        length = RNG.choice(lengths)
        v = zero(length)
        if num % 4:
            blind = RNG.sample(range(K), RNG.randrange(length))
            vec = scale(roots(blind), RNG.randrange(1, 16))
            v = vec + zero(length - len(vec))
        suppliers = []
        for i in range(K):
            if evaluate(v, i):
                y = v
            else:
                y = tuple(RNG.randrange(16) for _ in range(length))
                y = (y[0] ^ evaluate(y, i),) + y[1:]
            assert evaluate(y, i) == evaluate(v, i)
            if evaluate(y, i):
                assert y == v
            suppliers.append(y)
        units.append((v, suppliers))

    pending = {j for j, (v, _) in enumerate(units) if any(v)}
    initial = len(pending)
    chosen = []
    while pending:
        i, missed = min(((i, {j for j in pending if not evaluate(units[j][0], i)})
                         for i in range(K)), key=lambda pair: len(pair[1]))
        assert len(missed) * J <= len(pending)
        chosen.append(i)
        pending = missed
    assert J ** (len(chosen) - 1) <= initial
    wrong = 0
    for v, suppliers in units:
        out = [0] * len(v)
        naive = [0] * len(v)
        for i in chosen:
            y = suppliers[i]
            for j, bit_group in enumerate(y):
                naive[j] |= bit_group
                if evaluate(y, i):
                    out[j] |= bit_group
        assert tuple(out) == v
        wrong += tuple(naive) != v
    assert wrong > 0
    return len(units), len(chosen), wrong

def check_spares():
    # One 3-bit spare cube, arbitrary placement of the fully revealed
    # copies. For every set of ignored coordinates, check all binary
    # change patterns and the largest subcube through every forced bit.
    # The units have a common nonzero evaluation. Therefore on changed
    # copies a matching supplier must give the same vector, and a repeated
    # change in the supplier forces its disclosure on the candidate.
    points = range(8)
    tests = 0
    for changed in range(1, 256):
        locations = {s for s in points if changed >> s & 1}
        for s in locations:
            max_dim = 0
            for mask in points:
                free = {x for x in points if (x ^ s) & ~mask == 0}
                if free <= locations:
                    assert len(free) == 1 << mask.bit_count()
                    max_dim = max(max_dim, mask.bit_count())
            assert 1 << max_dim <= len(locations)
            for ignored in points:
                # A repeated supplier unit equal to the changed one at s
                # is disclosed on all copies, whether literal or regular.
                forced = {s ^ j for j in points if (j | ignored) == ignored}
                if len(forced & locations) == len(forced):
                    assert 3 - ignored.bit_count() >= 3 - max_dim
                tests += 1
    return tests


def compute(op, vals, pins, full):
    if op == 0:
        return vals[pins[0]] & vals[pins[1]]
    if op == 1:
        return vals[pins[0]] | vals[pins[1]]
    return full ^ vals[pins[0]]


def check_graphs():
    # Six original primaries project to three variables, one repeated,
    # and two constants. Evaluate the full circuit on the six specified
    # projected addresses. Then merge, prune, restore and compare.
    data = [(x, y, z, x, 1, 0) for x, y, z in product(range(2), repeat=3)
            if not (x and z)]
    full = (1 << len(data)) - 1
    prim = [sum(row[i] << j for j, row in enumerate(data)) for i in range(6)]
    cube = list(product(range(2), repeat=6))
    all_bits = (1 << len(cube)) - 1
    raw = [sum(row[i] << j for j, row in enumerate(cube)) for i in range(6)]
    cases = aliases = removed = 0
    for _ in range(12000):
        graph = {}
        vals = list(prim)
        for g in range(6, RNG.randrange(14, 46)):
            op = RNG.randrange(3)
            pins = tuple(RNG.randrange(g) for _ in range(1 if op == 2 else 2))
            graph[g] = (op, pins)
            vals.append(compute(op, vals, pins, full))
        if vals[-1] in (0, full):
            continue
        # A surviving gate can never have a constant-trace parent.
        rep = {}
        for j, value in enumerate(vals):
            rep.setdefault(value, j)
        output = len(vals) - 1
        root = rep[vals[output]]
        if root < 6:
            continue
        queue = [root]
        reduced = {}
        while queue:
            g = queue.pop()
            if g < 6 or g in reduced:
                continue
            op, pins = graph[g]
            old = tuple(rep[vals[j]] for j in pins)
            assert all(vals[j] not in (0, full) for j in old)
            reduced[g] = (op, old)
            queue.extend(old)
        small = dict(enumerate(prim[:3]))
        for g in sorted(reduced):
            op, pins = reduced[g]
            small[g] = compute(op, small, pins, full)
        assert small[root] == vals[output]
        extra = {g: desc for g, desc in graph.items() if g not in reduced}
        const_pins = sum(vals[j] in (0, full) for _, pins in graph.values() for j in pins)
        assert const_pins <= 2 * len(extra)
        removed += len(extra)
        original = list(raw)
        restored = list(raw)
        for g, (op, pins) in graph.items():
            original.append(compute(op, original, pins, all_bits))
            if g in reduced:
                _, old = reduced[g]
                # Each pin keeps its old gate or picks a primary or extra gate.
                new = tuple(dst if src in reduced else src for src, dst in zip(pins, old))
                assert pins == new
                aliases += sum(src != dst for src, dst in zip(pins, old))
            else:
                new = extra[g][1]
            restored.append(compute(op, restored, new, all_bits))
        assert output == root or output in extra
        assert restored[output] == original[output]
        cases += 1
    assert cases and aliases and removed
    return cases, removed, aliases


if __name__ == "__main__":
    print("monic divisions", check_reduction())
    print("lookup and block translations", check_lookup())
    print("two-position decompositions", check_pairs())
    for level in (2, 4, 8, 16):
        print("level, units, indices used, naive failures", level, *check_sample(level))
    print("spare subcube tests", check_spares())
    print("graphs, removed gates, restored aliases", *check_graphs())
