"""Finite steering test. One mark drops per move in a prescribed group."""
from random import Random
from collections import Counter

rng = Random(82258)
W = 2
pitch = 32*W
labels = 4
period = pitch*labels
S = 2*period
stats = Counter()


def nearest(x):
    return (x+pitch//2)//pitch


def modes(x, radius):
    cells = Counter(nearest(v) % labels for v in x if abs(nearest(v)*pitch-v) <= radius)
    out = {a for a, count in cells.items() if count >= 2}
    assert len(out) <= 1
    return out


def centre(start, i):
    x = (start//period)*period + pitch*i
    if x < start:
        x += period
    assert start <= x <= start+S
    return x


def silent(x, lo):
    if abs(nearest(x)*pitch-x) >= 9*W:
        return x
    return nearest(x)*pitch + (9*W if x-lo < S//2 else -9*W)


class Path:
    def __init__(self, values, target, direction):
        self.start = tuple(values)
        self.values = list(values)
        self.delta = direction
        self.xyz = [sum(a >> i & 1 for a in values) for i in range(3)]
        self.initial = modes(self.xyz, 8*W)
        self.target = target
        self.steps = [0]*len(values)
        self.active = False
        self.log = []

    def tick(self, j):
        old = self.values[j]
        val = (old+self.delta) % 8
        for i in range(3):
            self.xyz[i] += (val >> i & 1)-(old >> i & 1)
        self.values[j] = val
        self.steps[j] += 1
        self.log.append(j)
        if self.active:
            assert modes(self.xyz, 3*W) == {self.target}
        else:
            assert modes(self.xyz, 5*W) <= self.initial | {self.target}
        stats['individual moves'] += 1

    def external(self):
        return [sum(a >> i & 1 for a in self.values[S:]) for i in range(3)]

    def adjust(self, i, total, exact=None):
        # Freeze the other two bits at every completed group update.
        need = total-self.external()[i]
        assert 0 <= need <= S
        if exact is not None:
            goals = [a >> i & 1 for a in exact[:S]]
        else:
            goals = [int(j < need) for j in range(S)]
        for j, bit in enumerate(goals):
            val = self.values[j]
            target = (val & ~(1 << i)) | (bit << i)
            for _ in range((target-val)*self.delta % 8):
                self.tick(j)
        assert self.xyz[i] == total

    def enter(self):
        for i, lo in enumerate(self.external()):
            # Monotone change of one coordinate to silence. Preserve the actual
            # individual bits on already correct groups.
            dest = silent(self.xyz[i], lo)
            for j in range(S):
                if self.xyz[i] == dest:
                    break
                increasing = int(self.xyz[i] < dest)
                if self.values[j] >> i & 1 != increasing:
                    inc = (2*increasing-1)*(1 << i)
                    for _ in range(inc*self.delta % 8):
                        self.tick(j)
            assert self.xyz[i] == dest
        for i, lo in enumerate(self.external()):
            self.adjust(i, centre(lo, self.target))
        self.active = True


def experiment():
    n = S+8
    a = [rng.randrange(8) for _ in range(n)]
    b = [rng.randrange(8) for _ in range(n)]
    # Sometimes start or end inside a live region.
    for z in [a, b]:
        if rng.randrange(2):
            pos = rng.choice([pitch, 2*pitch, 3*pitch])
            z[:] = [7]*pos+[0]*(n-pos)
    target = rng.randrange(labels)
    path, reverse = Path(a, target, -1), Path(b, target, 1)
    path.enter()
    reverse.enter()
    prior = path.log[:]
    for j in range(S, n):
        # Arbitrarily many full turns, here two to four.
        for _ in range((a[j]-b[j]) % 8 + 8*rng.randrange(2, 5)):
            path.tick(j)
        for i, lo in enumerate(path.external()):
            path.adjust(i, centre(lo, target))
    for i, val in enumerate(reverse.xyz):
        path.adjust(i, val, reverse.values)
    assert path.values == reverse.values
    assert all(path.steps[j]+reverse.steps[j] <= 7*(6+6+3*8+3) for j in range(S))
    for j in rng.sample(range(S), 5):
        for _ in range(8):
            path.tick(j)
    path.active = False
    path.initial = reverse.initial
    for j in reversed(reverse.log):
        path.tick(j)
    assert path.values == b
    assert len(prior) <= 42*S
    stats['endpoint runs'] += 1


for _ in range(24):
    experiment()
print(dict(stats))
