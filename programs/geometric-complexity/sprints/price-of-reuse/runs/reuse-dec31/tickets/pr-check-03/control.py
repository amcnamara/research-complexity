"""Exact finite controls for the two path assertions. Standard library only.

n=18 gives two registers, but k in the statement is zero here. We try
widths 2 and 3 on explicit all-price simplex lifts outside the size cap.
Every lift row representing a word is indexed by the word itself.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product

D, M, T, N_BITS = 6, 6, 2, 18
LAM = N_BITS**9
LONG = 10**40
A = 0b000111
START = (A, A | 8, A | 16, A | 32)
END = (56, 48, 32, 8, 16)
MASKS = range(1 << D)
SAMPLE = [(x, -1) for x in MASKS if x.bit_count() <= 2]
SAMPLE += [(x, j) for x in MASKS if x.bit_count() <= 1 for j in range(M)]
N = len(SAMPLE)
assert N == 64


def leaf(h, mask):
    return (mask, A) if h == 0 else (A, mask)


def matched(v, x, j):
    return x, j, tuple((a & x).bit_count() for a in v)


def probe(h, b, j):
    # Earlier registers match the path, future registers are zero.
    return b, j, tuple((a & b).bit_count() if i < h else int(i == h)
                       for i, a in enumerate((A, A)))


# Old Q has two segments [0,LONG*p(word)] and contains the origin.
# Their lower bounds see huge losses on different stages.
OLD = [matched(leaf(h, END[0]), 1, -1) for h in range(T)]


@cache
def price(h, a, j, word):
    """Evaluate the actual cumulative price. The all-zero word wins."""
    x, y, registers = word
    w = 0
    for i, mask in enumerate(leaf(h, a)[:h+1]):
        z = (x & mask).bit_count() - registers[i]
        for p in range(M):
            f = z * (z + 1) // 2 - z * (p == y)
            assert f >= 0
            w = (11 + i + p) * w + f
            if (i, p) == (h, j):
                return w
        w = 23 * w + z*z
    raise AssertionError


@cache
def column(v):
    words = tuple(matched(v, x, j) for x, j in SAMPLE)
    # A segment endpoint is used only if all its register counts match.
    ends = tuple(u == matched(v, *u[:2]) for u in OLD)
    return ends, words


@cache
def raw(h, a, j, v):
    """N times the payments of Q_*=(1+lambda)Q + lambda*C_n."""
    ends, words = column(v)
    def gate(u):
        return price(h, a, j, u)

    # Zero upper multipliers. Other word coordinates have zero slack.
    out = {('old', i): N * (1 + LAM) * LONG * gate(u) * ends[i]
           for i, u in enumerate(OLD)}
    out.update({u: LAM * gate(u) for u in words})
    return out


@cache
def total(h, a, j, v):
    return sum(raw(h, a, j, v).values())


@cache
def gap(h, a, j, v, u):
    # One fixed positive simplex preimage has mass lambda/((1+lambda)N)
    # on every matched word and 1/(1+lambda) on the probe, adding overlaps.
    return total(h, a, j, v) + N * price(h, a, j, u)


@cache
def scalar(h, j, v, u):
    # N times one fixed scalar slack. Its bounds are zero below and all
    # 64 sibling gaps above. Set every scalar to its minimum upper bound.
    return min(gap(h, a, j, v, u) for a in MASKS)


def check_switch(h, j, a, v, b):
    # The common scalar has lower multiplier one at every sibling.
    start, end = leaf(h, a), leaf(h, v)
    assert not a & b and not v & 1 and (a & 1).bit_count() == 1
    for mask, hist, u in ((a, start, probe(h, b, j)), (v, end, probe(h, 1, j))):
        assert total(h, mask, j, hist) == 0
        assert gap(h, mask, j, hist, u) == scalar(h, j, hist, u) == N
        for i in range(h+1):
            for p in range(M if i < h else j):
                assert scalar(i, p, hist, u) == 0
    y = raw(h, a, j, end)
    assert sum(y.values()) == gap(h, a, j, end, probe(h, 1, j)) >= N
    return y


def order(j):
    # The two leading ends alternate, so the majority winner can change.
    return (END[1-j%2], A, END[j%2], START[1], END[2],
            START[2], END[3], START[3], END[4])


def robust(cols, g):
    """Check all g-row deletions on the union of nonzero coordinates.
    Removing fewer rows cannot destroy a surviving independent minor.
    """
    labels = sorted(set().union(*({l for l, v in y.items() if v} for y in cols)),
                    key=repr)
    assert len(labels) > g
    scaled = [{l: Fraction(y.get(l, 0), sum(y.values())) for l in labels}
              for y in cols]
    # A rank witness is a surviving nonzero entry or a 2-by-2 minor.
    assert 1 <= len(cols) <= 2
    tests = []
    for idx in combinations(range(len(labels)), len(cols)):
        if len(idx) == 1:
            good = scaled[0][labels[idx[0]]]
        else:
            a, b = (labels[i] for i in idx)
            u, v = scaled
            good = u[a]*v[b] - u[b]*v[a]
        if good:
            tests.append(sum(1 << i for i in idx))
    ntests = 0
    for erase in combinations(range(len(labels)), g):
        deleted = sum(1 << i for i in erase)
        assert any(deleted & w == 0 for w in tests)
        ntests += 1
    return ntests


def geometry():
    rows, controls, counts = [], [], Counter()
    for h, j in product(range(T), range(M)):
        # Same path data {5} (zero based) at every step, including groups.
        earlier_end = END[j % 2]
        labels = tuple(matched(leaf(h, earlier_end), 1 << i, -1) for i in range(3))
        pairs = list(zip(START, (earlier_end,) + END[2:]))
        right = -1
        for a, v in pairs:
            i, z = map(order(j).index, (a, v))
            assert right <= i < z
            right = z
            y = check_switch(h, j, a, v, 32 if a == A else 0)
            assert all(y[l] >= N for l in labels)
            if a == A:
                assert y['old', h] >= LONG
                rows.append((h, j, leaf(h, v), y))
                controls.append((leaf(h, v), probe(h, 1, j)))
            counts['intervals'] += 1
        for g in (2, 3):
            # Every one of the four demands is one and goes to the same g labels.
            share = Fraction(1, g)
            assert g*share == 1 and (len(pairs)*share)**256 > 2**D
            counts['marked edges'] += g

    for h, j, v, y in rows:
        for r, p, w, t in rows:
            # Keep the old losses and include all off-diagonal entries.
            z = raw(h, A, j, w)
            assert sum(z.values()) == total(h, A, j, w)
            if h < r:
                assert not any(z.values())
                assert not any(t.get(l, 0) and b for l, b in y.items())
            counts['negative crosses'] += 1
        for w, u in controls:
            assert scalar(h, j, w, u) <= gap(h, A, j, w, u)
            counts['positive crosses'] += 1

    for h, g in product(range(T), (2, 3)):
        for lo in range(0, M, g):
            winner = Counter(END[j % 2] for j in range(lo, lo + g)).most_common(1)[0][0]
            v = leaf(h, winner)
            js = [j for j in range(lo, lo + g) if order(j).index(A) < order(j).index(winner)]
            assert len(js) == (g+1)//2
            ys = [check_switch(h, j, A, winner, 32) for j in js]
            counts['groups'] += 1
            counts[f'deletions of {g}'] += robust(ys, g)
            for j, y in zip(js, ys):
                for p in range(j, M):
                    for i in range(D):
                        # Common columns. Earlier steps vanish under later tests.
                        z = int(bool(A & (1 << i))) - int(bool(winner & (1 << i)))
                        x0 = matched(v, 1 << i, -1)
                        xp = matched(v, 1 << i, p)
                        assert y[x0] - y[xp] == (j == p)*LAM*z
                        counts['two-component tests'] += 1
    print('geometry', dict(counts))


def interval_systems():
    """Check all half-open interval families on five ordered masks.
    Every label gets fewer cuts than the target packing size if it is poor.
    """
    pairs = sorted(combinations(range(5), 2), key=lambda ab: ab[1])
    for code in range(1 << len(pairs)):
        family = [e for i, e in enumerate(pairs) if code >> i & 1]
        cuts, chosen = [], []
        for a, v in family:
            if not cuts or a > cuts[-1]:
                chosen.append((a, v))
                cuts.append(v - 1)
        assert all(v <= b for (_, v), (b, _) in zip(chosen, chosen[1:]))
        assert all(any(a <= z < v for z in cuts) for a, v in family)
        assert len(chosen) == len(cuts)
    print('interval systems', 1 << len(pairs))


def compare_orders():
    """Actual directed comparisons on all subsets of nine disjoint cells."""
    masks = range(4)
    family = [(a, b) for a, b in product(masks, repeat=2) if not a & b]
    orders = [(0, 1, 2, 3), (2, 3, 0, 1), (3, 1, 2, 0), (1, 0, 3, 2)]
    checks = 0
    for r, h in product((1, 3, 4), (0, 1)):
        def forward(a, v):
            return a == v or 2*sum(o.index(a) < o.index(v) for o in orders[:r]) >= r

        def exc(a, v):
            return h and (a ^ v) == 1

        for code in range(1 << len(family)):
            cells = [e for i, e in enumerate(family) if code >> i & 1]
            bad = {a: set() for a in masks}
            for a, b in cells:
                if not any(forward(a, v) and not exc(a, v) and (a & c).bit_count() == 1
                           for v, c in cells):
                    bad[a].add(b)
            charged = overlap = 0
            for v in masks:
                safe = [a for a in masks if forward(a, v) and not exc(a, v)]
                assert all((a & c).bit_count() != 1 for a in safe if bad[a] for c in bad[v])
                q = sum(len(bad[a] & bad[v]) for a in safe)
                assert q <= len(masks)
                charged += q + len(masks)*h
                overlap += sum(len(bad[a] & bad[v]) for a in masks)
            assert sum(map(len, bad.values()))**2 <= len(masks)*overlap
            assert overlap <= 2*charged <= 2*(1+h)*len(masks)**2
            checks += 1
    print('failed-cell counts', checks)


if __name__ == '__main__':
    geometry()
    interval_systems()
    compare_orders()
