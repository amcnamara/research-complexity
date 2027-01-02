"""Test exact positive repair on a filtered design and changing fixed sets."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from probe import dot, inverse


def design(v, l, paired):
    # Add or subtract one copy on the cube choosing one of each adjacent pair.
    # The signed change annihilates all moments through l-1.
    def count(t):
        if paired and len({x//2 for x in t}) == l and max(t) < 2*l:
            return 1+(-1)**sum(t)
        return 1
    return {frozenset(t): count(t) for t in combinations(range(v), l) if count(t)}


def repair(v, l, hidden, paired):
    raw = design(v, l, paired)
    assert sum(raw.values()) == comb(v, l)
    for a in combinations(range(v), l-1):
        assert sum(w for mask, w in raw.items() if mask.issuperset(a)) == v-l+1
    left = sorted(set(range(v))-hidden)
    edges = list(combinations(left, 2))
    filtered = {t: w for t, w in raw.items() if t.isdisjoint(hidden)}
    base = comb(len(left), l)
    gram = [[0]*len(edges) for _ in edges]
    moments = [0]*len(edges)
    index = {t: [j for j, e in enumerate(edges) if t.issuperset(e)] for t in filtered}
    for t, mass in filtered.items():
        for i in index[t]:
            moments[i] += mass
            for j in index[t]:
                gram[i][j] += mass
    gram_inv = inverse(gram)
    assert paired and any(x != comb(len(left)-2, l-2) for x in moments)

    def corrected(eps):
        target = [Q(comb(len(left)-2, l-2)) for _ in edges]
        for e, sign in zip([(0, 1), (2, 3), (0, 2), (1, 3)], (1, 1, -1, -1)):
            target[edges.index(tuple(left[i] for i in e))] += eps*sign
        err = [x-y for x, y in zip(target, moments)]
        coeff = [dot(row, err) for row in gram_inv]
        rel = {t: 1+sum(coeff[j] for j in index[t]) for t in filtered}
        out = {t: rel[t]*w for t, w in filtered.items()}
        assert min(rel.values()) >= Q(1, 2) and max(rel.values()) <= Q(3, 2)
        assert sum(out.values()) == base
        for i, e in enumerate(edges):
            assert sum(m for t, m in out.items() if t.issuperset(e)) == target[i]
        return min(rel.values()), max(rel.values()), {t: w/base for t, w in out.items()}

    print("hidden", sorted(hidden), "kept", len(filtered), "of", base,
          "uncorrected max bias in counting units",
          max(abs(x-comb(len(left)-2, l-2)) for x in moments))
    return corrected


def moving():
    U = set(range(16, 22))
    slots = defaultdict(lambda: defaultdict(Q))
    totals = defaultdict(Q)
    index = list(combinations(range(22), 2))
    checks = 0
    for branch, h in enumerate([{0, 2, 4}, {1, 3, 5}]):
        correct = repair(14, 5, h, True)
        lo, hi, uniform = correct(Q())
        print("uniform weight ratios", lo, hi)
        included = 14+branch
        left = sorted(set(range(14))-h)
        for a, missing in enumerate(sorted(U)):
            fixed = (U-{missing}) | {included}
            bias = Q((-1)**a, 2**70)
            lo, hi, table = correct(bias)
            checks += 1
            for t, p in table.items():
                slots[included, t][frozenset(fixed | t)] += p/12
            # Compute moments independently in the full allowed pool.
            for e in index:
                if not set(e) <= fixed | set(left):
                    continue
                j = len(set(e)-fixed)
                totals[e] += Q(comb(5, j), comb(len(left), j))/12
            for e, sign in zip([(0, 1), (2, 3), (0, 2), (1, 3)], (1, 1, -1, -1)):
                totals[tuple(left[i] for i in e)] += sign*bias/(12*comb(len(left), 5))
    actual = defaultdict(Q)
    for (i, t), masks in slots.items():
        mass = sum(masks.values())
        for x in U | {i} | t:
            assert 6*sum(p for a, p in masks.items() if x in a) >= mass
        for a, p in masks.items():
            assert a <= U | {i} | t and len(a) == 11
            for e in combinations(sorted(a), 2):
                actual[e] += p
    assert all(actual[e] == totals[e] for e in index)
    print("tilted repairs, positive slots, pair equalities", checks, len(slots), len(index))


def parameters():
    # The large-sample theorem uses the design strength obtained without logs.
    for s in (100, 10**4, 10**7):
        v = 2*s**3+s
        h = 3*(s+2)-1
        upper, t = Q(h*s, v), 1
        mu = upper
        while 128*v**6*upper > 1:
            t += 1
            upper *= mu/t
        assert mu <= Q(1, 2)
        print("s, sufficient strength", s, t+4)


if __name__ == "__main__":
    moving()
    parameters()
