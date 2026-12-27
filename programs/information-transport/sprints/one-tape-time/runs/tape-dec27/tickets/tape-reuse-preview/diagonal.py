"""Compare prepared layouts with the specified parity, including the one-bit route."""
from itertools import product
from random import Random


def destinations(k, i):
    a, c = divmod(i, k)
    return (i, *((a+2*c+j) % k*k+c for j in (0, 1)),
            *(a*k+(c+2*a+j) % k for j in (0, 1)))


def baseline(k, x):
    # Coefficients of the all-zero selector parity in target order.
    out = [0]*(k*k)
    for i, z in enumerate(x):
        for j, w in enumerate(destinations(k, i)[:3]):
            out[w] ^= (z >> j) & 1
    return out


def direct_and_copies(k, x, y):
    # The target-only tape gives all five target bits in bundle order.
    # The source-only tape has both coefficients at each target.
    answer = [0, 0]
    source = [[0, 0] for _ in y]
    for i, z in enumerate(x):
        targets = destinations(k, i)
        lane = [y[w] for w in targets]
        for e in (0, 1):
            for j in (0, 1+2*e, 2+2*e):
                answer[e] ^= (z >> j) & lane[j]
                source[targets[j]][e] ^= (z >> j) & 1
    for e in (0, 1):
        assert answer[e] == sum(v*cell[e] for v, cell in zip(y, source)) % 2
    assert answer[0] == sum(v*t for v, t in zip(y, baseline(k, x))) % 2
    return answer


class Tape:
    # A lane is (group, sign). On the two self-inverse residues just
    # one lane is active. Integer indexing represents local sweeps.
    def __init__(self, k, q):
        self.k = k
        lanes = [(min(t, (-t) % k), int(t > (-t) % k)) for t in range(k)]
        assert len(set(lanes)) == k
        self.home = lanes[0]
        self.succ, self.pred, self.neg = {}, {}, {}
        self.vpos, self.hpos, self.ypos, self.cell = {}, {}, {}, {}
        for t, g in enumerate(lanes):
            self.succ[g], self.pred[g], self.neg[g] = (
                lanes[(t+1) % k], lanes[t-1], lanes[-t])
            assert abs(g[0]-self.succ[g][0]) <= 1
            assert abs(g[0]-self.pred[g][0]) <= 1
            assert g[0] == self.neg[g][0]
            self.vpos[g] = [(2*t-j) % k for j in (0, 1)]
            self.hpos[g] = [0, 0]
            self.ypos[g] = 0
            self.cell[g] = [0]*k
        a, c = divmod(q-1, k)
        self.mark = lanes[(a+c) % k], a

    def visit(self, source):
        start = self.home
        while True:
            g = start
            while True:
                yield g
                g = self.succ[g] if source else self.pred[g]
                if g == start:
                    break
            start = self.succ[start]
            if start == self.home:
                break

    def correction(self, x, y):
        stops = []
        writes = {g: [[0]*4 for _ in range(self.k)] for g in self.cell}
        for i, (z, g) in enumerate(zip(x, self.visit(True), strict=True)):
            if (g, self.hpos[g][0]) == self.mark:
                stops.append(i+1)
            for j, t in enumerate((g, self.succ[g])):
                v, h = self.vpos[t][j], self.hpos[t][j]
                self.cell[t][v] ^= (z >> (1+j)) & 1
                self.cell[self.neg[t]][h] ^= (z >> (3+j)) & 1
                writes[t][v][j] += 1
                writes[self.neg[t]][h][j+2] += 1
                self.vpos[t][j] = (v-1) % self.k
                self.hpos[t][j] = (h+1) % self.k
        ans = 0
        for bit, d in zip(y, self.visit(False), strict=True):
            r = self.ypos[d]
            assert writes[d][r] == [1, 1, 1, 1]
            ans ^= self.cell[d][r] & bit
            self.ypos[d] = (r+1) % self.k
        return ans, stops


def check(k, q, x, y):
    even, odd = direct_and_copies(k, x, y)
    correction, stops = Tape(k, q).correction(x, y)
    assert stops == [q]
    assert correction == even ^ odd
    return even, correction, odd


def main():
    rng = Random(5291)
    basis = dense = programs = 0
    for k in range(2, 7):
        p = k*k
        x, y = [0]*p, [0]*p
        for i, j in product(range(5*p), range(p)):
            x[i//5], y[j] = 1 << (i % 5), 1
            check(k, 1+(i+j) % p, x, y)
            basis += 1
            x[i//5] = y[j] = 0
    for k in range(2, 34):
        p = k*k
        def draw():
            return [rng.randrange(32) for _ in range(p)], [rng.randrange(2) for _ in range(p)]
        qs = range(1, p+1) if k <= 9 else (1, k-1, k, k+1, p//2, p-1, p)
        for q in qs:
            check(k, q, *draw())
            dense += 1
        blocks = [check(k, p, *draw()) for _ in range(k)]
        advice = sum(z for z, _, _ in blocks) % 2
        choices = (product((0, 1), repeat=k) if k < 9 else
                   ([rng.randrange(2) for _ in range(k)] for _ in range(12)))
        for b in choices:
            true = sum((z if e == 0 else o) for (z, _, o), e in zip(blocks, b)) % 2
            for flip in (0, 1):
                answer = advice ^ flip
                for (_, d, _), e in zip(blocks, b):
                    answer ^= d & e
                assert (answer != true) == bool(flip)
            programs += 1
    print("basis blocks, dense mark tests, vector and noise cases",
          basis, dense, 2*programs)


if __name__ == "__main__":
    main()
