"""Adversary whose terminal transcripts admit short piecewise-linear lifts."""
from bisect import bisect
from collections import deque
from itertools import product
from random import Random
from gaps import Transcript, costs, response, width


def allocate(a, b, x, y, loss):
    """Preferred quota a, other b. Child widths x <= y."""
    assert a > 0 and b > 0 and a+b == x+y+loss
    if x+loss <= a:
        return (x, 0, 0), (a-loss-x, b, None), False
    assert 0 <= a-loss < x <= y
    return (0, x, 1), (a-loss, y-a+loss, None), True


class Adversary(Transcript):
    def __init__(self, L, n, b):
        super().__init__(L)
        assert L % 8 == 0 and L >= 128*n and 1 <= b <= 2*n-1
        self.n, self.b = n, b
        self.reserve = ((b+1)//2, b//2)
        self.jobs = None
        self.force = None
        self.phase = 0
        self.failed = 0

    def inspect(self, i, j):
        p, q = costs(j-i, self.colours[j]-self.colours[i])
        assert p+q <= 2
        return p, q, width(j-i-1)

    def begin_phase(self, a, b):
        assert min(a, b) > 0
        if self.phase:
            assert 2*(a+b) <= self.initial
        self.phase += 1
        self.initial = a+b
        self.prefer = int(b > a)

    def start(self):
        self.jobs = {}
        available = self.left[0]
        for i, j in zip(self.sites, self.sites[1:]):
            _, _, w = self.inspect(i, j)
            a = min(available, w)
            sig = int(available == 0)
            available -= a
            if 0 < a < w:
                sig = None
                self.begin_phase(a, w-a)
            self.jobs[i] = a, w-a, sig
        assert available == 0
        self.audit()

    def audit(self):
        assert self.force is None
        total = [0, 0]
        defects, mixed, zones, prev = 0, 0, 0, -1
        for i, j in zip(self.sites, self.sites[1:]):
            p, q, w = self.inspect(i, j)
            a, b, sig = self.jobs[i]
            assert a+b == w and min(a, b) >= 0
            total[0] += a
            total[1] += b
            if sig is None:
                assert a*b > 0
                mixed += 1
            else:
                assert (b, a)[sig] == 0
                defects += (q, p)[sig]
                zones += int(prev != sig)
            prev = sig
        assert mixed <= 1 and total == self.left
        assert zones <= 2+4*self.phase
        assert defects <= 3*128*self.n+6*self.phase
        assert self.phase <= self.H.bit_length()

    def split(self, i, y, j, loss):
        a, b, sig = self.jobs.pop(i)
        widths = [width(y-i-1), width(j-y-1)]
        keys = [i, y]
        assert a+b == sum(widths)+loss
        if sig is not None:
            for key, w in zip(keys, widths):
                self.jobs[key] = (w, 0, 0) if sig == 0 else (0, w, 1)
            return
        if widths[0] > widths[1]:
            widths.reverse()
            keys.reverse()
        prefer = self.prefer
        f, g = (a, b) if prefer == 0 else (b, a)
        small, large, failed = allocate(f, g, *widths, loss)
        self.failed += int(failed)
        for key, (x, z, kind) in zip(keys, (small, large)):
            if kind is None and not x:
                kind = 1
            u, v = (x, z) if prefer == 0 else (z, x)
            self.jobs[key] = u, v, None if kind is None else kind ^ prefer
            if kind is None and (failed or 2*(u+v) <= self.initial):
                self.begin_phase(u, v)

    def read(self, y):
        if y in self.colours:
            return self.colours[y]
        if self.jobs is None:
            ans = super().read(y)
            if sum(self.losses) == 128*self.n:
                self.start()
            return ans
        k = bisect(self.sites, y)
        i, j = self.sites[k-1:k+1]
        if self.force is None:
            sig = self.jobs[i][2]
            charge = self.prefer if sig is None else sig
        else:
            charge = self.force
        x, loss = response(y-i, j-y, self.colours[j]-self.colours[i], charge)
        self.left[charge] -= loss
        assert all(a >= b for a, b in zip(self.left, self.reserve))
        self.colours[y] = (x+self.colours[i]) % 3
        self.sites.insert(k, y)
        if self.force is None:
            self.split(i, y, j, loss)
            for side in range(2):
                if self.left[side] == self.reserve[side]:
                    self.audit()
                    self.force = 1-side
                    break
        return self.colours[y]

    def realize(self, D):
        assert -self.reserve[1] <= D <= self.reserve[0]
        if self.jobs is None or self.force is not None:
            z = super().lift(D)
        else:
            self.audit()
            z = [0]
            delta = -D
            for i, j in zip(self.sites, self.sites[1:]):
                a, b, _ = self.jobs[i]
                p, _, _ = self.inspect(i, j)
                change = max(-a, min(b, delta))
                delta -= change
                val = i-j+p+3*(a+change)
                for k in range(j-i):
                    z.append(z[-1]+(1 if val > 0 else -1)*(k < abs(val)))
            assert delta == 0
        assert z[0] == 0 and z[-1] == -3*D
        assert all((z[i]+2) % 3 == label for i, label in self.colours.items())
        assert max(map(abs, z)) <= self.H//2-13*self.n
        steps = [y-x for x, y in zip(z, z[1:])]
        assert set(steps) <= {-1, 0, 1}
        runs = 1+sum(x != y for x, y in zip(steps, steps[1:]))
        assert runs <= 1000*self.n+20*self.H.bit_length()+10
        return z, runs


def orders(H):
    sites = list(range(1, H))
    yield sites
    yield sites[::-1]
    yield sorted(sites, key=lambda x: (x % 3, x))
    yield sorted(sites, key=lambda x: (x % 2, -x))
    yield sorted(sites, key=lambda x: abs(2*x-H))
    yield sorted(sites, key=lambda x: -abs(2*x-H))
    todo = deque([(0, H)])
    medians = []
    while todo:
        l, r = todo.popleft()
        if l+1 < r:
            y = (l+r)//2
            todo.extend(((l, y), (y, r)))
            medians.append(y)
    yield medians
    rng = Random(H+302924)
    for _ in range(2):
        rng.shuffle(sites)
        yield list(sites)
    yield None


def run(n, L, samples, t, order):
    H = 9*L
    b = min(2*n-1-t, width(H-1-samples))
    tree = Adversary(L, n, b)
    options = list(range(1, H)) if order is None else None
    k = 41
    for i in range(samples):
        y = options.pop(k % len(options)) if order is None else order[i]
        c = tree.read(y)
        k = (k*53 + 119*c + y) % H
        assert c == tree.read(y)
    walks = [tree.realize(D)[1] for D in range(-(b//2), (b+1)//2+1)]
    return tree, walks


def main():
    configs = runs = frozen = failures = peak = 0
    for n, L in ((1, 128), (2, 512), (4, 1024), (2, 2048)):
        H = 9*L
        for order in orders(H):
            for r, t in ((1, 0), (H//2, 0), (H-1-3*n, 0), (H-3, n-1), (H-2, 0)):
                tree, sizes = run(n, L, r, t, order)
                configs += 1
                runs += len(sizes)
                frozen += int(tree.force is not None)
                failures += tree.failed
                peak = max(peak, *sizes)
    print(configs, "transcripts,", runs, "walks,", frozen, "frozen",
          failures, "opposite allocations, max", peak, "runs")
    sizes = 0
    for a, b, loss in product(range(1, 40), range(1, 40), range(2)):
        for x in range((a+b-loss)//2+1):
            y = a+b-loss-x
            p, q, failed = allocate(a, b, x, y, loss)
            assert p[0]+q[0]+loss == a and p[1]+q[1] == b
            assert not failed or y <= b
            sizes += 1
    print(sizes, "quota allocations")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
