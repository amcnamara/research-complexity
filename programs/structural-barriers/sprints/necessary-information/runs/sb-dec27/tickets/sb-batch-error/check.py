"""Exact small cases for the simultaneous-success bound in proof.md.

Run with python3 -B check.py. A bit in a success mask indexes a word.
Rows, slots and coordinates are zero-based in this replay.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def ball(h, length):
    return sum(comb(h, i) for i in range(length))


def select(h, n, report, ok, lengths):
    """Audit (4) with unequal report classes and return maximizers.

    ok[t] is the set of words for which table t succeeds on every row.
    The two sampled tables use the same word. Weight each ordered pair
    in a report class C by 1/(2^h |C|).
    """
    total = 1 << h
    assert len(report) == len(ok) == total
    classes = defaultdict(list)
    for t, name in enumerate(report):
        classes[name].append(t)
    p = Q(sum(s.bit_count() for s in ok), total * n)
    joint = [Q(0)] * (h + 1)
    distances = [Q(0)] * (h + 1)
    best = [(0, 0, 0)] * (h + 1)
    for group in classes.values():
        pair_count, word_count = Counter(), Counter()
        for t, w in product(group, repeat=2):
            diff = t ^ w
            d = diff.bit_count()
            good = ok[t] & ok[w]
            score = good.bit_count()
            pair_count[d] += 1
            word_count[d] += score
            best[d] = max(best[d], (score, good, diff))
        for d, count in pair_count.items():
            distances[d] += Q(count, total * len(group))
            joint[d] += Q(word_count[d], total * len(group) * n)
    assert sum(distances) == 1
    assert p * p <= sum(joint) <= p
    witnesses = {}
    for length in lengths:
        cost = Q(len(classes) * ball(h, length), total)
        score, good, diff = max(best[length:])
        assert sum(distances[:length]) <= cost
        assert p * p - cost <= sum(joint[length:]) <= Q(score, n)
        assert not good or diff.bit_count() >= length
        witnesses[length] = (good, diff)
    return p, witnesses


def all_tiny():
    """Enumerate every binary report map modulo swapping its names."""
    tests = 0
    for h, n in ((2, 2), (3, 1)):
        total = 1 << h
        for labels in product(range(2), repeat=total - 1):
            report = (0,) + labels
            for ok in product(range(1 << n), repeat=total):
                select(h, n, report, ok, range(1, h + 1))
                tests += h
    assert tests == 102400
    # Uniform over report names would break the squared-success claim.
    p, _ = select(3, 1, [0] * 7 + [1], [1] * 7 + [0], [1])
    assert Q(1, 2) < p * p
    print(f"{tests} exhaustive distance tests, unequal-weight control passed")


def fano():
    slots = [{j, (j + 1) % 7, (j + 3) % 7} for j in range(7)]
    assert len(set(map(frozenset, slots))) == 7
    assert Counter(i for s in slots for i in s) == {i: 3 for i in range(7)}
    assert Counter(pair for s in slots for pair in combinations(sorted(s), 2)) == {
        pair: 1 for pair in combinations(range(7), 2)}
    return slots


def readers(h, cell, slot, selected, guesses):
    """The report is the projection onto publicly recoverable indices."""
    hits = [0] * h
    for k, x in enumerate(cell):
        for u in slot:
            hits[x[u]] |= 1 << k
    report, ok = [], []
    for t in range(1 << h):
        report.append(t & selected)
        wrong = (t ^ guesses) & ~selected
        success = (1 << len(cell)) - 1
        for i in range(h):
            if wrong >> i & 1:
                success &= ~hits[i]
        ok.append(success)
    return report, ok


def supports(h, words):
    return [{x.index(i) for x in words} for i in range(h)]


def refined_check(h, slots, cell, witnesses, length):
    """Check each flagged slot on the full refined cell and the volume bound."""
    refined = defaultdict(list)
    for k, x in enumerate(cell):
        flags = tuple(j for j, (good, _) in enumerate(witnesses) if good >> k & 1)
        refined[flags].append(x)
    old = supports(h, cell)
    flags_total = failed_old = 0
    for flags, words in refined.items():
        rows = supports(h, words)
        assert all(rows) and prod(map(len, rows)) >= len(words)
        misses = [sum(s.isdisjoint(a) for s in slots) for a in rows]
        # Regularity gives M(A) <= h - |A| <= h ln(h/|A|).
        assert all(m <= h - len(a) for m, a in zip(misses, rows))
        for j in flags:
            diff = witnesses[j][1]
            indices = [i for i in range(h) if diff >> i & 1]
            assert len(indices) >= length
            assert all(slots[j].isdisjoint(rows[i]) for i in indices)
            if any(slots[j] & old[i] for i in indices):
                failed_old += len(words)
        assert length * len(flags) <= sum(misses)
        flags_total += len(flags) * len(words)
    return flags_total, failed_old, [len(f) for f in refined.values()]

def protocol(informative):
    """Exhaust all words in the permutation test, slots and tables.

    One public bit rotates the low set and changes the tie breaking and
    guesses. Supplier bits say which entries are low (or all are zero).
    The observer chooses q indices by the fraction of addressed entries
    per index in each group. The reader knows the count from its own
    entries, hence can interpret all q bits without the private message.
    """
    slots = fano()
    h, q = len(slots), 3
    n = factorial(h)
    avg = Q(0)
    lengths = range(1, h + 1)
    flag_avg = Counter()
    for tape in range(2):
        low = {(tape + i) % h for i in range(h // 2)} if informative else set()
        cells = defaultdict(list)
        for x in permutations(range(h)):
            cells[tuple(i in low for i in x)].append(x)
        assert len(cells) <= 2**h
        alpha = Q(0)
        counts, failures = Counter(), Counter()
        sizes = defaultdict(list)
        for message, cell in cells.items():
            pairs = defaultdict(list)
            for j, slot in enumerate(slots):
                c = sum(message[u] for u in slot)
                assert all(c == sum(x[u] in low for u in slot) for x in cell)

                def rank(i):
                    value = c * (h - len(low)) if i in low else (len(slot) - c) * len(low)
                    return -value, (i - j - tape) % h

                chosen = sorted(range(h), key=rank)[:q]
                mask = sum(1 << i for i in chosen)
                report, ok = readers(h, cell, slot, mask, tape * (2**h - 1))
                assert len(set(report)) == 2**q
                p, best = select(h, len(cell), report, ok, lengths)
                alpha += p * Q(len(cell), n * h)
                for length in lengths:
                    pairs[length].append(best[length])
            for length in lengths:
                good, wrong, volumes = refined_check(h, slots, cell, pairs[length], length)
                counts[length] += good
                failures[length] += wrong
                sizes[length].extend(volumes)
        avg += alpha / 2
        for length in lengths:
            frac = Q(counts[length], h * n)
            assert alpha**2 - Q(ball(h, length), 2**(h-q)) <= frac
            flag_avg[length] += frac / 2
            parts = sizes[length]
            assert sum(parts) == n and len(parts) <= 4**h
            # Exponentiate (7) after cancelling the common h^h.
            assert len(parts)**n * prod(f**f for f in parts) >= n**n
        if not informative:
            assert 0 < failures[1] == counts[1]
            assert failures[2] > 0
        print(f"informative={informative}, tape={tape}, success={alpha}, "
              f"cells={len(cells)}, refined at L=2: {len(sizes[2])}, "
              f"old support failures={failures[2]}/{counts[2]}")
    for length in lengths:
        assert avg**2 - Q(ball(h, length), 2**(h-q)) <= flag_avg[length]
    return avg


def one_row():
    h, k = 7, 3
    samples = [set(s) for s in combinations(range(h), k)]
    marginal = Q(1, 2) + Q(k, 2*h)
    assert marginal >= Q(2, 3)
    for d in range(1, h + 1):
        for indices in combinations(range(h), d):
            p = sum(Q(1, 2**len(set(indices) - s)) for s in samples) / len(samples)
            assert p <= marginal**d
            if d == 1:
                assert p == marginal
            if d == 3:
                triple = p
                assert triple < Q(2, 3)
    print(f"k={k}, one fixed index {marginal}, all three indices {triple}")


def scale():
    """Symbolically take m=8192, s=n=2^(m^3), h>=n^8. No huge allocations."""
    m, k = 8192, 13
    assert 2**k == m and m**3 >= 2*m >= 64
    # z bounds 1/n and 1/sqrt(h), hence z^2 bounds 1/h.
    z = Q(1, 2**64)
    assert 1 - 2*z**5 > 2*(z**6 + z**4) and 3*z**4 < 1
    # 1/2 < ln 2 < 7/10 by e < 4 and a partial exponential sum.
    assert sum(Q(7, 10)**i / factorial(i) for i in range(5)) > 2
    beta = 4*z**4 + 3*z**5 + (1 + Q(7, 10)*(4 + z*z))/(m-1)
    assert Q(9, 2)*beta < Q(1, 256)
    # H_2(1/256) <= (8+2)/256 since -(1-x) ln(1-x) <= x.
    # The additive log_2(9/2) charge in (10) is less than 3.
    batch = 1 - Q(10, 256) - 3*z*z
    # Parent pair cap (9) using ln h <= sqrt(h), including both ceilings.
    assert 8*z < 1 and 2*z <= Q(1, 2**31)**2
    pair = Q(1, 2) + 4*z + Q(2*k+1, m) + Q(1, 2**31) + 2*z + 4*z*z
    assert batch > Q(9609, 10000) and pair < Q(5033, 10000)
    assert batch - pair > Q(4576, 10000)
    print("m=8192: batch/h > 0.9609, pair/h < 0.5033, gap/h > 0.4576")


if __name__ == "__main__":
    all_tiny()
    plain = protocol(False)
    grouped = protocol(True)
    assert grouped > plain
    one_row()
    scale()
