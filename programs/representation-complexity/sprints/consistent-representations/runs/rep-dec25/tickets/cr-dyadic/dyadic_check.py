"""Finite arithmetic for matched.md, hierarchy.md and boundary.md.

Use python3 -B -W error dyadic_check.py. No approximation or external packages.
The cap and even-cut tests generalize cr-four-marks/quarter_check.py.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod
from random import Random

stats = Counter()


def nonzero_counts(points, m):
    v = [0] * (1 << m)
    for x, y in combinations(points, 2):
        v[x ^ y] += 2
    return v[1:]


def check_set(points, m, s):
    """Test the worst excluded differences for every budget in (1)."""
    p = 1 << s
    k = len(points)
    ordered = sorted(nonzero_counts(points, m), reverse=True)
    initial = nonzero_counts(range(k), s)
    left = compressed = k*(k-1)
    for j in range(p-1):
        # D consists of zero and j other differences. Diagonals excluded.
        assert left >= compressed >= (2*k-p)*(p-1-j)
        stats["tight (1)"] += int(left == (2*k-p)*(p-1-j))
        left -= ordered[j]
        compressed -= initial[j]
        stats["set budgets"] += 1


def enumerate_sets():
    # For k>p/2, translation gives 0 in the set and rank at least s.
    # Select a basis from it and send that basis to the standard one.
    # All other labels lie in this span. Extra ambient differences have
    # zero count and cannot decrease the worst remaining mass.
    for s in (1, 2, 3):
        p = 1 << s
        for k in range(p//2+1, p+1):
            for r in range(s, k):
                basis = [0] + [1 << j for j in range(r)]
                rest = [i for i in range(1 << r) if i not in basis]
                for extra in combinations(rest, k-len(basis)):
                    check_set(basis+list(extra), r, s)
                    stats[f"basis cases s={s}"] += 1
    # Also enumerate all match sets containing zero in fixed dimensions
    # without using basis changes, through p-1 matches as in (6).
    for m, s in ((5, 3), (4, 4)):
        for k in range((1 << (s-1))+1, 1 << s):
            for extra in combinations(range(1, 1 << m), k-1):
                check_set((0,)+extra, m, s)
                stats[f"anchored sets m={m} s={s}"] += 1


def weighted(points, a, b, m, s, cap):
    """Use maximal allowed w_i for fixed a,b and the cap L in (2)."""
    p = 1 << s
    h = p//2
    w = [min(cap, x*y) for x, y in zip(a, b, strict=True)]
    cost = [0]*(1 << m)
    for i, j in combinations(range(len(points)), 2):
        charge = a[i]*b[j] + a[j]*b[i]
        assert charge >= 2*min(w[i], w[j])
        cost[points[i] ^ points[j]] += charge
    ranked = sorted(cost[1:], reverse=True)
    paid = sum(ranked)
    best = Fraction()
    for j in range(p-1):
        ell = p-1-j
        assert 2*ell*(sum(w)-h*cap) <= paid
        best = max(best, (sum(w)-Fraction(paid, ell))/cap)
        paid -= ranked[j]
        stats["weighted budgets"] += 1
    return best


def test_weights(rng):
    for s in range(1, 7):
        m = s+2
        p = 1 << s
        h = p//2
        assert weighted(range(h), [1]*h, [1]*h, m, s, 1) == h
        weighted(range(p-1), [1]*(p-1), [1]*(p-1), m, s, 1)
        for _ in range(32):
            k = rng.randrange(h, p)
            labels = rng.sample(range(1 << m), k)
            a = [rng.randrange(1, 32) for _ in labels]
            b = [1 << rng.randrange(7) for _ in labels]
            for cap in (1, 7, 31, rng.randrange(32, 1024)):
                assert weighted(labels, a, b, m, s, cap) <= h
            stats["random weight pairs"] += 1


def test_cost(cells, weights, m, s):
    """Exact least nonnegative coefficient for the tests, and (5)."""
    p = 1 << s
    atoms = defaultdict(list)
    for i, f in zip(cells, weights, strict=True):
        atoms[i].append(f)
    labels = range(1 << m)
    masses = [sum(atoms[i]) for i in labels]
    total = sum(masses)
    num, den = 0, 1
    for c in labels:
        row = sorted(atoms[c])
        if not row:
            continue
        others = sorted((masses[i] for i in labels if i != c), reverse=True)
        # Minimize b/ell by exhausting the cells above the current average.
        b, ell = total-masses[c], p-1
        for z in others:
            if z*ell <= b:
                break
            assert ell > 1
            b -= z
            ell -= 1
        offset = p-1-ell
        assert ell * sum(x*x for x in others[offset:]) <= b*b
        # Independent comparison of every possible number of omissions.
        left = total-masses[c]
        for j in range(p-1):
            assert b*(p-1-j) <= left*ell
            left -= others[j]
        # The ratio between consecutive caps is affine in 1/t.
        lower = 0
        for j, t in enumerate(row):
            if j == 0 or row[j-1] != t:
                gap = ell*(lower+(len(row)-j)*t) - b
                if gap*den > num*(ell*t):
                    num, den = gap, ell*t
                stats["cap breakpoints"] += 1
            lower += t
    result = Fraction(num, den)
    ranked = sorted(labels, key=masses.__getitem__, reverse=True)
    rest, divisor = total, p
    for i in ranked:
        if masses[i]*divisor <= rest:
            break
        rest -= masses[i]
        divisor -= 1
        assert divisor > 0
    u = Fraction(rest, divisor)
    assert sum(min(v, u) for v in masses) == p*u
    for i in ranked[:p-divisor]:
        need = masses[i]-u
        assert need > 0
        for j, t in enumerate(sorted(atoms[i], reverse=True)):
            if t >= need:
                cost = j+need/t
                assert cost <= result
                assert cost*t == sum(min(t, w) for w in atoms[i])-u
                stats["fractional trims"] += int(cost.denominator > 1)
                break
            need -= t
        else:
            raise AssertionError("insufficient mass to trim")
    return result


def central(r):
    return prod(comb(n, n//2) for n in r)


def scale2(s, n):
    return max(1, n-1)**(s-1)


def check_law(sizes, scores, thresholds):
    m, n = len(sizes), sum(sizes)
    words = range(1 << n)
    blocks = [((1 << z)-1) << sum(sizes[:i]) for i, z in enumerate(sizes)]
    cells = [sum((((x & b).bit_count() & 1) << i)
                 for i, b in enumerate(blocks)) for x in words]
    offset = min(scores)
    f = [1 << (q-offset) for q in scores]
    base = {s: test_cost(cells, f, m, s) for s in thresholds}
    upper = Counter()
    cuts = 0
    for d in words:
        if cells[d]:
            continue
        e = len(words)-1-d
        a, b = [tuple((mask & j).bit_count() for j in blocks) for mask in (d, e)]
        cuts += central(a)*central(b)
        pair = [v*f[x ^ d] for x, v in enumerate(f)]
        assert all(pair[x]*pair[0] == pair[x & d]*pair[x & e] for x in words)
        assert all(cells[x ^ d] == cells[x] == cells[x & d] ^ cells[x & e]
                   for x in words)
        sides = []
        for mask in (d, e):
            xs = [x for x in words if x & mask == x]
            sides.append(([cells[x] for x in xs], [pair[x] for x in xs]))
        for s in thresholds:
            h = 1 << (s-1)
            lhs = test_cost(cells, pair, m, s)
            u, v = [test_cost(idx, values, m, s) for idx, values in sides]
            # Normalizing the factors by constants leaves the costs unchanged.
            assert lhs <= h*u*v
            assert u*u <= central(a)**2 * scale2(s, sum(a))
            assert v*v <= central(b)**2 * scale2(s, sum(b))
            upper[s] += lhs
            stats["cut and threshold pairs"] += 1
    assert cuts == central(sizes)**2
    for s in thresholds:
        assert base[s]**2 <= upper[s]
        assert base[s]**2 <= central(sizes)**2 * scale2(s, n)
        stats["law and threshold pairs"] += 1


def test_scores(rng):
    for sizes in ((2,)*6, (2, 2, 1, 1, 2, 1), (3, 0, 1, 2, 1, 2),
                  (3, 1, 0, 0, 0, 0), (0,)*6):
        n = sum(sizes)
        words = range(1 << n)
        blocks = [((1 << z)-1) << sum(sizes[:i]) for i, z in enumerate(sizes)]
        check_law(sizes, [0]*len(words), range(1, 6))
        central_score = [-12*sum(((x & b).bit_count()-z//2)**2
                                 for b, z in zip(blocks, sizes, strict=True))
                         for x in words]
        check_law(sizes, central_score, range(1, 6))
        fields = [rng.randrange(-4, 5) for _ in range(n)]
        edges = [(i, j, rng.choice((-2, -1, 1, 2)))
                 for i, j in combinations(range(n), 2)]
        dense = [sum(t for i, t in enumerate(fields) if x & (1 << i))
                 + sum(t for i, j, t in edges if (x >> i) & (x >> j) & 1)
                 for x in words]
        check_law(sizes, dense, range(1, 6))


def tv(p, q):
    assert sum(p) == sum(q) == 1 and min(p) >= 0 and min(q) >= 0
    return sum(abs(x-y) for x, y in zip(p, q, strict=True))/2


def test_triples():
    rho = Fraction(3, 4)**6
    assert (8*rho-1-Fraction(8, 100))/(7*64*rho) == Fraction(163, 37800)
    slots = [i for i in range(8) for _ in range(3**(3-i.bit_count()))]
    pairs = Counter(zip(slots[:32], slots[32:], strict=True))
    assert len(pairs) == 8 and all(a != b for a, b in pairs)
    # For small n compute the entire finite-penalty law on count triples.
    # The laws are uniform in each count tuple, so this TV is exact.
    for n in (1, 2, 3):
        rows = list(product(range(n+1), repeat=3))
        card = [prod(comb(n, j) for j in x) for x in rows]
        cells = [sum((j & 1) << i for i, j in enumerate(x)) for x in rows]
        p = [Fraction(c*slots.count(i), 64*(1 << (3*n-3)))
             for i, c in zip(cells, card, strict=True)]
        q = [Fraction() for _ in rows]
        labels = 0
        for (u, v), count in pairs.items():
            d = u ^ v
            j = (d & -d).bit_length()-1
            obs = [tuple(x[i]+((d >> i) & 1)*x[j] for i in range(3) if i != j)
                   for x in rows]
            groups = Counter()
            for z, cell, mass in zip(obs, cells, card, strict=True):
                if cell in (u, v):
                    groups[z] += mass
            assert sum(groups.values()) == 1 << (3*n-2)
            assert all((z in groups) == (cell in (u, v))
                       for z, cell in zip(obs, cells, strict=True))
            for z, group in groups.items():
                labels += 1
                # Strength (3n+9)log(2) strictly exceeds that in (9).
                weights = [Fraction(mass, 1 << ((3*n+9) *
                           ((x[0]-z[0])**2+(x[1]-z[1])**2)))
                           for x, mass in zip(obs, card, strict=True)]
                w = Fraction(count*group, 32*sum(groups.values()))/sum(weights)
                q = [u0+w*y for u0, y in zip(q, weights, strict=True)]
        assert 2*tv(p, q) <= Fraction(1, 100)
        stats["finite three-block lists"] += 1
        stats["finite three-block labels"] += labels


def repair(p, q, n):
    """Split off the chosen count tuple and compute exact variation."""
    m = len(p).bit_length()-1
    assert len(p) == len(q) == 1 << m
    eps = tv(p, q)
    c = max(range(len(p)), key=lambda i: p[i]-q[i])
    eta = eps/(2**(m+1))
    assert p[c]-q[c] >= eta > 0
    mu = prod(Fraction(max(comb(n, k) for k in range((c >> i) & 1, n+1, 2)),
                       1 << (n-1)) for i in range(m))
    assert mu >= Fraction(1, (n+1)**m)
    alpha = eta*mu

    def split(profile):
        row = list(profile)
        row[c] *= 1-mu
        return row + [profile[c]*mu]

    pp, qq = split(p), split(q)
    shifted = [(1-alpha)*v for v in qq]
    shifted[-1] += alpha
    assert shifted[-1] <= pp[-1]
    assert tv(pp, shifted) <= (1-alpha)*eps
    stats["exact boundary repairs"] += 1


def test_boundary():
    for n in (1, 4, 13):
        repair([Fraction(i, 16) for i in (9, 3, 3, 1)],
               [Fraction(i, 16) for i in (8, 3, 3, 2)], n)
        for s in (1, 2, 3, 4):
            size = 1 << s
            q = [Fraction(int(i < size), size) for i in range(2*size)]
            eps = Fraction(1, 100)
            p = q.copy()
            p[0] += eps
            for i in range(1, size):
                p[i] -= eps/(size-1)
            assert tv(p, q) == eps
            repair(p, q, n)
            # Several deficit and surplus cells, including outside the plane.
            p = q.copy()
            p[0] -= eps
            p[1] -= eps*2
            p[size] += eps
            p[-1] += eps*2
            repair(p, q, n)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    enumerate_sets()
    test_weights(Random(2609))
    test_scores(Random(32768))
    for n in range(161):
        for j in range(n+1):
            for s in range(1, 10):
                if n >= 5 or s == 1:
                    assert (4**(s-1) * scale2(s, j) * scale2(s, n-j)
                            <= scale2(s, n)**2)
                    stats["cut scales"] += 1
    test_triples()
    test_boundary()
    for key in sorted(stats):
        print(f"{key} = {stats[key]}")


if __name__ == "__main__":
    main()
