"""Finite controls only. Run with python3 -B check.py, without optimization."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import perm, prod


def subsets(n, d):
    return combinations(range(n), d)


def rows_of(widths):
    pos, rows = 0, []
    for width in widths:
        rows.append(tuple((1 << (pos + 2*j), 2 << (pos + 2*j)) for j in range(width)))
        pos += 2 * width
    return rows


def mask_test(widths):
    """One bit of a Python integer per principal upset, plus the zero function."""
    rows = rows_of(widths)
    words = range(1 << (2 * sum(widths)))
    all_bits = (1 << (len(words) + 1)) - 1
    target = [sum(1 << z for z in words if z & x == z) for x in words]
    holes = [[{j for j, (u, v) in enumerate(row) if not x & (u | v)}
              for row in rows] for x in words]
    high = [any(not h for h in hs) for hs in holes]
    upper = [target[x] if high[x] else 0 for x in words]
    lower = [all_bits if high[x] else target[x] for x in words]

    def test(x, i, d):
        result = 0
        for cols in subsets(widths[i], d):
            if not holes[x][i].issubset(cols):
                continue
            ok = all_bits
            for force in product(*(rows[i][j] for j in cols)):
                ok &= upper[x | sum(force)]
            result |= ok
        return result

    def masks(x):
        for names in product(*(range(-1, w) for w in widths)):
            skip = [i for i, j in enumerate(names) if j < 0]
            bits = sum(sum(rows[i][j]) for i, j in enumerate(names) if j >= 0)
            yield skip, x & ~bits

    cases = 0
    for ds in product(*(range(w + 1) for w in widths)):
        for x in words:
            tests = [test(x, i, d) for i, d in enumerate(ds)]
            covered = high[x]
            out = upper[x]
            for skip, erased in masks(x):
                ok = lower[erased]
                for i in skip:
                    ok &= tests[i]
                # Check soundness per partial mask, even if it fails to cover x.
                assert not ok & ~target[x]
                out |= ok
                if x == erased and all(len(holes[x][i]) <= ds[i] for i in skip):
                    assert not target[x] & ~(ok | upper[x])
                    covered = True
            assert covered and out == target[x]
            cases += len(words) + 1
    return cases


def incident(widths, d):
    """Enumerate the conditioning fibers of both first-drop bounds."""
    rows = rows_of(widths)
    used = [row for row in rows if len(row) > d]
    by_x, by_y = {}, {}
    for ports in product(*(col for row in used for col in row)):
        y = sum(ports)
        for erasures in product(*(subsets(len(row), d) for row in used)):
            x, start = y, 0
            for row, cols in zip(used, erasures):
                x -= sum(ports[start+j] for j in cols)
                start += len(row)
            by_x.setdefault(x, []).append(y)
            by_y.setdefault(y, []).append(x)
    for ys in by_x.values():
        for row in used:
            hist = Counter(y & sum(map(sum, row)) for y in ys)
            assert max(hist.values()) * (1 << d) == len(ys)
    for xs in by_y.values():
        for cols in product(*used):
            hits = sum(not x & sum(map(sum, cols)) for x in xs)
            assert hits * prod(map(len, used)) == len(xs) * d**len(used)
    return sum(map(len, by_x.values()))


def injection(k):
    """Check the signed law on k > q colors, including every deletion."""
    q = k - 1
    margins = [Counter() for _ in range(k)]
    for z in product(range(q), repeat=k):
        weight = sum(Fraction((-1)**(k-1-d), perm(q, d) * q**(k-d))
                     for d in range(k) for s in subsets(k, d)
                     if len({z[i] for i in s}) == d)
        for i in range(k):
            margins[i][z[:i]+z[i+1:]] += weight
    for marginal in margins:
        assert all(w == Fraction(int(len(set(a)) == q), perm(q, q))
                   for a, w in marginal.items())
        assert sum(marginal.values()) == 1


def rank_test():
    for length in range(1, 7):
        h = 6*length
        for eta in range(1, 1 << length):
            basis = {}
            for i in range(h):
                v = eta << i
                while v and v.bit_length() in basis:
                    v ^= basis[v.bit_length()]
                assert v
                basis[v.bit_length()] = v
            assert len(basis) == h


def cuts(r, copies):
    """Twice the Fourier coefficients of D times a vertex violation."""
    def boundary(s):
        support = sum(((1 << copies) - 1) << (copies*i) for i in range(r)
                      if (s >> i ^ s >> ((i+1) % r)) & 1)
        return support

    coeff = Counter()
    for s in range(1 << r):
        if s.bit_count() < r//2:
            coeff[boundary(s)] += (-1)**(s & 1)
    assert coeff[0] == 1
    for v in range(r):
        a = Counter()
        for t, c in coeff.items():
            a[t] += c
            a[t ^ boundary(1 << v)] -= c * (-1)**(v == 0)
        assert all(t.bit_count() >= 2*copies for t, c in a.items() if c)
        assert sum(c*c for c in a.values()) <= 4 * 4**r
        if copies == 1:
            def eval_poly(b, x):
                return sum(c * (-1)**((t & x).bit_count()) for t, c in b.items())
            vals = [eval_poly(a, z) for z in range(1 << r)]
            for z, val in enumerate(vals):
                violated = ((boundary(1 << v) & z).bit_count() % 2) != (v == 0)
                assert val == 2 * eval_poly(coeff, z) * violated
            # Exact sum over table pairs, grouped by which indices agree.
            for common in range(1 << r):
                lhs = sum(u*w for x, u in enumerate(vals) for y, w in enumerate(vals)
                          if not (x ^ y) & common)
                rhs = sum(c*c for t, c in a.items() if not t & ~common)
                assert lhs == rhs << (2*r-common.bit_count())


def essential(m, w):
    """Lift all four-bit influence edges together. Test all mixed port words."""
    n = 2*m
    labels = [2*i + j % 2 for i in range(m) for j in range(w) for _ in range(2)]
    positions = [sum(1 << j for j, a in enumerate(labels) if a == i) for i in range(n)]
    def pair(x):
        return any((x >> i) & 3 == 3 for i in range(0, n, 2))
    def active(z):
        return any(all((z >> (2*i*w + 2*j)) & 3 for j in range(w)) for i in range(m))
    projected = [sum(t for i, t in enumerate(positions) if (x >> i) & 1) for x in range(1 << n)]
    decoded = []
    for z in range(1 << len(labels)):
        g = active(z)
        x = sum(1 << i for i, t in enumerate(positions) if (t & z == t or (g and t & z)))
        assert pair(x) == g
        decoded.append(x)
    assert [decoded[z] for z in projected] == list(range(1 << n))
    for j, i in enumerate(labels):
        edges = set()
        for z, x in enumerate(decoded):
            if z & (1 << j):
                continue
            y = decoded[z | (1 << j)]
            assert x & y == x
            if x ^ y == 1 << i:
                edges.add(x)
        assert len(edges) == 1 << (n-1)
    return len(decoded)


def tiny_boundary():
    """One edge with opposite endpoint charges, one two-bit XOR table."""
    def evaluate(x):
        ports = [(x >> (2*j)) & 3 for j in range(4)]
        ready = [all(ports[2*a:2*a+2]) for a in range(2)]
        data = [(x >> (8+j)) & 1 for j in range(4)]
        if not all(ready):
            return all(bit or ready[j % 2] for j, bit in enumerate(data))
        if 3 in ports:
            return True
        y = [int(ports[a] != ports[2+a]) for a in range(2)]
        return any(bit and y[j % 2] != j // 2 for j, bit in enumerate(data))

    values = [evaluate(x) for x in range(1 << 12)]
    for i in range(12):
        edges = {(v, values[x | (1 << i)]) for x, v in enumerate(values)}
        assert (True, False) not in edges and (False, True) in edges
    # Each row group consists only of fair extra bits here. This tests
    # full-cube logic and the tag coupling, not the asymptotic bias bound.
    visible = Counter()
    compatible = Fraction(0)
    for u, v in product(range(4), repeat=2):
        y = u ^ v
        ports = sum(1 << (2*j + ((u | (v << 2)) >> j & 1)) for j in range(4))
        right = ports | sum(1 << (8+j) for j in range(4) if (y >> (j % 2) & 1) == j // 2)
        assert not values[right]
        for p in range(2):
            left = (ports & ~(15 << (4*p))) | (5 << (8+p))
            assert values[left] and (left & ~right).bit_count() == 1
            assert left & 255 & ~right == 0
            for c in range(2):
                if p == c and not (y >> c) & 1:
                    # One half for the marked tag case, p and c each fair.
                    compatible += Fraction(1, 16*8)
                    visible[p, (u, v)[1-p]] += 1
    assert compatible == Fraction(1, 8)
    assert len(visible) == 8 and set(visible.values()) == {2}
    return len(values)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    print("mixed cases", sum(mask_test(w) for w in [(2, 2), (1, 3), (1, 1, 2)]))
    print("incident pairs", sum(incident((1, 2, 3), d) for d in (1, 2)))
    for size in (3, 4, 5):
        injection(size)
    print("projection words", sum(essential(2, w) for w in (2, 3, 4)))
    print("one-edge words", tiny_boundary())
    rank_test()
    cuts(6, 1)
    cuts(6, 12)
    print("injection marginals, shifted ranks, cuts and overlaps passed")
