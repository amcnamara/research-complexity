"""Exact finite checks for the rank-restricted price family. Run with python3 -B."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def signs(mask, n):
    return tuple(1 if mask >> i & 1 else -1 for i in range(n))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def vertices(rows, n):
    """Cube section by up to two independent integer rows, using exact pivots."""
    out = set()
    for piv in combinations(range(n), len(rows)):
        fixed = sorted(set(range(n))-set(piv))
        for rest in product((-1, 1), repeat=len(fixed)):
            v = [0]*n
            for i, z in zip(fixed, rest):
                v[i] = z
            if len(rows) == 1:
                i, = piv
                if rows[0][i] == 0:
                    continue
                v[i] = F(-dot(rows[0], v), rows[0][i])
            elif len(rows) == 2:
                i, j = piv
                r, s = rows
                det = r[i]*s[j]-r[j]*s[i]
                if not det:
                    continue
                a, b = -dot(r, v), -dot(s, v)
                v[i], v[j] = F(a*s[j]-b*r[j], det), F(b*r[i]-a*s[i], det)
            if max(map(abs, v)) <= 1:
                assert all(dot(row, v) == 0 for row in rows)
                out.add(tuple(v))
    return sorted(out)


def sections():
    n = 8
    big = [11**i for i in range(n)]
    slope = [(i*7) % 5-2 for i in range(n)]
    systems = [[], [[0]*6+[0, 1]], [big], [[1]*n],
               [big, slope], [big, [10**25*x+y for x, y in zip(big, slope)]]]
    assert len({dot(big, signs(x, n)) for x in range(1 << n)}) == 1 << n
    report = []
    for rows in systems:
        V = vertices(rows, n)
        tags = defaultdict(list)
        for x in range(1 << n):
            sig = signs(x, n)
            z = max(V, key=lambda v: dot(sig, v))
            loose = sum(abs(y) < 1 for y in z)
            B = sum(1 << i for i, y in enumerate(z) if y != sig[i])
            assert loose <= len(rows)
            assert 2*B.bit_count() <= 2*loose+n-dot(sig, z)
            tags[B, B & x].append((x, z))
        B, _ = key = max(tags, key=lambda key: len(tags[key]))
        family = tags[key]
        exact = []
        for mask in range(1 << n):
            if len({x & mask for x, _ in family}) != 1 << mask.bit_count():
                continue
            assert mask & B == 0
            for x, z in family:
                assert all(z[i] == signs(x, n)[i] for i in range(n) if mask >> i & 1)
            exact.append(mask)
        assert len(exact) >= len(family)
        assert any(mask & 15 and mask & 240 for mask in exact)
        if rows == [big]:
            assert 127 in exact  # despite injectivity on the original corners
        report.append((len(V), len(family), len(exact)))
        if rows == [big, slope]:
            unmixed = V
    assert V == unmixed
    return report


def reuse():
    """Each of three selectors has one special symbol and four subsets."""
    best = F(0)
    law = []
    for x in product(range(5), repeat=3):
        hits = sum(1 << (4*i+a) for i, a in enumerate(x) if a < 4)
        law.append((hits, 4**x.count(4)))
    assert sum(p for _, p in law) == 8**3
    for support in range(1 << 12):
        numerator = sum(p for hit, p in law if not hit & support)
        assert numerator == prod(8-((support >> (4*i)) & 15).bit_count() for i in range(3))
        cost = F(support.bit_count(), 4)*F(numerator, 8**3)
        assert cost <= 2
        best = max(best, cost)
    return best


def simultaneous():
    """Three overlapping selector blocks and one scalar mixing edges and totals.

    Work in units of 1/4096. Put P=1000 and delta=1/8. The observed scalar
    below, centered at unit weights using one selector price, is w dot z
    for a fixed z. The segment from zero to z has both ends optimal on the
    fiber. Its pairing rank is one since the independent corner values vary.
    """
    left, right = range(17), range(18)
    unit, step = 4096, 512
    assert (unit+step)*len(left)*len(right) < 1000*unit
    pairs = [(0, 1), (1, 2), (0, 2)]
    free = [(0, 0), (1, 1), (2, 2), (0, 2)]
    pivot = (2, 0)
    coef = dict(zip(free+[pivot], (1, 4, 16, 64, 256)))
    assert len({sum(a*s for a, s in zip(coef.values(), sig))
                for sig in product((-1, 1), repeat=5)}) == 32
    rows = []
    cuts, fibers = 0, 0
    for sig in product((-1, 1), repeat=len(free)):
        X = {e: unit for e in product(left, right)}
        for edge, sign in zip(free, sig):
            X[edge] += step*sign
        change = sum(coef[e]*(X[e]-unit) for e in free)
        assert change % coef[pivot] == 0
        X[pivot] -= change//coef[pivot]
        assert all(unit-step <= w <= unit+step and w % 2 == 0 for w in X.values())
        observation = sum(c*(X[e]-unit) for e, c in coef.items())
        assert observation == 0
        rows.append((sig, X))
        adjustments = []
        for i, block in enumerate(pairs):
            J = [j for j in right if j not in block]
            I = [a for a in left if a not in block]
            # With crossings paid outside, the center is linear in X.
            def center(a, j):
                if (a in block) == (j in block):
                    return X[a, j]//2
                return X[a, j] if a not in block else 0
            base = {(a, j): center(a, j) for a, j in X}
            choices = []
            for label in range(5):
                # The special symbol and ordinary empty subset are kept separate.
                A = {v for k, v in enumerate(block) if label >> k & 1}
                paid = dict(base)
                for a, j in product(block, block):
                    paid[a, j] = 0 if a in A else X[a, j]
                def totals():
                    return ({a: sum(paid[a, j]-base[a, j] for j in right) for a in left},
                            {j: sum(base[a, j]-paid[a, j] for a in left) for j in right})
                dl, dr = totals()
                # The observation pairs each active coordinate with a mirror.
                l, r = dict.fromkeys(I, 0), dict.fromkeys(J, 0)
                for k, a in enumerate(block):
                    l[3+k], r[3+k] = -dl[a], -dr[a]
                assert sum(l.values()) + sum(r.values()) == 0
                avg = F(sum(l.values()), len(I))
                for a, j in product(I, J):
                    paid[a, j] += (l[a]-avg)/len(J)-F(r[j], len(I))
                assert all(0 <= paid[e] <= X[e] for e in X)
                dl, dr = totals()
                assert all(dl[a] == l[a] for a in I) and all(dr[j] == r[j] for j in J)
                # Dense mixed measurement on both shores, all selectors and X.
                value = sum(7**(4*i+2*k)*(dl[a]+dl[3+k]+7*(dr[a]+dr[3+k]))
                            for k, a in enumerate(block))
                choices.append(value)
                for j in block:
                    for mask in range(4):
                        S = {v for k, v in enumerate(block) if mask >> k & 1}
                        T = set(block)-{j}
                        loss = sum(paid[a, b] for a in S for b in right)
                        loss += sum(X[a, b]-paid[a, b] for b in T for a in left)
                        loss -= sum(X[a, b] for a, b in product(S, T))
                        assert loss >= 0
                        if S == A:
                            assert loss == 0
                        if label == 4:
                            assert loss == sum(X[a, j] for a in S)
                        cuts += 1
            adjustments.append(choices)
        for deltas in product(*adjustments):
            assert observation + sum(deltas) == 0
            fibers += 1

    # Correlations on exactly free edges. In one column, the pivot
    # depends on a free edge in that very column. Fix exterior query bits.
    shifted = False
    responses = 0
    for block in pairs:
        for j in block:
            coords = [(a, free.index((a, j))) for a in block if (a, j) in free]
            outside = [a for a in block if (a, j) not in free]
            def corr(S, ix):
                return F(sum(sig[ix]*sum(X[a, j] for a in S) for sig, X in rows), len(rows))
            for mask in range(4):
                S = {v for k, v in enumerate(block) if mask >> k & 1}
                for a, ix in coords:
                    common = corr(S.intersection(outside), ix)
                    assert corr(S, ix) == common + step*(a in S)
                    shifted |= common != 0
                    responses += 1
    assert shifted
    return fibers, cuts, responses


if __name__ == "__main__":
    print("section vertices, largest class, shattered sets", sections())
    print("simultaneous choices, cuts, shifted responses", simultaneous())
    print("maximum support charge", reuse())
