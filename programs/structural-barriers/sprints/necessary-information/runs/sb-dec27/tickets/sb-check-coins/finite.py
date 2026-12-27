"""Exact finite checks for the public-coin table, with zero-based indices.

Run with Python 3 and assertions on. No external packages or random trials.
"""
from fractions import Fraction
from itertools import product


def bit(word, slot):
    return (word >> slot) & 1


def best_small(p, q):
    """Optimize uniform success for h = t = 2, b = 1.

    X and V are two-bit integers. At a fixed u the reader is a list of
    2**q prediction words. The SAME list must serve every supplier message.
    Only the observer can choose a report separately at each (m, u, V).
    """
    messages, reports = range(1 << p), range(1 << q)

    def at_position(a, u):
        best = -1
        for d in product(range(4), repeat=len(reports)):
            score, choices = 0, {}
            for m in messages:
                indices = [bit(x, u) for x in range(4) if a[x] == m]
                for v in range(4):
                    hits, w = max((sum(bit(d[w] ^ v, i) == 0 for i in indices), w)
                                  for w in reports)
                    score += hits
                    choices[m, v] = w
            if score > best:
                best, observer, reader = score, choices, d
        return best, observer, reader

    best = -1
    for a in product(messages, repeat=4):
        rows = [at_position(a, u) for u in range(2)]
        score = sum(row[0] for row in rows)
        if score > best:
            best, witness = score, (a, rows)
    return Fraction(best, 32), witness


def check_masks(optimum, witness):
    """Test the chosen maps on every legal input with every one of 32 seeds."""
    a, rows = witness
    for x, u, v in product(range(4), range(2), range(4)):
        i, hits = bit(x, u), 0
        for swap, flips, mask in product(range(2), range(4), range(4)):
            moved_x = sum(bit(x ^ flips, r) << (r ^ swap) for r in range(2))
            moved_u = u ^ swap
            # Only the observer uses v. Both downstream maps know u.
            flip = bit(flips, u)
            moved_v = mask ^ sum(bit(v, k) << (k ^ flip) for k in range(2))
            _, observer, reader = rows[moved_u]
            w = observer[a[moved_x], moved_v]
            answer = bit(reader[w] ^ mask, i ^ flip)
            hits += answer == bit(v, i)
        assert Fraction(hits, 32) == optimum


def sizes(h, b, p):
    t, ell = h * b, (h - 1).bit_length()
    m = t // 3 + 1
    k = min(ell, p // m)
    width = (h + (1 << k) - 1) >> k
    seeds = 1 << (3 * t * m - 1).bit_length()
    return t, m, k, width, seeds


def budgets(h, b):
    m, ell = h * b // 3 + 1, (h - 1).bit_length()
    return sorted({m * k + delta for k in range(ell + 2)
                   for delta in (-1, 0, 1) if m * k + delta >= 0})


def check_lengths():
    count = 0
    for h, b in product(range(2, 129), (1, 2, 3, 5, 11)):
        for p in budgets(h, b):
            t, m, k, width, seeds = sizes(h, b, p)
            assert 1 <= m <= t and m * k <= p
            assert 3 * m * (seeds // t) >= seeds
            # Compare with 9 max(1, h 2^(-3p/t)) in units of words.
            assert width <= 9 or (width ** t << (3 * p)) <= (9 * h) ** t
            if (1 << k) >= h:
                assert width == 1
            count += 1
    return count


def check_protocol(h, b, p):
    """Check all inputs by projecting X to the pair (message, legal index).

    Each V is independent of this projection. For an unselected row the
    observer sends zero and the fair guess wins exactly once in two trials.
    """
    t, m, k, width, seeds = sizes(h, b, p)
    residue_mask = (1 << k) - 1
    coverage = [0] * t
    cases = 0
    for shift in range(t):
        rows = [(shift + r) % t for r in range(m)]
        multiplicity = (seeds + t - 1 - shift) // t
        reachable = [set() for _ in rows]
        for x in product(range(h), repeat=t):
            first = sum((x[u] & residue_mask) << (r * k)
                        for r, u in enumerate(rows))
            assert 0 <= first < 1 << p
            for r, u in enumerate(rows):
                reachable[r].add((first, x[u]))
        for r, u in enumerate(rows):
            coverage[u] += multiplicity
            for first, i in reachable[r]:
                residue = (first >> (r * k)) & residue_mask
                for v in product(range(1 << b), repeat=h):
                    report = sum(v[a] << (b * slot) for slot, a in
                                 enumerate(range(residue, h, 1 << k)))
                    assert 0 <= report < 1 << (b * width)
                    for j in range(b):
                        # The reader uses only the report, i, j and public k.
                        assert bit(report, b * (i >> k) + j) == bit(v[i], j)
                        cases += 1
    assert sum(coverage) == m * seeds
    for covered in coverage:
        hits = 2 * covered + (seeds - covered)
        assert 3 * hits >= 2 * (2 * seeds)
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks")
    for q in (0, 1):
        for p in range(3):
            value, maps = best_small(p, q)
            check_masks(value, maps)
            assert value == (Fraction(6 + p, 8) if q else Fraction(1, 2))
            print(f"h=2 b=1 p={p} q={q} uniform optimum = pointwise optimum = {value}")
    print("length and coverage checks", check_lengths())
    for h, b in ((2, 1), (3, 1), (4, 1), (5, 1), (2, 2), (3, 2)):
        tests = budgets(h, b)
        cases = sum(check_protocol(h, b, p) for p in tests)
        print(f"h={h} b={b} budgets={len(tests)} selected bit cases={cases}")
