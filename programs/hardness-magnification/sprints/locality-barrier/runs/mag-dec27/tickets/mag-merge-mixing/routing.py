"""Finite checks for parity sampling and selection on fixed pins.

The example relation is a union of two explicitly listed neighborhoods.
No inner circuits are minimized or synthesized here.
"""
from collections import Counter
from itertools import combinations, product
from math import ceil, log2


def parity_probability():
    # State h counts the bins with odd occupancy. Keep counts of maps,
    # not floating point probabilities. Each map extends in exactly v ways.
    cases = 0
    for r in range(1, 17):
        v = 4*r
        counts = Counter({0: 1})
        for j in range(1, 65):
            nxt = Counter()
            for h, num in counts.items():
                if h:
                    nxt[h-1] += h*num
                if h < v:
                    nxt[h+1] += (v-h)*num
            counts = nxt
            assert sum(counts.values()) == v**j
            if j % 2:
                assert counts[0] == 0
            else:
                a = min(j//2, r)
                assert counts[0] * v**a <= (2*a)**a * v**j
            assert counts[0]**2 * (j+r)**j <= v**(2*j) * j**j
            cases += 1
    print("single-round collision probabilities", cases)


def refine(bins, width):
    # Split each bin separately. Retain its identity for recombination.
    return [(name, group[i:i+width])
            for name, group in enumerate(bins)
            for i in range(0, len(group), width)]


def split_check():
    # Exhaust every assignment to three bins, splitting bins at two
    # positions. Equality on a basis implies equality on every word.
    assignments = refined = 0
    for names in product(range(3), repeat=8):
        bins = [[i for i, tag in enumerate(names) if b == tag] for b in range(3)]
        parts = refine(bins, 2)
        assert len(parts) <= 3 + 8//2
        for i in range(8):
            got = [0]*3
            for b, group in parts:
                assert len(group) <= 2
                got[b] ^= int(i in group)
            assert got == [int(i in group) for group in bins]
        assignments += 1
        refined += int(len(parts) > sum(map(bool, bins)))
    print("partitions, nontrivial refinements", assignments, refined)


def subsets(seq, cap):
    for k in range(cap+1):
        yield from combinations(seq, k)


def match(names, buckets):
    # Tiny finite Hall control. All choices depend solely on names.
    if not names:
        return {}
    for j, group in enumerate(buckets):
        if names[0] in group:
            rest = match(names[1:], buckets[:j] + [()] + buckets[j+1:])
            if rest is not None:
                rest[j] = names[0]
                return rest
    return None


def toy(r):
    # Four blocks of four bits. Valid words use positions 0 and 2.
    # Create genuine incompatibilities between individually legal words.
    labels = (0, 1, 2, 3)
    cap = 3
    refs = {0: (0,)*4, 1: (5,)*4}
    changed = [(), (0,), (1,), (2,), (3,), (0, 1)]
    yes = {tuple(w ^ (4 if i in diff else 0) for i, w in enumerate(ref))
           for ref in refs.values() for diff in changed}
    live = [{y[i] for y in yes} for i in labels]

    def summary(x):
        colors = [word & 1 for word in x]
        return colors[0] ^ colors[1] ^ colors[2]

    for x, y in product(yes, repeat=2):
        if summary(x) == summary(y):
            assert sum(a != b for a, b in zip(x, y)) <= cap

    buckets = [order[i:i+r]
               for order in (labels, (0, 2, 1, 3), (1, 2, 0, 3))
               for i in range(0, len(order), r)]
    choices = {names: match(names, buckets) for names in subsets(labels, cap)}
    assert all(plan is not None for plan in choices.values())
    for names, plan in choices.items():
        assert sorted(plan.values()) == list(names)
        assert all(w in buckets[j] for j, w in plan.items())

    parts = refine([(0, 1), (2, 3)], ceil(4/r))
    def sketch(w):
        return tuple(sum((w >> k) & 1 for k in part) % 2 for _, part in parts)
    decode = [{sketch(w): w for w in row} for row in live]
    assert all(len(row) == len(tab) for row, tab in zip(live, decode))
    # All wires, including wires from blocks not currently selected.
    pins = [[tuple((i, k) for i in group for k in part) for _, part in parts]
            for group in buckets]
    assert all(len(raw) <= 4 + r and len({i for i, _ in raw}) <= r
               for sets in pins for raw in sets)

    def join(a, b):
        if a is None or b is None:
            return None
        assert a.keys().isdisjoint(b.keys())
        total = a | b
        return total if any(all(y[i] == w for i, w in total.items()) for y in yes) else None

    # Build the local output tables for each routed word once. A bit
    # reads only its pins and the current assignment, even when unused.
    def received(j, chosen, w):
        bits = []
        for raw in pins[j]:
            bits.append(sum((w >> k) & 1 for i, k in raw if i == chosen) % 2)
        return tuple(bits)
    local = {}
    for j, group in enumerate(buckets):
        for idx in group:
            for w in range(16):
                code = received(j, idx, w)
                assert code == sketch(w)
                value = decode[idx].get(code)
                local[j, idx, w] = None if value is None else {idx: value}
        assert not any(received(j, None, 15))

    tallies = Counter()
    for x in product(range(16), repeat=4):
        ref = refs[summary(x)]
        names = tuple(i for i in labels if x[i] != ref[i])
        valid = all(x[i] in live[i] for i in labels)
        provisional = False
        if len(names) > cap:
            tallies["overflow"] += 1
        else:
            plan = choices[names]
            level = [local[j, plan[j], x[plan[j]]] if j in plan else {}
                     for j in range(len(buckets))]
            while len(level) > 1:
                level = [join(level[k], level[k+1] if k+1 < len(level) else {})
                         for k in range(0, len(level), 2)]
            if level[0] is None:
                tallies["live but incompatible"] += int(valid)
            else:
                full = tuple(level[0].get(i, ref[i]) for i in labels)
                if valid:
                    assert full == x
                provisional = full in yes
        accepted = valid and provisional
        assert accepted == (x in yes)
        tallies["accepted"] += int(accepted)
        tallies["false positives without validity"] += int(provisional and not valid)
    assert tallies["accepted"] == len(yes)
    assert (tallies["false positives without validity"] > 0) == (r <= 3)
    print("mixing, address lists, decisions", r, len(choices), dict(tallies))


def ledger():
    # Check monotonicity and the two-sided size estimate. s is a square,
    # B is a power of two and all computations use small toy dimensions.
    count = 0
    for n in (4, 8, 16, 32, 64, 128, 256):
        s = n*n
        ell = s.bit_length()-1
        H = s*ell
        B = 1 << (s*H - 1).bit_length()
        for r in sorted({1, s, H, B, *(1 << i for i in range(B.bit_length()))}):
            v = max(r, s)
            d = ceil(16*ell/log2(1+v/s))
            F = ell/log2(1+r/s)
            G = ell/log2(2+r/s)
            assert H <= v*d <= 17*B
            # For r/s small, v*d/(r*F) tends to 16/ln(2).
            assert 15*r*F <= v*d <= 24*r*F and 16*G <= d <= 30*G
            assert r*ceil(B/v) < 2*B
            # Normalize gate and pin contributions per candidate bucket.
            b = r.bit_length()
            assert b <= r and v*d*b <= 17*B*r
            assert H*v*d <= r*B*d and ell <= d*r
            assert n*F <= B*G
            count += 1
    print("size ledgers", count)


if __name__ == "__main__":
    parity_probability()
    split_check()
    for r in (1, 2, 3, 4):
        toy(r)
    ledger()
