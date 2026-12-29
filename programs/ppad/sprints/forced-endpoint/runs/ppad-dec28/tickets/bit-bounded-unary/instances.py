"""Literal unary records and finite checks for wires.md and batches.md."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from typing import NamedTuple

# Each record is (zero-based source or None, constant if None).
ZERO = (None, 0)


def copy(i):
    return i, 0


def value(table, v):
    return sum((c if i is None else (v >> i) & 1) << j
               for j, (i, c) in enumerate(table))


def encode(s, p):
    width = len(s).bit_length()
    return "".join("0" + "0"*width + str(c) + "0" if i is None else
                   "1" + format(i+1, f"0{width}b") + "01"
                   for i, c in s+p)


def changed(xs, j, y):
    return xs[:j] + (y,) + xs[j+1:]


class Model(NamedTuple):
    h: int
    sign: tuple
    beta: tuple
    gamma: tuple

    def live(self, z):
        return int(z % self.h == self.sign[z // self.h])

    def targets(self):
        zs = (self.beta[b] for b in self.gamma)
        return tuple(z // self.h if self.live(z) else None for z in zs)

    def records(self, align=False):
        n = len(self.sign)
        k, q = len(self.beta), self.h*n
        m = k + 2*q
        assert len(self.gamma) == n
        assert len(set(self.gamma)) == n and set(self.gamma) <= set(range(k))
        assert len(set(self.beta)) == k and set(self.beta) <= set(range(q))
        w = (0, *(k+b-1 for b in range(1, k))) if align else tuple(range(k))
        free = sorted(set(range(m)) - set(w))
        r, d = free[:q], free[q:]
        assert w[0] == 0 and len(d) == q
        s, p = [ZERO]*m, [ZERO]*m
        for b, z in enumerate(self.beta):
            s[w[b]] = copy(r[z])
        for z in range(q):
            s[r[z]] = None, self.live(z)
            p[r[z]] = copy(w[self.gamma[z // self.h]] if self.live(z) else d[z])
        names = [i for i, _ in s+p if i is not None]
        assert len(names) == len(set(names)) == k+q
        assert len(set(names) & set(d)) == q-n
        for z in range(q):
            if not self.live(z):
                assert value(p, 1 << d[z]) == 1 << r[z]
        return s, p


def kind(targets):
    """For a break, close the only possible missing edge and test one cycle."""
    n = len(targets)
    missing = set(range(n)) - set(targets)
    if len(missing) != targets.count(None) or len(missing) > 1:
        return None
    total = [next(iter(missing)) if a is None else a for a in targets]
    at, seen = 0, set()
    while at not in seen:
        seen.add(at)
        at = total[at]
    if len(seen) == n and at == 0:
        return int(not missing)
    return None


def bitmaps(m):
    """Bit v in mask j is coordinate j at vertex v, across the full cube."""
    all_ones = (1 << (1 << m))-1
    return all_ones, [all_ones // (1 + (1 << (1 << j))) << (1 << j) for j in range(m)]


def apply(table, origin, ones):
    return [origin[i] if i is not None else (ones if c else 0) for i, c in table]


def equal_mask(ones, xs, ys):
    for x, y in zip(xs, ys):
        ones &= ~(x ^ y)
    return ones


def check(x, cube=None, align=False):
    s, p = x.records(align)
    u = value(s, 0)
    v = value(s, u)
    assert u > 0 and not u & 1 and value(p, 0) == value(p, u) == 0
    colour = kind(x.targets())
    assert colour is not None
    if colour:
        assert 0 in x.gamma and v & 1
    expected = {0: u, u: v} if colour else {0: u}
    if cube:
        ones, vs = cube
        sv, pv = apply(s, vs, ones), apply(p, vs, ones)
        tails = equal_mask(ones, apply(p, sv, ones), vs)
        heads = equal_mask(ones, apply(s, pv, ones), vs)
        assert tails == sum(1 << a for a in expected)
        assert heads == sum(1 << a for a in expected.values())
        assert tails ^ heads == (1 | (1 << (v if colour else u)))
    else:
        # Every tail is in the image of P S. Enumerate all assignments
        # to the distinct sources read by that composition.
        wires = sorted({s[j][0] for j, _ in p if j is not None and s[j][0] is not None})
        assert len(wires) == len(x.sign)
        candidates = {value(p, value(s, sum(b << j for b, j in zip(bits, wires))))
                      for bits in product(range(2), repeat=len(wires))}
        edges = {a: value(s, a) for a in candidates if value(p, value(s, a)) == a}
        assert edges == expected
    return colour


def census(n, h, k, full=True):
    cube = bitmaps(k+2*n*h) if full else None
    counts = [0, 0, 0]
    switches = 0
    for sign, beta, gamma in product(product(range(h), repeat=n),
                                     permutations(range(h*n), k),
                                     permutations(range(k), n)):
        x = Model(h, sign, beta, gamma)
        c = kind(x.targets())
        if c is None or (c and 0 not in gamma):
            counts[2] += 1
            continue
        assert check(x, cube) == c
        counts[c] += 1
        if not c:
            continue
        s, p = x.records()
        for i in range(n):
            for b in set(range(k)) - set(gamma):
                y = x._replace(gamma=changed(gamma, i, b))
                assert check(y, cube) == 0
                a, q = y.records()
                diff = [j for j in range(len(p)) if p[j] != q[j]]
                assert a == s and len(diff) == 1
                j = diff[0]
                assert p[j] == copy(gamma[i]) and q[j] == copy(b)
                switches += 1
    print((n, h, k), "blue, red, outside construction", counts, "switches", switches)


def sensitivity(n):
    assert n >= 2 and n.bit_count() == 1
    even, odd = [[b for b in range(2*n) if b.bit_count() % 2 == j] for j in range(2)]
    beta = [None]*(2*n)
    for i in range(n):
        beta[even[i]], beta[odd[i]] = 2*((i+1) % n), 2*i+1
    x = Model(2, (0,)*n, tuple(beta), tuple(even))
    assert check(x, align=True) == 1
    base = encode(*x.records(align=True))
    assert len(base) == 2*(6*n)*((6*n).bit_length()+3)
    positions = set()
    for i, b in enumerate(even):
        if b:
            for j in range(n.bit_length()):
                other = x._replace(gamma=changed(x.gamma, i, b ^ (1 << j)))
                assert check(other, align=True) == 0
                after = encode(*other.records(align=True))
                diff = [k for k, (a, c) in enumerate(zip(base, after)) if a != c]
                assert len(diff) == 1
                positions.update(diff)
    assert len(positions) == (n-1)*n.bit_length()
    print(n, "core positions,", len(positions), "sensitive printed bits in", len(base))


def projection():
    """Compare both laws exactly on (gamma, Y), including repeated gamma values."""
    n, h, k = 2, 3, 3
    labels = range(n*h)
    masks = (0b011011, 0b101000, 0b000110)
    atoms = zero = repeated = 0
    for sign in product(range(h), repeat=n):
        live = {h*i+j for i, j in enumerate(sign)}
        for gamma in product(range(k), repeat=n):
            used = set(gamma)
            base, tilt = Counter(), Counter()
            for beta in product(labels, repeat=k):
                y = tuple((m >> z) & 1 for m, z in zip(masks, beta))
                base[y] += 1
                if all(beta[b] in live for b in used):
                    tilt[y] += h**len(used)
            assert sum(base.values()) == sum(tilt.values())
            for y, count in base.items():
                ratio = Fraction(1)
                for b in used:
                    part = {z for z in labels if ((masks[b] >> z) & 1) == y[b]}
                    ratio *= Fraction(h*len(live & part), len(part))
                assert Fraction(tilt[y], count) == ratio
                atoms += 1
                zero += not ratio
                repeated += len(used) < n
    print("projection atoms", atoms, "zero ratio", zero, "repeated address", repeated)


def example():
    # A mask on all w bits groups 2 and 3 together. The private d bits
    # are all set even though every mutual edge forces them to zero.
    x = Model(2, (1, 0), (2, 0, 1, 3), (0, 2))
    y = x._replace(gamma=(0, 3))
    cube = bitmaps(12)
    assert check(x, cube) == 1 and check(y, cube) == 0

    def trace(model):
        s, p = model.records()
        first = (value(s, 0), value(p, 0b111101011100))
        second_vertex = first[0] | (15 << 8) | (first[1].bit_count() & 1)
        second = (value(s, second_vertex), value(p, second_vertex))
        v = value(s, first[0])
        assert second[0] == v
        return first, second, value(p, v)

    a, b = trace(x), trace(y)
    assert a[:2] == b[:2] and (a[2] ^ b[2]).bit_count() == 1
    print("two equal lists and one differing continuation bit")


if __name__ == "__main__":
    census(1, 2, 2)
    census(2, 2, 3)
    census(2, 2, 4)
    census(3, 2, 4, False)
    sensitivity(4)
    sensitivity(8)
    projection()
    example()
