"""Exact ladder checks, including overlapping candidate moves and a finite budget."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, log


def root():
    def compare(a, b):
        # Multiply F(a/b,3/2) - 1/2 by 4b and exponentiate in base 3.
        x, y = 2 * a + 3 * b, 2 * a - 3 * b
        return x**x * y**y - a**(x + y) * 3**(x + 2 * b)

    assert compare(863, 100) < 0 < compare(864, 100)
    assert 3**12618 < 4**10000 < 3**12620
    assert F(863 * 1309, 10**6) > 1
    lo, hi = 8.63, 8.64
    for _ in range(45):
        a = (lo + hi) / 2
        p = .5 + .75 / a
        value = a * (p * log(p / .75, 3) + (1 - p) * log((1 - p) / .25, 3))
        if value > .5:
            hi = a
        else:
            lo = a
    lam = log(3 * (1 - 1.5 / a) / (1 + 1.5 / a), 3) / 2
    d = (.5 + 1.5 * lam) / a
    print("approximate coefficients L, log3 L, log3 ln L",
          a / 2, -1 / (4 * d), (1 - lam) / (2 * d))


def label(horiz, cuts):
    """Bits 2i and 2i+1 are top and bottom edges. Append interior rungs."""
    assert horiz.bit_count() % 2 == 0
    out = horiz
    for i in range(1, cuts):
        odd = (horiz & ((1 << (2 * i)) - 1)).bit_count() % 2
        out |= odd << (2 * cuts + i - 1)
    return out


def pairs(mask, cuts):
    errors = [j for j in range(2 * cuts) if mask >> j & 1]
    return list(zip(errors[::2], errors[1::2]))


def power_set_check():
    checked = 0
    for cuts in range(1, 9):
        for m in range(1 << (2 * cuts)):
            if m.bit_count() % 2:
                continue
            union = 0
            for e, f in pairs(m, cuts):
                move = label(1 << e | 1 << f, cuts)
                assert not (union & move)
                assert move.bit_count() == 2 + f // 2 - e // 2
                union |= move
            assert union == label(m, cuts)
            checked += 1
    print("pair decompositions", checked)


def row_errors(mask, cuts):
    out = 0
    for i in range(cuts):
        for r in range(2):
            prefix = sum(1 << (2 * j + r) for j in range(i + 1))
            out |= ((mask & prefix).bit_count() % 2) << (2 * i + r)
    return out


def small():
    """Two rows of length four, conditioned on correct strong votes."""
    cuts, t, h = 3, 2, 1
    words = [x for x in range(64) if x.bit_count() % 2 == 0]
    code = {x: label(x, cuts) for x in words}
    moves = [(x, code[x]) for x in words if x.bit_count() == 2]
    assert len(moves) == 15
    names = ["first", "aligned", "all", "grouped", "cap2"]
    menus = {name: set() for name in names}
    costs = Counter()
    loss_at = {name: [0] * 6 for name in names}
    stats = Counter()
    examples = {}
    abort = total = 0
    # All 32 transformed truths are equally likely by public masking.
    # End rungs and corner have been gauged to zero using the strong votes.
    sizes = [t] * 6 + [1, 1]
    length = sum(sizes)
    for votes in product(*(range(k + 1) for k in sizes)):
        multiplicity = 1
        for k, v in zip(sizes, votes):
            multiplicity *= comb(k, v)
        loss = {x: sum(k - v if code[x] >> j & 1 else v
                       for j, (k, v) in enumerate(zip(sizes, votes))) for x in words}
        fit = min(words, key=loss.get)
        active = [p for p, move in moves if loss[fit ^ p] - loss[fit] <= h]
        exact = aligned = 0
        for p in active:
            exact |= p
            if p in (3, 12, 48):
                aligned |= p
        grouped = sum(block for block in (3, 12, 48) if block & exact)
        chosen = (0, aligned, exact, grouped, None if grouped == 63 else grouped)
        for x in words:
            weight = multiplicity * 3**(length - loss[x])
            total += weight
            err = fit ^ x
            for e, f in pairs(err, cuts):
                p = 1 << e | 1 << f
                gap = loss[fit ^ p] - loss[fit]
                score = loss[x ^ p] - loss[x]
                assert gap == -score >= 0
                if p & ~exact:
                    assert score < -h
                if p & ~aligned and gap <= h:
                    assert e // 2 != f // 2
                    stats["aligned misses"] += 1
                    examples.setdefault("miss", (votes, x, fit, p, aligned, exact))
            if any(p & q for p, q in combinations(active, 2)):
                stats["overlap"] += 1
            if row_errors(err & ~exact, cuts) & ~row_errors(err, cuts):
                stats["new site error"] += 1
                examples.setdefault("moved", (votes, x, fit, exact, err, err & ~exact))
            for name, take in zip(names, chosen):
                menus[name].add(take or 0)
                if take is None:
                    abort += weight
                    for j in range(6):
                        loss_at[name][j] += weight  # fair guess, twice risk
                    continue
                costs[name] += weight * take.bit_count()
                y = row_errors(err & ~take, cuts)
                for j in range(6):
                    loss_at[name][j] += 2 * weight * (y >> j & 1)
    assert total == 32 * 4**length
    print("t,h", t, h, stats, examples)
    print("abort", F(abort, total))
    for name in names:
        print(name, "lists", len(menus[name]), "max fresh", max(map(int.bit_count, menus[name])),
              "mean fresh", F(costs[name], total), "worst", F(max(loss_at[name]), 2 * total))
    assert all(stats[k] for k in ("overlap", "aligned misses", "new site error"))
    assert [len(menus[k]) for k in names] == [1, 8, 50, 8, 7]
    assert max(loss_at["all"]) < max(loss_at["aligned"])


def tail(k, threshold):
    return F(sum(comb(k, i) * 3**i for i in range((k + threshold) // 2 + 1)), 4**k)


def full():
    """Worst-path and pointwise bounds, m=400, with all strong votes noisy."""
    B, n, t, g, h, H = 20, 10, 40, 79, 6, 19
    m, q, bits = 2 * n * B, 52, 89
    assert bits**2 * 20 <= m**2 < (bits + 1)**2 * 20
    # H2(1/3) = log2(3)-2/3.
    a = 103 * m - 60 * q
    assert 2**(a - 60) < 3**(60 * m) <= 2**a
    assert 2**q * comb(m, 128) >= (m + 1) * 2**m
    groups = n * (B - 1)
    count = sum(comb(groups, j) for j in range(H + 1))
    assert count <= 2**bits < count + comb(groups, H + 1)
    first = n * (2 * (B - 1) * t + B - 2 + 3 * g)
    print("report bits", q, "menu bits", (count - 1).bit_length(),
          "allowed", bits, "first", first, "cap", first + 2 * H * g)

    def union(z):
        return (B - 1) * tail(2 * t, z) + sum(
            4 * (B - 1 - j) * tail(2 * t + j, z) for j in range(1, B - 1))

    # More than H hit groups needs at least 10 pairs.
    strong = n * (2 * B + 1) * tail(g, 0)
    abort = n * union(0) + n * union(h) / (H // 2 + 1)
    residual = union(-h)
    error = F(128, m) + strong + abort + residual
    for name, x in (("strong", strong), ("abort", abort),
                    ("residual", residual), ("total", error)):
        print(name, "at most", -(-x * 10**9 // 1), "in 10^9")
    assert error + F(m, 1 << 20) < F(1, 3)


if __name__ == "__main__":
    root()
    power_set_check()
    small()
    full()
