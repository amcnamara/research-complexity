"""Exact structural tests for the fixed scalar repair operation."""

from fractions import Fraction as F
from itertools import combinations, product


def pos(x):
    return max(0, x)


class Run:
    """Collect actual center signs, or evaluate the proposed mixed function."""

    def __init__(self, probes=(), restore=()):
        self.probes = probes
        self.restore = set(restore)
        self.gaps = []
        self.out = []
        self.names = []
        self.single = set()

    def hinge(self, v, name=""):
        i = len(self.gaps)
        self.gaps.append(v)
        self.names.append(name)
        assert all(probe.names[i] == name for probe in self.probes)
        if i in self.restore:
            val = pos(v)
        else:
            t = sum(probe.gaps[i] != 0 for probe in self.probes)
            s = sum(probe.gaps[i] > 0 for probe in self.probes)
            val = (1 - t) * pos(v) + s * v
            assert val == v + (1 - t) * pos(-v) - (t - s) * v
            if t == 1:
                self.single.add(i)
        self.out.append(val)
        return val

    def low(self, a, b):
        return a - self.hinge(a - b)

    def high(self, a, b):
        return b + self.hinge(a - b)

    def clip(self, c, v):
        return self.high(-c, self.low(c, v))

    def send_all(self, L, val, group):
        h = val - F(L, 2)
        a = 2 * self.hinge(h, "abs") - h
        b = L - a
        return [
            self.hinge(v - a) - self.hinge(-v - a)
            + self.clip(a, self.clip(b, v)) for v in group
        ]


def small(run, codes, alpha, beta, selector, group):
    L = run.hinge(selector)
    val = 0
    for j in codes:
        mu = run.low(alpha - (j - F(1, 2)) * beta, (j + F(1, 2)) * beta - alpha)
        val += L - run.hinge(L - run.hinge(mu), "marker")
    return val, run.send_all(L, val, group)


def exercise():
    # Exact clipping identity and the whole affine tuple on the failure slice.
    ordinary = 0
    for L in range(8):
        for k in range(4 * L + 1):
            for x in range(-30, 31):
                run = Run()
                v = F(x, 3)
                assert run.send_all(L, F(k, 4), [v]) == [v]
                ordinary += 1
    codes = [0, 1, 32, 32**2, 32**3, 32**4]
    samples = [F(-1, 4), F(0), F(1, 4)]
    probes = []
    for j in codes:
        run = Run()
        small(run, codes, j, 1, 0, [0])
        assert len(run.gaps) == 3 * len(codes) + 2 + 6
        probes.append(run)

    checked = 0
    for s in range(len(probes) + 1):
        for chosen in combinations(probes, s):
            readings = []
            for v in samples:
                run = Run(chosen)
                val, ans = small(run, codes, 0, 0, 1, [v])
                assert val == s
                assert ans == ([v] if s < 2 else [s - F(3, 2)])
                readings.append(run.out + run.gaps)
                markers = [i for i, tag in enumerate(run.names) if tag == "marker"]
                restored = Run(chosen, markers)
                assert small(restored, codes, 0, 0, 1, [v]) == (0, [v])
            if s >= 2:
                assert all(x + z == 2 * y for x, y, z in zip(*readings))
            checked += 1

    # Sign and size bounds at the two banks and the monitor.
    shifts = 0
    for s, hits, D in product(range(2, 10), range(1, 9), range(9)):
        a = -hits
        g = a - 1 - F(D, 3)
        b = (1 - hits) * pos(g) + hits * g
        assert b <= -1
        X = a + b
        for f in (1 - (1 - s) * pos(1 - X), 1 - pos(1 - X)):
            assert abs(f - F(1, 2)) >= F(3, 2)
            shifts += 1
    print(f"{ordinary} identity cases, {checked} sublists with restorations, "
          f"{shifts} signed monitor cases passed")


if __name__ == "__main__":
    exercise()
