"""Exact tests of the background and the forced table, without expanding unused bits."""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial, gcd
from random import Random


def ceil_log2(x):
    return (x - 1).bit_length()


def grid_width(k, d):
    h0 = factorial(d) << (k * (d - 1))
    exponent = (ceil_log2((8*h0)**(4*d) << (d*(d + 1))) + 3) // 4
    return d * ceil_log2((4*h0 << exponent) + 2)


def edges(a):
    return combinations(sorted(a), 2)


def masks(r):
    return [frozenset(a) for a in combinations(range(3*r), r)]


def rows(r):
    return [frozenset(2*i + x for i, x in enumerate(s)) for s in product(range(2), repeat=r)]


def tight_cover(r):
    neutral = range(2*r, 3*r)
    for x, y in edges(range(3*r)):
        i = x // 2 if x < 2*r else 0
        a = {x, y, 2*i, 2*i+1}
        for z in neutral:
            if len(a) < r:
                a.add(z)
        assert len(a) == r and all(len(a & s) in (1, 2) for s in rows(r))
        yield frozenset(a)


def bit(x, h):
    return x >> h & 1


def moves(p, n, t):
    """Family, level, forward or reverse orientation, and the two bit masks."""
    for h in range(t):
        x, y = bit(p, h), bit(n, h)
        if x == y:
            yield 0, h, 1-2*x, 1 << h, 1 << h
        if x != y and bit(p, h+1) == y:
            yield 1 + h % 2, h, 1-2*y, 3 << h, 1 << h


def marginals():
    count = 0
    for t in range(1, 7):
        R = 2 << t
        hits = Counter()
        for u, n in product(range(R), repeat=2):
            p = n + u
            count += 1
            for family, h, sign, dp, dn in moves(p, n, t):
                hits[family, h, sign] += 1
                assert (p ^ dp) - p == (n ^ dn) - n == sign * (1 << h)
        for h, sign in product(range(t), (-1, 1)):
            assert hits[0, h, sign] == R*R//4
            assert hits[1 + h % 2, h, sign] == R*R//8
    return count


class Probe:
    """One injective binary place order X and one nearly parallel 2^512 X + Y.

    Work in (X,Y) coordinates by an invertible change. All signed decoder
    coordinates are also observed, and vanish on every equivalent switch.
    """
    shear = 1 << 512

    def __init__(self, r):
        self.r = r
        self.d = d = comb(3*r, 2)
        self.edges = list(edges(range(3*r)))
        self.L = 200*r*r
        self.t = t = ceil_log2(4*(4*r**4 + 1)*self.L)
        self.T = 1 << t
        self.blocks = 4  # finite example, below the sufficient asymptotic budget
        self.size = b = t+1+ceil_log2(d+1)
        assert self.blocks*b <= grid_width(3*r, d)
        self.P = [(1 << (b-1-h), 9*(h == 1) - 5*(h == t)) for h in range(b)]
        self.Q = [(1 << (b+h), 3*(h == 0) + 7*(h == t-2)) for h in range(b)]
        assert sorted(x for x, y in self.P + self.Q) == [1 << i for i in range(2*b)]
        self.switch = {}
        for h in range(t):
            p, q, high = self.P[h], self.Q[h], self.P[h+1]
            self.switch[0, h] = tuple(x+y for x, y in zip(p, q))
            self.switch[1+h%2, h] = tuple(z-x+y for x, y, z in zip(p, q, high))

    def scale(self, block, e):
        return 1 << (2*self.size*(block*self.d + e))

    def word(self):
        rng = Random(51473)
        cover = list(tight_cover(self.r))
        R = 2*self.T
        z = {}
        for block in range(1, self.blocks):
            u = Counter()
            for a in cover:
                lam = rng.randrange(R)
                for edge in edges(a):
                    u[edge] += lam
            for j, edge in enumerate(self.edges):
                n = rng.randrange(R)
                p = n + u[edge]
                assert 0 <= n <= p < (1 << self.size)
                z[block, j] = (p, n)
        return z

    def price(self, v, f):
        x, y = v
        a, b = f
        value = a*x + b*y
        assert value == (a-self.shear*b)*x + b*(self.shear*x+y)
        return value

    def read(self, z, f):
        def field(x, co):
            return sum(self.price(v, f) for h, v in enumerate(co) if bit(x, h))
        return sum(self.scale(i, j) * (field(p, self.P) + field(n, self.Q))
                   for (i, j), (p, n) in z.items())

    def rays(self, z):
        # For every switch form check both perpendicular rays, including ties.
        rays = set()
        for x, y in self.switch.values():
            g = gcd(x, y)
            rays.update([(y//g, -x//g), (-y//g, x//g)])
        assert any(a*d != b*c for (a, b), (c, d) in combinations(rays, 2))
        enabled = Counter()
        for (i, j), (p, n) in z.items():
            for family, h, sign, dp, dn in moves(p, n, self.t):
                enabled[family, h, sign] += self.scale(i, j)
        for f in rays:
            triple = sum(weight * max(0, -sign*self.price(self.switch[family, h], f))
                         for (family, h, sign), weight in enabled.items())
            assert triple >= 6*self.width(f)
        return len(rays)

    def width(self, f):
        return (sum(self.scale(0, j) for j in range(self.d)) *
                sum(abs(self.price(v, f)) for v in self.switch.values()))

    def discount(self, z, f):
        gains = Counter()
        edits = []
        for (i, j), (p, n) in z.items():
            for family, h, sign, dp, dn in moves(p, n, self.t):
                gain = -sign*self.price(self.switch[family, h], f)
                if gain > 0:
                    gains[i, family] += gain*self.scale(i, j)
                    edits.append((i, j, family, dp, dn))
        best = {i: max(range(3), key=lambda g: gains[i, g]) for i in range(1, self.blocks)}
        other = z.copy()
        for i, j, family, dp, dn in edits:
            if best[i] == family:
                p, n = other[i, j]
                other[i, j] = (p ^ dp, n ^ dn)
                assert p-n == (p ^ dp) - (n ^ dn)
        difference = self.read(z, f) - self.read(other, f)
        assert difference == sum(gains[i, g] for i, g in best.items())
        assert difference >= 2*self.width(f)


def check_probe():
    probe = Probe(4)
    z = probe.word()
    for f in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, -3), (-5, 7)]:
        probe.discount(z, f)
    return probe.rays(z)


def tight_list(candidates, s, neutral):
    chosen = []
    for j in (1, 2):
        good = [a for a in candidates if len(a & s) == j]
        ref = good[0]
        chosen.extend(a for a in good if len(a - ref) <= 2)
    p, q, third = sorted(neutral)[:3]
    u, v = sorted(s)[:2]
    chosen.extend([neutral - {p, q} | {u, v}, neutral - {third} | {u}])
    return chosen, (p, q, u, v)


def loss(s, r, edge):
    """r(r-1) times the homogeneous loss on this edge."""
    x, y = edge
    return 2 - r*((x in s)+(y in s)) + r*(r-1)*(x in s)*(y in s)


def check_rows(r):
    probe = Probe(r)
    z = probe.word()
    neutral = frozenset(range(2*r, 3*r))
    candidates = masks(r)
    all_edges = probe.edges
    # The exact decoder is augmented by two nuisance coordinates. Choose
    # varying, nonzero nuisance weights. No boundedness of their ratios is used.
    checked = tight = disjoint = 0
    for index, s in enumerate(rows(r)):
        f = [(1, -3), (-5, 7), (0, -1), (1, 0)][index % 4]
        aux_limit = 1 + (sum(abs(probe.price(x, f)) for x in probe.P + probe.Q)
                         * sum(probe.scale(i, j) for i in range(probe.blocks)
                               for j in range(probe.d)))
        # A valid reading on the whole decoded cone inside the cube:
        # large * integral loss + aux_limit + nuisance. The last two
        # terms are nonnegative on every word and below 2 * aux_limit.
        large = 3 * aux_limit
        baseline = aux_limit + probe.read(z, f)
        assert 2 * probe.width(f) <= baseline
        for i in range(1, probe.blocks):
            assert sum(loss(s, r, e)*(z[i, j][0] - z[i, j][1])
                       for j, e in enumerate(all_edges)) == 0
        chosen, (p, q, u, v) = tight_list(candidates, s, neutral)
        assert len(chosen) <= 4*r**4
        assert all(len(s & a) in (1, 2) for a in chosen)
        delta = {(p, q): 1, (u, v): 1, (v, p): -1, (u, q): -1}
        V = Counter(e for a in chosen for e in edges(a))
        y = {e: probe.L*V[e] - delta.get(e, 0) for e in all_edges}
        assert 0 <= min(y.values()) and max(y.values()) < probe.T
        defect = sum(loss(s, r, e)*y[e] for e in all_edges)
        assert defect == -r*(r-1)
        active = {(0, j): (y[e], 0) for j, e in enumerate(all_edges)}
        fy = probe.read(active, f) + large*defect
        assert baseline + fy < 0
        coeff = {e: large*probe.T*loss(s, r, e)
                 + probe.scale(0, j)*probe.price(probe.P[probe.t], f)
                 for j, e in enumerate(all_edges)}
        assert abs(fy*probe.T - sum(coeff[e]*y[e] for e in all_edges)) <= probe.T*probe.width(f)
        gain = sum(coeff[e]*weight for e, weight in delta.items())
        values = {a: baseline + sum(coeff[e] for e in edges(a)) for a in candidates}
        assert min(values.values()) >= 0
        total = sum(values[a] for a in chosen)
        assert (probe.T//2 - len(chosen)*probe.L)*baseline + probe.L*total < gain
        for a, slack in values.items():
            checked += 1
            if len(a & s) in (1, 2):
                tight += 1
                assert 200*slack <= gain
            if not (a & s) and {p, q} <= a:
                disjoint += 1
                assert (slack - values[a-{p}|{u}] - values[a-{q}|{v}]
                        + values[a-{p, q}|{u, v}]) == gain
                assert 199*gain <= 200*slack <= 202*gain
    return checked, tight, disjoint


def interpolation():
    # Check on a signed quadratic with nonconstant pair coefficients.
    rng = Random(35)
    total = 0
    for h in range(2, 23):
        const = rng.randrange(-1000, 1001)
        c = [rng.randrange(-100, 101) for _ in range(h)]
        pair = {e: rng.randrange(-100, 101) for e in edges(range(h))}

        def evaluate(a):
            return const + sum(c[i] for i in a) + sum(pair[e] for e in edges(a))

        assert evaluate(range(h)) == (sum(evaluate(e) for e in pair)
                                      - (h-2)*sum(evaluate([i]) for i in range(h))
                                      + comb(h-1, 2)*const)
        total += 1
    return total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Uniform residue pairs", marginals())
    print("Switch sign rays", check_probe())
    print("Quadratic interpolation lengths", interpolation())
    for r in (4, 5):
        print("Clique size", r, "and counts (all, tight, anchored disjoint)", check_rows(r))
