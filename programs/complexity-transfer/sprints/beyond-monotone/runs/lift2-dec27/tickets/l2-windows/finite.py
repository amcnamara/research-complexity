"""Finite exercises for bases.md and scores.md. Python 3.10+, assertions on."""

from fractions import Fraction
from itertools import product
from random import Random

from check import parity, selected, subsets_xor


def rank(columns):
    return len(subsets_xor(columns)).bit_length() - 1


def annihilates(f, space):
    return all(not parity(f & x) for x in space)


def three_dimensions():
    points = range(8)
    spaces = {frozenset(subsets_xor(selected(points, w))) for w in range(256)}
    assert len(spaces) == 16
    tested = 0
    for tau, space, forms in product(range(1, 8), spaces, spaces):
        # The nonzero combinations of the list are all nonzero elements of forms.
        if annihilates(tau, forms):
            continue
        if any(f and annihilates(f, space) for f in forms):
            continue
        modifiers = [v for v in points if not parity(v & tau)]
        failures = [v for v in modifiers
                    if any(f and annihilates(f ^ (v if parity(f & tau) else 0), space)
                           for f in forms)]
        if tau in space:
            assert failures == []
        else:
            # 2^(p-1-r) = |forms|/(2 |space|)
            assert len(failures) * 2 * len(space) == len(modifiers) * len(forms)
        tested += 1
    print(f"Modified lists: {tested} independent cases in dimension three.")


def guard_checks():
    n = 4
    count = 0
    for cols in product(range(8), repeat=n):
        supports = [subsets_xor(selected(cols, x)) for x in range(16)]
        relations = []
        for x in range(16):
            v = 0
            for col in selected(cols, x):
                v ^= col
            if v == 0:
                relations.append(x)
        R = rank(cols)
        assert len(relations) == 1 << (n - R)
        for x, space in enumerate(supports):
            r, w = len(space).bit_length() - 1, x.bit_count()
            dual_rank = len({rel & ~x for rel in relations}).bit_length() - 1
            assert n - R - dual_rank == w - r
            for a in range(1, n):
                for g in range(1, n - a + 1):
                    if not a <= w <= a + g:
                        continue
                    b = n - a - g
                    for p in range(1, min(R, a) + 1):
                        if p == a or R <= p + g:
                            guard = True
                        else:
                            threshold = n - R - (a - p) + 1
                            assert threshold <= b
                            guard = dual_rank < threshold
                            assert guard == (w - r >= a - p)
                        assert guard or p != min(r, a)
                        assert not guard or r <= p + g
                        count += 1
    print(f"Surplus guards: {count} branches over all binary 3 by 4 matrices.")


def row_trials():
    trials = 0
    for q in range(4):
        for excess in (0, 2, 3):
            # q = extra rows. Quotient dimension q on a basis,
            # q+g+1 on a preserved deficient top input.
            m = q + excess
            full = sum(rank(rows) == q for rows in product(range(1 << m), repeat=q))
            samples = 1 << (q * m)
            if excess == 0:
                assert Fraction(full, samples) > Fraction(9, 32)
            else:
                assert Fraction(samples - full, samples) <= Fraction(1, 1 << excess)
            trials += samples
    print(f"Row completions: {trials} quotient trials for gaps one and two.")


def directed_trees():
    # Two sources (0,1), their leaves (2..5), incoming leaves (6..9), sinks (10,11).
    # Outgoing leaf ij has index 2+2i+j. Incoming leaf ji has index 6+2j+i.
    m = 12
    U = [1 << i for i in range(m)]
    for i, j in product(range(2), repeat=2):
        left, right = 2 + 2 * i + j, 6 + 2 * j + i
        U[left] ^= 1 << i
        U[right] ^= 1 << left
        U[10 + j] ^= 1 << right
    assert max(x.bit_count() for x in U) == 3
    assert rank(U) == m
    count = 0
    for a, s, t in product(range(16), range(4), range(4)):
        small = [1 << i for i in range(2) if not s >> i & 1]
        small.extend(sum(((a >> (2 * i + j)) & 1) << i for i in range(2))
                     for j in range(2) if t >> j & 1)
        J = {2 + k for k in range(4) if a >> k & 1} | set(range(6, 10))
        large = [1 << i for i in range(m) if i not in J and not s >> i & 1]
        large.extend(U[i] for i in J)
        large.extend(U[10 + j] for j in range(2) if t >> j & 1)
        assert len(large) - m == len(small) - 2 == t.bit_count() - s.bit_count()
        left, right = subsets_xor(small), subsets_xor(large)
        assert len(right) == len(left) << (m - 2)
        for i in (0, 1):
            assert ((1 << i) in left) == ((1 << i) in right)
        count += 1
    print(f"Tree substitutions: {count} cases checked on the actual 24 columns.")


def flags(rng, m, k):
    # Tau has a one at the last coordinate. Cosets are consecutive intervals.
    N = 1 << (m - 1)
    assert 16 * k**3 < N
    D, E = set(range(N)), set(range(N, 2 * N))
    supports = []
    deleted = set()
    choices = []
    for _ in range(k):
        flag = [{0}]
        while len(flag[-1]) < 2 * N:
            v = rng.randrange(1, 2 * N)
            if v not in flag[-1]:
                flag.append(flag[-1] | {v ^ w for w in flag[-1]})
        supports.extend(flag)
        deleted |= max((z & E for z in flag if len(z & E) <= 4 * k), key=len)
        large = [z & D for z in flag if 4 * k < len(z & E) < N]
        if large:
            choices.append(min(large, key=len) - {0})

    if not choices:
        choices = [{1}]
    neg = E - deleted
    assert len(neg) >= N - 4 * k**2
    for z in supports:
        pu = sum(Fraction(len(z & q), len(q)) for q in choices) / len(choices)
        pv = Fraction(len(z & neg), len(neg))
        assert pu >= pv
    return len(supports), neg


def prefix_counts(columns, normal, high):
    available = [i for i, v in enumerate(columns) if not parity(normal & v)]
    chosen = set()
    span = {0}
    for i in available if high else reversed(available):
        if columns[i] not in span:
            chosen.add(i)
            span |= {x ^ columns[i] for x in span}
    assert len(chosen) == 5
    if high:
        chosen.add(min(set(available) - chosen))
    total = 0
    for j in range(len(columns)):
        total += j in chosen
        yield total


def score_checks():
    rng = Random(91203)
    events = expressions = 0
    for _ in range(32):
        for k in (1, 2, 3):
            events += flags(rng, 10, k)[0]
        # m=6, all columns except 0 and tau. Even a codimension-four affine
        # set has at least two columns after these two points are removed.
        count, neg = flags(rng, 6, 1)
        events += count
        columns = [i for i in range(1, 64) if i != 32]
        rng.shuffle(columns)
        pos_counts = [list(prefix_counts(columns, u, False)) for u in range(1, 32)]
        neg_counts = [list(prefix_counts(columns, v, True)) for v in neg]
        for ps, ns in zip(zip(*pos_counts), zip(*neg_counts)):
            assert max(ps) * len(ns) <= sum(ns)
            expressions += len(ps)
    print(f"Rank flags: {events} event comparisons and {expressions} raw prefix comparisons.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    three_dimensions()
    guard_checks()
    row_trials()
    directed_trees()
    score_checks()
