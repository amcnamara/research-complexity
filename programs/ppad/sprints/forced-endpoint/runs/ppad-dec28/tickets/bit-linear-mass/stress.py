"""Exact checks of the cutoff on synthetic switch exits, not the logical law."""

from fractions import Fraction
from itertools import combinations

T = 4
DEN = 1 << 32  # signed exceptional weights ±1/DEN


def subsets(s):
    v = s
    while True:
        yield v
        if not v:
            return
        v = (v - 1) & s


def character(mask, value):
    return 1 - 2 * ((mask & value).bit_count() % 2)


def span(rows):
    out = {(0, 0)}
    for p, q in rows:
        out |= {(a ^ p, b ^ q) for a, b in out}
    return sorted(out)


class Test:
    def __init__(self, k):
        self.k = k
        # Two raw inputs in each window. Outputs lie outside the windows.
        self.window = [3 << (4 * j) for j in range(k)]
        all_inputs = sum(self.window)
        tie = sum(1 << (4 * j) for j in range(2 * T))
        self.flags = ((1 << 13) - 1) << (4 * k)
        flag = 1 << (4 * k)
        self.spare = 1 << (4 * k + 13)
        self.single = self.spare << 1
        self.U = span([(all_inputs, all_inputs), (all_inputs ^ tie, all_inputs ^ tie),
                       (self.flags, self.flags), (self.single, 0)])
        # No tie direction in the supplied list. The first two rows sum to it.
        self.J = 0
        for p, q in self.U:
            if (p | q).bit_count() <= 2 * T:
                self.J |= p | q
        assert self.J == tie | self.single
        self.off = [p & ~self.J for p in self.window]
        # All switches correct except possibly switch j, which can be 11 -> 00.
        self.raw = [[(0, DEN), (p | self.flags, 1), (p | (self.flags ^ flag), -1)]
                    for p in self.window]
        self.tie_count = 0
        for half in combinations(range(2 * T), T):
            self.rounded(sum(1 << (4 * i) for i in half))
        assert self.tie_count == 70

    def rounded(self, w):
        near = [p | q for p, q in self.U if ((w ^ p) | (w ^ q)).bit_count() <= T]
        if len(near) > 1:
            self.tie_count += 1
        rep = near[0] if near else w
        assert all(((x ^ rep) & ~self.J) == 0 for x in near)
        assert sum(bool(p & w) != bool(p & rep) for p in self.off) <= T
        return rep, bool(near)

    def test(self, source, fixed, value, u):
        # Coordinate planes of the two-bit lift. Check a complete forbidden row.
        a, b = fixed
        x, y = value
        p, q = u
        local = 15 << (4 * source)
        assert a & b & local == local and local & (x ^ y) == self.window[source]
        assert x & ~a == y & ~b == 0
        touched = a | b
        size = touched.bit_count()
        scale = 1 << (a.bit_count() + b.bit_count())
        ordinary, base, global_cut, joint = ([0] * self.k for _ in range(4))
        count = 0
        if not (p ^ q) & ~touched:
            # Only frequencies equal on both lifted coordinates survive.
            for free in subsets(a & b):
                w = (p & ~a) | (q & ~b) | free
                sign = character(w ^ p, x) * character(w ^ q, y)
                count += 1
                rep, near = self.rounded(w)
                changed = 0
                for j, window in enumerate(self.window):
                    keep = not self.off[j] & rep
                    reference = not window & touched and not self.off[j] & (p | q)
                    changed += (keep != reference)
                    if size <= T:
                        assert keep == (not self.off[j] & (p | q))
                    coeff = sign * sum(m * character(w, z) for z, m in self.raw[j])
                    ordinary[j] += coeff
                    if keep:
                        joint[j] += coeff
                    if near:
                        global_cut[j] += coeff
                    if not self.off[j] & w:
                        base[j] += coeff
                assert changed <= size + T
        assert (count << size) <= scale
        for j, atoms in enumerate(self.raw):
            # Compute the ordinary test again by conditioning each physical pair.
            direct = 0
            for z, m in atoms:
                if (p ^ q) & ~touched or (x ^ y ^ z) & a & b:
                    continue
                first = x | ((z ^ y) & b & ~a)
                direct += m * character(p, first) * character(q, first ^ z)
            assert direct * scale == ordinary[j] << size
            if j != source:
                assert direct == 0
        total = scale * DEN
        price = sum(map(abs, joint))
        if size <= T:
            assert all(v == 0 for j, v in enumerate(joint) if j != source)
            assert price <= 4 * scale
        else:
            assert price * (1 << size) <= 4 * (size + T) * total
        return tuple(Fraction(sum(map(abs, profile)), total)
                     for profile in (ordinary, base, global_cut, joint))

    def run(self):
        j = self.k - 1
        gate = 15 << (4 * j)
        value = self.window[j], 0
        plain = self.test(j, (gate, gate), value, (0, 0))
        rare = self.test(j, (gate, gate), value, (self.flags, self.flags))
        assert plain == (0, Fraction(1, 64), 0, 0)
        assert rare[0] == rare[3] == Fraction(1, 8 * DEN)
        wide = gate | self.spare
        leak = self.test(j, (wide, wide), value, (0, 0))
        # A further fully fixed raw zero halves the base price.
        assert leak == (0, Fraction(1, 128), Fraction(self.k, 1024), Fraction(1, 1024))
        print(f"K={self.k} global={leak[2]} rounded={leak[3]} rare={rare[3]}")
        if self.k != 11:
            return

        # Concentrate on one source at a time, with or without a marked input.
        cases = active = 0
        for h in (j, 0):
            gate = 15 << (4 * h)
            extra = [self.single, self.spare, 1 << (4 * self.k), 1 << 4, 1 << 8]
            pool = sum(extra)
            for mask in subsets(pool):
                for first, second in ((mask, mask), (mask, 0), (0, mask)):
                    for u in self.U:
                        for flip in (0, gate):
                            profile = self.test(
                                h, (gate | first, gate | second),
                                (self.window[h] ^ flip, flip), u)
                            active += bool(profile[-1])
                            cases += 1
        print(f"cases={cases} nonzero={active} ties={self.tie_count}")


def scales():
    for t in range(1, 4097):
        n_small = 1 << (24 + (t - 1).bit_length())
        q = n_small // (64 * 4097 * 8)
        assert q - t >= n_small // (1 << 22)
        h = n_small.bit_length() - 1 + 14
        for n in (4096 * n_small, 4096 * n_small + 1, n_small ** 3):
            m = (8 * n - 1).bit_length()
            M = 1 << m
            S = 512 * (2 * m - 1) * M // 2
            W = (m // h) * (M // (16384 * n_small))
            assert m >= h and W * 2 * h * 16384 * n_small * 512 >= S
    print("4096 scales, three physical sizes each")


if __name__ == "__main__":
    for k in (11, 23, 47, 95):
        Test(k).run()
    scales()
