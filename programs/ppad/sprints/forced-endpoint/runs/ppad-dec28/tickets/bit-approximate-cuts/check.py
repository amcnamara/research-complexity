"""Exact finite checks of the two-cut comparison on fixed synthetic labels."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt


def bits(n):
    return product(range(2), repeat=n)


def rank(matrix):
    """Rank of a small rational matrix given as (row, column) -> entry."""
    columns, pivots = {}, {}
    for (i, j), a in matrix.items():
        if a:
            columns.setdefault(j, {})[i] = F(a)
    for column in columns.values():
        while column:
            i = min(column)
            scale = column[i]
            if i not in pivots:
                pivots[i] = {k: b / scale for k, b in column.items()}
                break
            for k, b in pivots[i].items():
                value = column.get(k, 0) - scale * b
                if value:
                    column[k] = value
                else:
                    column.pop(k, None)
    return len(pivots)


def check_overlap():
    # Include rank zero, zero columns and negative diagonal entries.
    # Use a cap small enough to truncate some diagonal magnitudes.
    cells = list(product(range(3), repeat=2))
    for entries in product((-1, 0, 1), repeat=9):
        m = dict(zip(cells, entries))
        r = rank(m)
        masses = [sum(abs(m[i, j]) for i in range(3)) for j in range(3)]
        assert sum(F(abs(m[j, j]), s) for j, s in enumerate(masses) if s) <= r
        for u in (F(2, 3), F(1)):
            t = sum(min(u, abs(m[j, j])) for j in range(3))
            assert t*t <= u * r * sum(masses)
    print("signed matrices", 3**9)


# Full bit order a, z, f, g, d, enables, phase, colour.
def groups(n, edges, d, t):
    l = len(edges)
    out = [[i] for i in range(n)]
    for j, e in enumerate(edges):
        v = e[d[j]]
        out[v].append(n+j)
        if t:
            out[v].append(n+(1+d[j])*l+j)
    return out


def pair_classes(parts, cuts):
    # Reverse the second cut if there are more opposing pairs.
    def side(i):
        return tuple(int(i in cut) for cut in cuts)

    classes = [[], [], [], []]
    for group in parts:
        split = tuple(len({side(v)[j] for v in group}) == 2 for j in range(2))
        if not any(split):
            continue
        a, b = next((a, b) for a, b in combinations(group, 2)
                    if tuple(x != y for x, y in zip(side(a), side(b))) == split)
        if all(split):
            label = 2 if side(a)[0] == side(a)[1] else 3
        else:
            label = int(split[1])
        if not side(a)[int(label == 1)]:
            a, b = b, a
        classes[label].append((a, b))
    if len(classes[3]) > len(classes[2]):
        classes[2], classes[3] = classes[3], classes[2]
        classes[1] = [(b, a) for a, b in classes[1]]
    return classes


def imbalance(pairs, cut):
    return abs(sum((a in cut) - (b in cut) for a, b in pairs))


def count_hits(n, edges, d, cut, matching):
    assert len({v for j in matching for v in edges[j]}) == 2*len(matching)
    assert all(sum(v in cut for v in edges[j]) == 1 for j in matching)
    return sum((n+j in cut) != (edges[j][d[j]] in cut) for j in matching)


def check_pairs():
    # Three-centre path. For each phase and selector consider all placements
    # of all nonconstant coordinates on balanced cuts, up to side exchange.
    path = ((0, 1), (1, 2))
    cases = budgets = 0
    for t, d in product(range(2), bits(2)):
        parts = groups(3, path, d, t)
        copies = [v for group in parts for v in group[1:]]
        cuts = [{0} | {v for v, b in zip([1, 2] + copies, x) if b}
                for x in bits(2 + len(copies)) if x[:2] != (1, 1)]
        for pair in product(cuts, repeat=2):
            h = [sum(0 < len(cut.intersection(p)) < len(p) for p in parts)
                 for cut in pair]
            for cut, count in zip(pair, h):
                for j, edge in enumerate(path):
                    if len(cut.intersection(edge)) == 1:
                        assert count_hits(3, path, d, cut, (j,)) <= count
            a, b, agree, conflict = pair_classes(parts, pair)
            keep = a + b + agree
            assert all(imbalance(keep, cut) >= (count+1)//2
                       for cut, count in zip(pair, h))
            for i in range(min(h)+1):
                for j in range(min(h)-i+1):
                    x = max(0, i-len(a)-len(agree))
                    z = max(0, j-len(b)-len(agree))
                    assert x+z <= len(conflict)
                    pairs = keep + conflict[:x] + [(v, u) for u, v in conflict[x:x+z]]
                    assert imbalance(pairs, pair[0]) >= i
                    assert imbalance(pairs, pair[1]) >= j
                    assert len({v for p in pairs for v in p}) == 2*len(pairs)
                    budgets += 1
            cases += 1
    print("ordered cut pairs across path strata", cases, "integer budgets", budgets)


cycle = ((0, 1), (1, 2), (2, 3), (0, 3))
cuts4 = ({0, 1, 4, 5, 9}, {0, 2, 4, 6, 12, 11})
matchings = ((1, 3), (0, 2))
zero = (0,) * 4
one = (1,) * 4


def endpoints(colour, source):
    X = {(0,) * 24 + (1, colour)}
    if source:
        X.add((0,) * 26)
    for a, d, t in product(bits(4), bits(4), range(2)):
        z = tuple(a[e[b]] for e, b in zip(cycle, d))
        f = tuple(t * (1-b) * v for v, b in zip(z, d))
        g = tuple(t * b * v for v, b in zip(z, d))
        X.add(a + z + f + g + d + one + (t, colour))
    assert len(X) == 513 + source
    return {w: F(1, len(X)) for w in X}


def old_slice(w):
    return (w[20:24] == one and w[24] == 0 and w[8:16] == zero + zero
            and w[7] == 0 and w[16:19] == (0, 0, 0) and w[1:3] == (0, 0))


def conditioned(law, remove):
    keep = [w for w in law if not remove(w)]
    return {w: F(1, len(keep)) for w in keep}


def stratum(w, colour):
    return (w[24], w[16:20]) if w[20:24] == one and w[25] == colour else None


def restrict(w, y, pairs):
    if y is None:
        return (), ()
    return tuple(w[i] for i, _ in pairs), tuple(w[j] for _, j in pairs)


def flatten(m, cut):
    return {(tuple(w[i] for i in sorted(cut)),
             tuple(b for i, b in enumerate(w) if i not in cut)): c for w, c in m.items()}


def tv(U, Q):
    return sum(abs(U.get(w, 0)-Q.get(w, 0)) for w in U.keys() | Q.keys()) / 2


def check_laws():
    cases = empty = leaked = 0
    for colour, source in bits(2):
        U = endpoints(colour, source)
        alpha = F(512, len(U))
        erased = conditioned(U, old_slice)
        dropped = conditioned(U, lambda w: w[20:24] == one and w[16:20] == zero)
        spike = zero + (0, 0, 0, 1) + zero*3 + one + (0, colour)
        assert spike not in U
        noisy = {w: p*F(9, 10) for w, p in U.items()} | {spike: F(1, 10)}
        assert tv(U, erased) == alpha/128 and not any(map(old_slice, erased))
        assert tv(U, dropped) == alpha/16 and tv(U, noisy) == F(1, 10)
        for Q in (U, erased, dropped, noisy):
            assert sum(Q.values()) == 1 and min(Q.values()) >= 0
            # Opposite terms on an illegal label, including one discarded stratum.
            M = [{spike: -F(2**120)}, Q | {spike: Q.get(spike, 0)+2**120}]
            r = [rank(flatten(m, cut)) for m, cut in zip(M, cuts4)]
            assert r[0] == 1
            pieces = {y: [] for y in [None, *product(range(2), bits(4))]}
            for w in U.keys() | Q.keys() | M[0].keys():
                assert sum(m.get(w, 0) for m in M) == Q.get(w, 0)
                pieces[stratum(w, colour)].append(w)
            overlap = price = 0
            for y, labels in pieces.items():
                keep = []
                if y is not None:
                    t, d = y
                    a, b, agree, _ = pair_classes(groups(4, cycle, d, t), cuts4)
                    keep = a + b + agree
                    for cut, matching in zip(cuts4, matchings):
                        H = count_hits(4, cycle, d, cut, matching)
                        assert imbalance(keep, cut) >= (H+1)//2
                A, B, first, second = (Counter() for _ in range(4))
                for w in labels:
                    xy = restrict(w, y, keep)
                    for image, table in zip((A, B, first, second), (U, Q, *M)):
                        image[xy] += table.get(w, 0)
                p, m = sum(A.values()), sum(B.values())
                u, size = p / 2**len(keep), 2**len(keep)
                assert A == Counter({(x, x): u for x in bits(len(keep))})
                assert all(first[cell]+second[cell] == B[cell] for cell in B)
                T = sum(min(A[cell], B[cell]) for cell in A)
                assert T*T <= m * u * rank(B)
                assert T*T <= m * p
                empty += int(m == 0)
                leaked += int(any(i != j and w > 0 for (i, j), w in B.items()))
                overlap += T
                if y is None:
                    price += p
                else:
                    loss = [2**(len(keep)-imbalance(keep, cut)) for cut in cuts4]
                    costs = [a*b for a, b in zip(loss, r)]
                    assert rank(first) <= costs[0] and rank(second) <= costs[1]
                    assert rank(B) <= sum(costs)
                    price += p * min(1, F(sum(costs), size))
            assert (1-tv(U, Q))**2 <= overlap**2 <= price
            assert price <= (1-alpha) + alpha*psi(2)*sum(r)
            cases += 1
    assert empty and leaked
    print("four-cycle laws", cases, "empty bins", empty, "off-diagonal leaks", leaked)


def check_cap():
    # Actual mixed words under the two constant offsets U+C and -C.
    U = endpoints(1, False)
    u = F(1, len(U))
    bins = {y: [] for y in product(range(2), bits(4))}
    for w in U:
        y = stratum(w, 1)
        if y is not None:
            bins[y].append(w)
    counts = []
    for j, cut in enumerate(cuts4):
        charge = 0
        for (t, d), labels in bins.items():
            mixed = {tuple(x[i] if i in cut else y[i] for i in range(26))
                     for x, y in product(labels, repeat=2)}
            illegal = mixed - U.keys()
            h = sum(0 < len(cut.intersection(p)) < len(p)
                    for p in groups(4, cycle, d, t))
            assert len(illegal) == 16 * (2**h-1)
            for w in illegal:
                terms = (U.get(w, 0)+2**120, -2**120)
                assert sum(terms) == 0
                charge += u * min(1, (terms[j]/u)**2)
        assert charge >= 512*u * (F(3, 2)**2-1)
        counts.append(int(charge/u))
    print("saturated hybrid counts by cut", counts)


def psi(s):
    return sum(F(comb(s, h), 2**(s+(h+1)//2)) for h in range(s+1))


def check_bins():
    previous = [F(1), F(3, 4)]
    for s in range(2, 257):
        v = psi(s)
        assert v == previous[-1] - previous[-2]/8
        previous.append(v)
        # Perfectly complementary hit counts on a common crossing matching.
        threshold = max(0, (s - isqrt(8*s) + 1)//2)
        # Largest permitted integer for the union bound in (10).
        g = tail = 0
        while 8 * (tail + comb(s, g)) <= 2**s:
            tail += comb(s, g)
            g += 1
        bad = sum(comb(s, h) for h in range(s+1) if min(h, s-h) < g)
        assert g >= threshold and bad == 2*tail and 4*bad <= 2**s
        if s == 8:
            tails = sum(comb(s, h) for h in range(9) if min(h, 8-h) <= 1)
            assert tails == 18 and F(tails, 256) < F(1, 10)
    print("selector moments and tails through", len(previous)-1)


if __name__ == "__main__":
    check_overlap()
    check_pairs()
    check_laws()
    check_cap()
    check_bins()
