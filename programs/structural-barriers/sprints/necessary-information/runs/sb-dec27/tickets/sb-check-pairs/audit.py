"""Finite checks of pair restrictions and the planted comparison. Standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def bit(x, j):
    return (x >> j) & 1


def support(x):
    return (j for j in range(x.bit_length()) if bit(x, j))


def pairs(n, a):
    return sum(1 << (n*i + j) for i in support(a) for j in support(a) if i != j)


# Two slots with m bits each, one scalar per output label. A row is the
# coefficient vector of a binary linear form. Canonical representatives
# eliminate the loop at (0, 0) in the specified slot by the normal.
def normal(n, g, u):
    m = n*n
    return ((1 << m) - 1 - pairs(n, g)) << (m*u)


def restrict(row, m, u, a):
    assert bit(a, u*m)
    return row ^ (bit(row, u*m) * a)


def parity(row, m, j):
    return bit(row, j) ^ bit(row, j + m)


def simultaneous():
    # Exhaust every diagonal in the six changed rows on a fixed residual.
    n, s = 5, 0b00111
    m = n*n
    labels = list(support(pairs(n, s)))
    assert len(labels) == 6
    options = [g for g in range(1 << n) if (g & s).bit_count() == 1]
    base = tuple(sum(1 << i for i in range(2*m) if i % m != j and
                     (7*i + 3*j) % 11 < 5) for j in labels)
    full = (1 << len(labels)) - 1
    records = joint = repeated = 0
    for g, h in product(options, repeat=2):
        a, b = normal(n, g, 0), normal(n, h, 1)
        assert all(bit(a, j) and bit(b, j+m) for j in labels)
        assert restrict(a, m, 0, a) == restrict(b, m, 1, b) == 0
        seen = set()
        by_slot = [{}, {}]
        stats = {0: Counter(), full: Counter()}
        for x, y in product(range(full+1), repeat=2):
            rows = tuple(c ^ (bit(x, r)*a) ^ (bit(y, r)*b) for r, c in enumerate(base))
            assert rows not in seen
            seen.add(rows)
            flags = sum(parity(row, m, j) << r for r, (j, row) in enumerate(zip(labels, rows)))
            assert flags == x ^ y
            views = []
            for u, mask, key in [(0, a, y), (1, b, x)]:
                view = tuple(restrict(row, m, u, mask) for row in rows)
                assert by_slot[u].setdefault(key, view) == view
                views.append(view)
            # Two tests read the other slot's diagonal of the first row.
            # The message predicts the bit at slot 1 and its complement at slot 0.
            if flags in stats:
                y0 = bit(views[0][0], labels[0]+m)
                x0 = bit(views[1][0], labels[0])
                scores = [(msg == y0) + (msg != x0) for msg in range(2)]
                for msg in range(2):
                    stats[flags][msg] += scores[msg]
                stats[flags]["best"] += max(scores)
            records += 1
        for views in by_slot:
            assert len(views) == len(set(views.values())) == full+1
        for flags, counts in stats.items():
            assert counts[0] == counts[1] == full+1
            assert Q(counts["best"], 2*(full+1)) == (1 if flags else Q(1, 2))
        # A nonzero row invisible on the first hyperplane must be its
        # normal. A second restriction at the SAME slot may reveal it.
        second = normal(n, h, 0)
        assert (restrict(a, m, 0, second) == 0) == (a == second)
        joint += a != second
        repeated += a == second
    print("Two-slot arrays, same-slot injective pairs, same normals", records, joint, repeated)
    print("Parity control, fixed messages 1/2 on both laws, optimal real 1, reference 1/2")


def false_proposals():
    # Forge an all-clear reading with a single nonzero output direction.
    n = 4
    m = n*n
    cases = Counter()
    for s, g, u in product(range(1 << n), range(1 << n), range(2)):
        hits = (s & g).bit_count()
        if not hits:
            continue
        marked, requested = pairs(n, s), pairs(n, g)
        a = normal(n, g, u)
        common = marked & requested
        assert bool(common) == (hits > 1)
        # For one hit perturb an untested output using the other slot.
        # For several, flip every shared diagonal in slot zero at once.
        direction = common or 1
        form = common or (1 << ((1-u)*m))
        witness = form & -form
        assert not witness & a and (witness & form).bit_count() == 1
        original = [bit(marked, j) << j for j in range(m)]
        proposed = [row ^ (bit(direction, j)*form) for j, row in enumerate(original)]
        differences = {restrict(r ^ w, m, u, a) for r, w in zip(original, proposed)}
        assert differences - {0} == {restrict(form, m, u, a)} and restrict(form, m, u, a)
        assert all(parity(restrict(proposed[j], m, u, a), m, j) == 0
                   for j in support(requested))
        cases[min(hits, 2)] += 1
    escape = (1 - Q(1, 2)**3)**9
    assert escape < Q(1, 3)
    print("Rank-one false proposals, singleton, multiple, escape", cases[1], cases[2], escape)


def planted():
    # Two blocks, three positions per block. Check every one-bit message
    # function, including the constant ones, with exact likelihoods.
    b, s = 3, 2
    words = list(product(range(b), repeat=s))
    target = range(s)
    reports = range(2)
    keys = list(product(reports, words))
    top = gap = Q(0)
    counts = 0
    for code in range(1 << len(words)):
        hit, miss, posterior = Counter(), Counter(), Counter()
        for index, x in enumerate(words):
            msg = bit(code, index)
            for t in target:
                for r in range(b):
                    if r != x[1-t]:
                        posterior[t, msg, r, x[t]] += 1
            for y in words:
                same = [t for t in target if x[t] == y[t]]
                if len(same) == 1:
                    hit[same[0], msg, y] += 1
                if not same:
                    miss[msg, y] += 1
        total = len(words)*(b-1)**(s-1)
        assert sum(hit.values()) == s*total
        assert sum(miss.values()) == (b-1)*total
        tv = Q(0)
        for t, msg, r in product(target, reports, range(b)):
            mass = [posterior[t, msg, r, a] for a in range(b)]
            d = sum(mass)
            if not d:
                continue
            diff = 0
            for a in range(b):
                y = (a, r) if t == 0 else (r, a)
                assert hit[t, msg, y] == mass[a]
                assert miss[msg, y] == d-mass[a]
                diff += abs(Q(mass[a], d)-Q(d-mass[a], d*(b-1)))
            bias = sum(abs(Q(v, d)-Q(1, b)) for v in mass)/2
            assert diff/2 == Q(b, b-1)*bias
            tv += Q(d, s*total)*diff/2
            counts += 1
        best = Q(sum(max(hit[t, m, y] for t in target) for m, y in keys), s*total)
        assert 0 <= best-Q(1, s) <= tv
        top = max(top, best)
        gap = max(gap, tv)
    print("One-bit maps, positive backgrounds, best success, largest TV",
          1 << len(words), counts, top, gap)


def constants():
    # Natural logarithms obey 1/2 <= ln(2) <= 1, ln(1+x) <= x for x >= 0.
    b = 4096
    assert Q(2, b-1) < Q(1, 1024)
    assert (Q(1, 16) + Q(1, 1024))/2 == Q(65, 2048)
    assert Q(b, b-1)**2 * Q(65, 2048) < Q(3, 16)**2
    assert 2*Q(b, 2**21) == Q(1, 16)**2
    assert Q(1, 16) + Q(3, 16) == Q(1, 4)
    n = 1 << 21
    p, k = n >> 16, n*n
    assert Q(p, 2*k) < Q(1, 24)**2 and 2*n - 42 >= 5
    assert Q(1, 3)-Q(1, 24)-Q(1, 32) > Q(1, 4)
    print("Planted score below 1/4, transfer lower bound above 1/4 at integral budgets")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    simultaneous()
    false_proposals()
    planted()
    constants()
