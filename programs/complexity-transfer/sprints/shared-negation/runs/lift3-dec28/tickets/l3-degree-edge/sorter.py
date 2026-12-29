"""Gate-level terminal replay. Only the equation bits have two signs."""
from itertools import product
from math import factorial
from random import Random


def terminal_bound(d):
    m = 8*d+1
    h = 4*d+1
    per = 6*m*m + 12 + 8*(m+2)*(h*(h+1)+4)
    return m * (1 << h) * per


class Gates:
    def __init__(self, n):
        self.ones = (1 << n)-1
        self.count = 0

    def and2(self, a, b):
        self.count += 1
        return a & b

    def or2(self, a, b):
        self.count += 1
        return a | b

    def given_pair(self, a):
        # External projected rows are received in both signs.
        return (a, self.ones ^ a)

    def xor(self, x, y):
        a, b = x
        c, d = y
        return (self.or2(self.and2(a, d), self.and2(b, c)),
                self.or2(self.and2(a, c), self.and2(b, d)))

    def choose(self, which, x, y):
        return self.or2(self.and2(which[0], x), self.and2(which[1], y))

    def compare(self, row, other, descending):
        # Read key bits from least significant to most significant.
        k, l = row[0], other[0]
        gt, le = 0, self.ones
        for x, y in zip(k, l):
            equal = self.xor(x, y)[1]
            gt = self.or2(self.and2(x[0], y[1]), self.and2(gt, equal))
            le = self.or2(self.and2(x[1], y[0]), self.and2(le, equal))
        sw = (le, gt) if descending else (gt, le)

        def route(a, b):
            keys = [tuple(self.choose(sw, x, y) for x, y in zip(rb, ra))
                    for ra, rb in zip(a[0], b[0])]
            return (keys, self.choose(sw, b[1], a[1]), self.choose(sw, b[2], a[2]))

        return route(row, other), route(other, row)

    def match(self, bits, d, system, dimensions=None):
        rec = []
        dims = dimensions or [d]*8
        assert len(dims) == 8 and min(dims) > 0 and max(dims) <= d
        m = sum(dims)+1
        half = max(sum(dims[:4]), sum(dims[4:]))
        assert len(system) == m
        zero = self.given_pair(0)
        for side in (0, 1):
            sizes = dims[4*side:4*side+4]
            for xyz in product(*(range(1 << size) for size in sizes)):
                word = sum(x << sum(dims[:i + 4*side]) for i, x in enumerate(xyz))
                key = []
                for eq in system:
                    z = eq[-1] if side else zero
                    for j in range(m-1):
                        if word >> j & 1:
                            z = self.xor(z, eq[j])
                    key.append(z)
                hit = self.ones
                for i, x in enumerate(xyz):
                    hit = self.and2(hit, bits[i+4*side][x])
                rec.append((key, 0 if side else hit, hit if side else 0))
            rec.extend([rec[-1]] * ((1 << half) - (1 << sum(sizes))))
        step = 2
        while step <= len(rec):
            distance = step // 2
            while distance:
                for i in range(len(rec)):
                    if not (i & distance):
                        j = i + distance
                        rec[i], rec[j] = self.compare(rec[i], rec[j], i & step)
                distance //= 2
            step *= 2
        old, left, right, out = None, 0, 0, 0
        for k, a, b in rec:
            same = 0
            if old is not None:
                same = self.ones
                for x, y in zip(old, k):
                    same = self.and2(same, self.xor(x, y)[1])
            left = self.or2(a, self.and2(same, left))
            right = self.or2(b, self.and2(same, right))
            out = self.or2(out, self.and2(left, right))
            old = k
        return out


def planes(n, width):
    ans = []
    for j in range(width):
        k = 1 << j
        block = (1 << k) - 1
        ans.append((block << k) * ((1 << n) - 1) // ((1 << (2*k))-1))
    return ans


def replay():
    random = Random(51230)
    for d, n in [(1, 1 << 16), (2, 1024)]:
        gates = Gates(n)
        m = 8*d+1
        # Exhaust all point flags at d=1. At d=2 allow arbitrary lists,
        # testing the stronger point-membership interface.
        b = planes(n, 16) if d == 1 else [random.getrandbits(n) for _ in range(32)]
        bits = [b[i:i+(1 << d)] for i in range(0, len(b), 1 << d)]
        for kind in ("equal", "fixed", "dense", "contradiction", "free"):
            sy = []
            for i in range(m):
                row = []
                for j in range(m):
                    x = 0
                    if kind == "equal" and i < 4*d and j in (i, i+4*d):
                        x = gates.ones
                    if kind == "fixed" and i < 8*d and (i == j or j == m-1):
                        x = gates.ones
                    if kind == "contradiction" and i == j == m-1:
                        x = gates.ones
                    if kind == "dense" and i < 5*d:
                        x = random.getrandbits(n)
                    row.append(gates.given_pair(x))
                sy.append(row)
            # Independent reference, full conjunction per assignment.
            direct = 0
            for x in range(1 << (8*d)):
                ok = gates.ones
                for i in range(8):
                    ok &= bits[i][(x >> (d*i)) % (1 << d)]
                if not ok:
                    continue
                for eq in sy:
                    bad = eq[-1][0]
                    for j in range(m-1):
                        if x >> j & 1:
                            bad ^= eq[j][0]
                    ok &= ~bad
                    if not ok:
                        break
                direct |= ok
            gates.count = 0
            assert gates.match(bits, d, sy) == direct
            assert m * gates.count <= terminal_bound(d)
            print(d, n, kind, gates.count, direct.bit_count())
    b = terminal_bound(30)
    assert 8*b < factorial(8)*(16*13500)**8
    print("terminal bound", b, "coefficient", b / (factorial(8)*(16*13500)**8))


if __name__ == "__main__":
    replay()
