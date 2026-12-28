"""Finite support and row arithmetic. No source machine or path computation."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb, isqrt
from random import Random


def bits(x):
    while x:
        bit = x & -x
        yield bit
        x ^= bit


def up_to(n, cap):
    return [sum(1 << i for i in subset) for k in range(cap + 1)
            for subset in combinations(range(n), k)]


def encode(rows, n):
    return tuple(sum(1 << j for j, pool in enumerate(rows) if pool & s)
                 for s in range(1 << n))


def masks():
    # All nonempty repeated-row multisets at these two budgets.
    n = 3
    total = feasible = constrained = 0
    for m, w, e in [(2, 3, 1), (1, 6, 1), (2, 2, 0)]:
        cap = w // (2 * e + 1)
        layouts = []
        for rows in combinations_with_replacement(range(1, 1 << n), w):
            col = encode(rows, n)
            left = lambda i, b: (col[i] & ~col[b]).bit_count()
            difficult = set()
            for i in (1, 2, 4):
                if all(left(i, b) > 2 * e for b in up_to(n, cap) if not i & b):
                    difficult.add(i)
            assert len(difficult) <= cap
            for p in range(1, 1 << n):
                assert sum(left(i, p ^ i) > 2 * e for i in bits(p)) <= cap
            layouts.append(col)
        for mats in product(layouts, repeat=m):
            for d in range(1, n + 1):
                total += 1
                supports = up_to(n, d)
                exact = all(any((c[a] ^ c[b]).bit_count() > 2 * e for c in mats)
                            for a, b in combinations(supports, 2))
                if exact:
                    feasible += 1
                    for p in range(1, n - m * cap + 1):
                        assert d <= p - 1 + cap * (m * cap // p)
                        constrained += 1
    # Each label is difficult somewhere. Repeated private rows protect all.
    for m, w, e in [(3, 6, 1), (4, 5, 2)]:
        cap = w // (2 * e + 1)
        n = m * cap
        private = [encode([1 << (j * cap + t) for t in range(cap)
                           for _ in range(2 * e + 1)], n) for j in range(m)]
        assert all(any((c[a] ^ c[b]).bit_count() > 2 * e for c in private)
                   for a, b in combinations(range(1 << n), 2))
    print(total, "layout/cap cases,", feasible, "exact,", constrained, "eligible bounds")


def witness():
    # Produce the covers in the proof with p > 1 and separately chosen additions.
    rng = Random(812)
    n, m, w, e = 32, 4, 8, 1
    cap = w // (2 * e + 1)
    p = cap * isqrt(m)
    universe = set(range(n))

    def uncovered(c, i, others):
        residual = c[i]
        for t in others:
            residual &= ~c[t]
        return residual.bit_count()

    additions = hard = tight = 0
    for trial in range(256):
        mats = [[rng.randrange(1 << w) for i in universe] for j in range(m)]
        # Sometimes reserve three rows solely for one label.
        if trial % 2:
            for j, c in enumerate(mats):
                for i in universe:
                    c[i] &= ~7
                c[j] |= 7
        elif trial % 4 == 0:
            # Every candidate has two exceptional collections. Each needs
            # two outside labels, with no sharing between the collections.
            mats = [[0] * n for j in range(m)]
            for j, c in enumerate(mats):
                c[j], c[(j + 1) % p] = 15, 240
                for t, mask in enumerate((1, 2, 16, 32)):
                    c[4 + 4 * j + t] = mask
        avoid = set()
        covers = {}
        for j, c in enumerate(mats):
            for i in universe:
                for subset in combinations(sorted(universe - {i}), cap):
                    if uncovered(c, i, subset) <= 2 * e:
                        covers[j, i] = subset
                        break
                else:
                    avoid.add(i)
        assert len(avoid) <= m * cap
        hard += len(avoid)
        chosen = set(sorted(universe - avoid)[:p])
        trouble = {i: [j for j, c in enumerate(mats)
                       if uncovered(c, i, chosen - {i}) > 2 * e] for i in chosen}
        pivot = min(chosen, key=lambda i: len(trouble[i]))
        assert len(trouble[pivot]) <= m * cap // p
        base = chosen - {pivot}
        for j in trouble[pivot]:
            additions += 1
            base.update(covers[j, pivot])
        assert pivot not in base and len(base) <= p - 1 + cap * (m * cap // p)
        assert all(uncovered(c, pivot, base) <= 2 * e for c in mats)
        tight += len(base) == p - 1 + cap * (m * cap // p)
    assert hard and additions and tight
    print("256 joint masks,", hard, "excluded labels,", additions, "covers,", tight, "at bound")


def intervals():
    # All monotone Boolean functions on two labels as four-bit truth tables.
    functions = [0, 8, 10, 12, 14, 15]
    layouts = [tuple(sum(((f >> s) & 1) << i for i, f in enumerate(rows))
                     for s in range(4)) for rows in combinations_with_replacement(functions, 3)]
    cases = exact_only = robust = 0
    for d in (1, 2):
        possible = up_to(2, d)
        states = [(h, s) for s in possible for h in possible if h & ~s == 0]
        opponents = [(a, b) for a, b in combinations(states, 2)
                     if (a[0] & ~b[1]) | (b[0] & ~a[1])]
        # For E = 1 enumerate actual perturbed replies as a set per state.
        options = {c: {(h, s): {r for r in range(8)
                                if (c[h] & ~r).bit_count() + (r & ~c[s]).bit_count() <= 1}
                       for h, s in states} for c in layouts}
        for mats in product(layouts, repeat=2):
            cases += 1
            def separated(a, b):
                return any(options[c][a].isdisjoint(options[c][b]) for c in mats)
            exact = all(separated((a, a), (b, b)) for a, b in combinations(possible, 2))
            safe = all(separated(a, b) for a, b in opponents)
            condition = all(any((c[i] & ~c[s]).bit_count() >= 3 for c in mats)
                            for s in possible for i in (1, 2) if not s & i)
            assert safe == condition
            if safe:
                robust += 1
                assert exact
                for h, s in states:
                    for replies in product(*(options[c][h, s] for c in mats)):
                        result = sum(i for i in (1, 2) if all(
                            (c[i] & ~r).bit_count() <= 1 for c, r in zip(mats, replies)))
                        assert not h & ~result and not result & ~s
            exact_only += exact and not safe
    assert exact_only and robust
    print(cases, "monotone cases,", robust, "interval robust,", exact_only, "exact only")


def polynomial_layout():
    # Degree one at both levels, retaining equality cases at 2E.
    n, outer, q, copies, e = 9, 3, 5, 2, 3

    def value(i, field, x):
        return (i % field + i // field * x) % field

    caps = Counter()
    for shift in (0, 2):
        # The original labeling overperforms. A second injective choice
        # of inner polynomials attains the error boundary for six rivals.
        mats = []
        for u, v in product(range(outer), repeat=2):
            group = [i for i in range(n) if value(i, outer, u) == v]
            rows = [sum(1 << i for i in group if value(i + shift * (i >= 3), q, x) == y)
                    for x, y in product(range(q), repeat=2)] * copies
            mats.append(encode(rows, n))
        for s in range(1 << n):
            for i in bits(((1 << n) - 1) ^ s):
                best = max((c[i] & ~c[s]).bit_count() for c in mats)
                caps[shift, s.bit_count(), best] += 1
                if s.bit_count() <= 5 or shift == 0:
                    assert best > 2 * e
    assert caps[2, 6, 2 * e] > 0
    # Conservative constants in (6) at a larger scale with room in (4).
    q, outer, w, e, n = 53, 13, 53**2, 5, 131072
    cap = w // (2 * e + 1)
    assert outer**2 * cap + outer * cap <= n
    assert q <= cap // 4 and q**3 >= n and outer**5 >= n
    d = q * outer // (4 * 3 * 5)
    assert (q * outer - d * 3 * 5) * (w // (q * q)) > 2 * e * outer
    print(sum(caps.values()), "polynomial separations, larger instance d =", d)


def pairs():
    # XOR matchings on a three-dimensional cube. Every support through
    # size four has a direction with at most two colliding labels.
    x = 255
    e = 1
    pools = [x ^ s for s in up_to(8, 2) if s.bit_count() == 2]
    spurious = 0
    for s in up_to(8, 4):
        answer = x
        best = 8
        for step in (1, 2, 4):
            colliding = sum(1 << i for i in range(8)
                            if s >> i & 1 and s >> (i ^ step) & 1)
            best = min(best, colliding.bit_count())
            singletons = 0
            for a in range(8):
                if a & step:
                    continue
                bucket = (1 << a) | (1 << (a ^ step))
                # Clean complementary signatures recovered by 2E+1 copies.
                tags = [{i >> bit & 1 for i in range(8) if (bucket & s) >> i & 1}
                        for bit in range(3)]
                if all(len(tag) == 1 for tag in tags):
                    name = sum(next(iter(tag)) << bit for bit, tag in enumerate(tags))
                    singletons |= 1 << name
            assert singletons == s & ~colliding
            negative = 0
            for pool in pools:
                row = any(((pool & s) >> i & 1) and (s >> (i ^ step) & 1) for i in range(8))
                assert bool(row) == bool(pool & colliding)
                # The entire budget can spoil this batch, preserving majority.
                for edits in range(e + 1):
                    ones = 2 * e + 1 - edits if row else edits
                    assert (ones > e) == bool(row)
                if not row:
                    negative |= pool
            reported = x ^ negative
            assert not colliding & ~reported
            if colliding.bit_count() <= 2:
                assert reported == colliding
            spurious += bool(reported & ~s)
            answer &= singletons | reported
        assert best <= 2 and answer == s
    assert spurious
    print(len(up_to(8, 4)), "cube supports,", spurious, "local overestimates, exact intersection")


def moment():
    # Count maps by occupied buckets, without independence between repeats.
    for d, h in product(range(1, 12), range(1, 7)):
        b = 16 * d * h
        occupied = Counter({0: 1})
        for _ in range(d):
            new = Counter()
            for k, count in occupied.items():
                new[k] += count * k
                new[k + 1] += count * (b - k)
            occupied = new
        assert sum(occupied.values()) == b**d
        mass = sum(count * 4**(d - k) for k, count in occupied.items())
        assert mass**h < 2**d * b**(d * h)
        for n in range(1, 9):
            if d <= 2**n:
                assert comb(2**n, d) * mass**h < 4**(d * n) * b**(d * h)
    print("66 exact repeat moments and union bounds")


if __name__ == "__main__":
    masks()
    witness()
    intervals()
    polynomial_layout()
    pairs()
    moment()
