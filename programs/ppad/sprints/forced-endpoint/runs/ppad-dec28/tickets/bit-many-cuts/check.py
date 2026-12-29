"""Exact checks on finite sets of copy masks and a labelled triangle.

All labels are synthetic. Bit j in a mask means the first side of cut j.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb


def bits(n):
    return product((0, 1), repeat=n)


def bit(mask, j):
    return (mask >> j) & 1


def difference(a, b, q=3):
    return tuple(bit(a, j)-bit(b, j) for j in range(q))


def split_count(group, q=3):
    return tuple(int(len({bit(a, j) for a in group}) > 1) for j in range(q))


def total(rows, q=3):
    return tuple(map(sum, zip((0,)*q, *rows)))


def target(q, h):
    return (h+q-1)//(2*q-1)


def rank(table):
    # Rational column elimination on the sparse matrices of the triangle.
    cols, pivots = {}, {}
    for (i, j), v in table.items():
        if v:
            cols.setdefault(j, {})[i] = F(v)
    for col in cols.values():
        while col:
            i = min(col)
            a = col[i]
            if i not in pivots:
                pivots[i] = {k: v / a for k, v in col.items()}
                break
            for k, v in pivots[i].items():
                value = col.get(k, 0) - a*v
                if value:
                    col[k] = value
                else:
                    col.pop(k, None)
    return len(pivots)


def check_distance():
    # A test forbids a single integer value of a sum of three unary
    # functions on three-letter alphabets. Generate distinct zero sets.
    alphabet = range(3)
    points = tuple(product(alphabet, repeat=3))
    fields = set()
    for coefficients in ((1, 1, 1), (1, -1, 0), (1, 0, 1), (0, 1, -1),
                         (1, 0, 0), (0, 1, 0), (0, 0, 1)):
        vals = [sum(a*b for a, b in zip(coefficients, x)) for x in points]
        for b in set(vals):
            fields.add(frozenset(i for i, v in enumerate(vals) if b == v))
    # Bitsets of the points reachable with at most d changes to y,
    # restricted to the old and preferred letters in each position.
    near = {}
    for i, x in enumerate(points):
        for j, y in enumerate(points):
            positions = [(k, sum(a != b for a, b in zip(z, y)))
                         for k, z in enumerate(points)
                         if all(c in (a, b) for a, b, c in zip(x, y, z))]
            near[i, j] = [sum(1 << k for k, cost in positions if cost <= d)
                          for d in range(4)]
    count = 0
    sharp = set()
    for d in range(4):
        for tests in combinations(sorted(fields, key=sorted), d):
            legal = set(range(len(points))).difference(*tests)
            mask = sum(1 << i for i in legal)
            for i in legal:
                for j in range(len(points)):
                    moves = near[i, j]
                    assert moves[d] & mask
                    if d == 0 or not moves[d-1] & mask:
                        sharp.add(d)
                    count += 1
    assert sharp == set(range(4))
    print("restricted distance checks", count)


def directions(group):
    return frozenset(difference(a, b) for a, b in product(group, repeat=2))


def types3():
    # Retain only inclusion-minimal sets of possible contributions at a
    # given split mask. Discarding directions cannot help the lower bound.
    families = {}
    for k in range(1, 9):
        for group in combinations(range(8), k):
            families.setdefault(split_count(group), set()).add(directions(group))
    keep = []
    for mask, choices in families.items():
        if not any(mask):
            continue
        minimal = [x for x in choices if not any(y < x for y in choices)]
        assert all(any(y <= x for y in minimal) for x in choices)
        keep.extend((mask, x) for x in minimal)
    return keep


@lru_cache(maxsize=None)
def extreme_budgets(h):
    # Integer thresholds supplied by the three-cut fractional argument
    # with arbitrary weights. It suffices to test the maximal vectors.
    ok = set()
    for a in product(*(range(x+1) for x in h)):
        if sum(F(u, v) for u, v in zip(a, h) if v) <= 1:
            ok.add(a)
    return [t for t in ok if not any(tuple(x+int(i == j) for i, x in enumerate(t))
                                     in ok for j in range(3))]


def check_three():
    reduced = types3()
    cases = budgets = 0
    for k in range(1, 6):
        for groups in combinations_with_replacement(reduced, k):
            h = total([g[0] for g in groups])
            possible = {(0, 0, 0)}
            for _, options in groups:
                possible = {(x+a, y+b, z+c) for x, y, z in possible for a, b, c in options}
            abs_values = {(abs(x), abs(y), abs(z)) for x, y, z in possible}
            goals = [tuple(target(3, x) for x in h)] + extreme_budgets(h)
            for a, b, c in goals:
                assert any(x >= a and y >= b and z >= c for x, y, z in abs_values)
            cases += 1
            budgets += len(goals)
    print("three cuts, minimal types", len(reduced), "multisets", cases, "budgets", budgets)


def check_repair_sequence():
    # Deterministic sets of masks with different numbers of splits per cut.
    trials = changed = skipped = 0
    for q in range(3, 8):
        for seed in range(6):
            groups = []
            for i in range(3*q+1):
                m = (i*i + 3*seed + 2*i*seed) % 2**q
                mask = sum(1 << j for j in range(q) if (j+i*3+seed) % (q+2) > j//2)
                if seed == 0:
                    mask &= 2**(q-1)-1
                groups.append((m, m ^ mask, m ^ (mask & 85)))
            h = total([split_count(g, q) for g in groups], q)
            t = [target(q, a) for a in h]
            old = [g[0] for g in groups for _ in range(2)]
            needed = []
            for j in sorted(range(q), key=t.__getitem__):
                if not t[j]:
                    skipped += 1
                    continue
                budget = sum(2*t[k]-1 for k in needed)
                assert budget + t[j] <= h[j]
                ideal = []
                for g in groups:
                    order = sorted(g, key=lambda a: bit(a, j))
                    ideal.extend([order[-1], order[0]])
                def bias(u, k):
                    return sum(bit(a, k)-bit(b, k) for a, b in zip(u[::2], u[1::2]))
                assert bias(ideal, j) == h[j]
                diff = [i for i, (a, b) in enumerate(zip(old, ideal)) if a != b]

                def repairs():
                    for d in range(budget+1):
                        for take in combinations(diff, d):
                            u = ideal.copy()
                            for i in take:
                                u[i] = old[i]
                            if all(abs(bias(u, k)) >= t[k] for k in needed):
                                yield u, d
                old, cost = next(repairs())
                assert bias(old, j) >= h[j]-cost
                changed += int(cost > 0)
                needed.append(j)
                trials += 1
            assert all(abs(bias(old, k)) >= t[k] for k in range(q))
    assert changed and skipped
    print("slot repairs through seven cuts", trials, "nontrivial", changed, "skipped", skipped)


def check_rotation():
    # A batch of two groups with complementary masks can give net oriented
    # count anywhere from -2 to 2. Enumerate these counts for every batch.
    for q in range(3, 8):
        best = 0
        for net in product(range(-2, 3), repeat=q):
            bias = [sum(net[j:])-sum(net[:j]) for j in range(q)]
            best = max(best, min(map(abs, bias)))
        assert best == 2
    print("rotating batches, best common bias", best, "for 3 to 7 cuts")


def check_moments():
    # Integer form of z^(q-1) / 2^T <= z^h for z^(2q-1) = 1/2.
    for q in range(1, 33):
        a = 2*q-1
        for h in range(513):
            t = target(q, h)
            assert t + (q-1)*max(0, 2*t-1) <= h <= q-1 + a*t
        for s in (1, 2, 3, 8, 16, 64, 127, 256):
            price = sum(F(comb(s, h), 2**(s+target(q, h))) for h in range(s+1))
            assert price**a <= 2**(q-1)*F(3, 4)**s
    print("rounded thresholds through 32 cuts and 512 hits")



# Triangle, in block order a, z, f, g, d, enables, phase, colour.
edges = ((0, 1), (1, 2), (2, 0))
centres = (0, 3, 5)
third = (5, 0, 3)
masks = centres + third*4 + centres + (0, 0)
zero = (0, 0, 0)
one = (1, 1, 1)


def check_no_opposites():
    # K12: four centres of each mask. Use only the three fixed matchings
    # linking equal indices across two different classes.
    links = [(4*i+a, 4*j+a, 3-i-j) for i, j in edges for a in range(4)]
    count = 0
    for d in bits(len(links)):
        groups = [{i//4} for i in range(12)]
        for e, z in zip(links, d):
            groups[e[z]].add(e[2])
        pairs = {(i, j): {v for v, g in enumerate(groups) if i in g and j in g}
                 for i, j in product(range(3), repeat=2) if i != j}
        for centre in range(3):
            a, b = (centre+1) % 3, (centre+2) % 3
            first, second = pairs[centre, a], pairs[centre, b]
            assert len(first | second) >= 4
            if min(len(first), len(second)) >= 2:
                take = sorted(first, key=lambda g: g in second)[:2]
                other = sorted(second - set(take))[:2]
                assert len(take + other) == len(set(take + other)) == 4
                D = total([difference(centres[centre], centres[a]) for _ in take] +
                          [difference(centres[centre], centres[b]) for _ in other])
                assert sorted(map(abs, D)) == [2, 2, 4]
                count += 1
                break
    assert count == 4096
    assert F(3, 4) < F(629, 800)
    print("twelve-centre matching settings", count)


def law(b, source):
    labels = {zero*6 + (1, b)}
    if source:
        labels.add((0,)*20)
    for a, d, t in product(bits(3), bits(3), range(2)):
        z = tuple(a[e[h]] for e, h in zip(edges, d))
        f = tuple(t*(1-h)*v for h, v in zip(d, z))
        g = tuple(t*h*v for h, v in zip(d, z))
        labels.add(a + z + f + g + d + one + (t, b))
    assert len(labels) == 129+source
    return {w: F(1, len(labels)) for w in labels}


def projection(t, d):
    groups = [[v] for v in range(3)]
    for e, (edge, h) in enumerate(zip(edges, d)):
        a = edge[h]
        groups[a].append(3+e)
        if t:
            groups[a].append(6+3*h+e)
    h = total([split_count([masks[i] for i in group]) for group in groups])
    assert min(h) >= 1
    assert all(masks[i] ^ masks[j] != 7 for group in groups for i, j in combinations(group, 2))
    # Directly enumerate all pair projections with omission.
    def options(group):
        return [None] + [(a, b) for a, b in product(group, repeat=2) if a != b]
    best = None
    for choice in product(*(options(group) for group in groups)):
        keep = tuple(p for p in choice if p)
        D = tuple(map(abs, total([difference(masks[a], masks[b]) for a, b in keep])))
        if best is None or min(D) > min(best[1]):
            best = (keep, D)
    assert min(best[1]) == 1
    return best


def restrict(U, keep):
    retained = [w for w in U if keep(w)]
    return {w: F(1, len(retained)) for w in retained}


def tv(U, Q):
    return sum(abs(U.get(w, 0)-Q.get(w, 0)) for w in U.keys() | Q.keys()) / 2


def cut_rank(table, j):
    matrix = {}
    for w, v in table.items():
        row = tuple(x for x, m in zip(w, masks) if bit(m, j))
        col = tuple(x for x, m in zip(w, masks) if not bit(m, j))
        matrix[row, col] = v
    return rank(matrix)


def pattern(w, colour):
    if w[15:18] == one and w[-1] == colour:
        return w[-2], w[12:15]
    return None


def check_triangle():
    patterns = {y: projection(*y) for y in product(range(2), bits(3))}
    patterns[None] = ((), (0, 0, 0))
    count = empty = 0
    ranks = set()
    for b, src in bits(2):
        U = law(b, src)
        alpha = F(128, len(U))
        blank = zero*5 + one + (0, b)
        x = blank[:3] + (1,) + blank[4:]
        y = blank[:4] + (1,) + blank[5:]
        assert x not in U and y not in U
        noise = {w: p*F(9, 10) for w, p in U.items()} | {x: F(1, 10)}
        gone = restrict(U, lambda w: pattern(w, b) != (0, zero))
        enabled = restrict(U, lambda w: pattern(w, b) is not None)
        assert tv(U, gone) == alpha/16 and tv(U, enabled) == 1-alpha
        assert tv(U, noise) == F(1, 10)
        for Q in (U, gone, enabled, noise):
            assert min(Q.values()) >= 0 and sum(Q.values()) == 1
            Z = F(2**120)
            # M1 = U + Z[x], M2 = -Z[x]+Z[y], M3 = Q-U-Z[y].
            tables = (U | {x: Z}, {x: -Z, y: Z},
                      {w: Q.get(w, 0)-U.get(w, 0) for w in U.keys() | Q.keys()} | {y: -Z})
            r = tuple(cut_rank(M, j) for j, M in enumerate(tables))
            ranks.add(r)
            assert min(r) > 0
            pieces = {key: [] for key in patterns}
            for w in U.keys() | Q.keys() | {x, y}:
                assert sum(M.get(w, 0) for M in tables) == Q.get(w, 0)
                pieces[pattern(w, b)].append(w)
            credit = price = 0
            for key, words in pieces.items():
                keep, D = patterns[key]
                A, B, *terms = [Counter() for _ in range(5)]
                for w in words:
                    i = tuple(w[u] for u, _ in keep)
                    j = tuple(w[v] for _, v in keep)
                    for image, M in zip((A, B, *terms), (U, Q, *tables)):
                        image[i, j] += M.get(w, 0)
                assert all(B[cell] == sum(P[cell] for P in terms) for cell in B)
                p = len(keep)
                u = sum(A.values()) / 2**p
                assert A == Counter({(i, i): u for i in bits(p)})
                m = sum(B.values())
                empty += int(m == 0)
                overlap = sum(min(A[cell], B[cell]) for cell in A)
                assert overlap**2 <= m*u*rank(B)
                charges = [a*2**(p-d) for a, d in zip(r, D)]
                assert all(rank(P) <= cap for P, cap in zip(terms, charges))
                assert rank(B) <= min(2**p, sum(charges))
                price += u*min(2**p, sum(charges))
                credit += overlap
            assert (1-tv(U, Q))**2 <= credit**2 <= price <= 1
            count += 1
    print("triangle laws", count, "empty bins", empty, "rank triples", sorted(ranks))


if __name__ == "__main__":
    check_distance()
    check_three()
    check_repair_sequence()
    check_rotation()
    check_moments()
    check_triangle()
    check_no_opposites()
