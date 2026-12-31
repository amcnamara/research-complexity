"""Exact arithmetic for the supplied price maps, without a target circuit."""

from fractions import Fraction as F
from itertools import combinations, product
from random import Random

from slice_check import Run


class Corrected(Run):
    """Allow a different operation, canceling three types of intermediate signals."""
    def hinge(self, v, name=""):
        val = super().hinge(v, name)
        if name in ("edge", "move", "monitor"):
            self.out[-1] = 0
            return 0
        return val


def coords(bits):
    xs = list(bits)
    return [(i,) for i in xs] + list(combinations(xs, 2))


def pair(i, j):
    return (min(i, j), max(i, j))


def cap(run, w, h, size):
    b = {i: w[pair(i, h)] for i in range(size) if i != h}
    pos = {i: run.hinge(b[i]) for i in b}
    d = run.hinge(w[h,] + sum(pos.values()))
    new = {i: run.low(pos[i], d) for i in b}
    w[h,] = d - sum(new.values())
    for i in b:
        w[pair(h, i)] = new[i] - run.low(pos[i] - b[i], d)


def margins(run, w, z, size, p):
    b = {i: w[pair(i, z)] for i in range(size) if i != z}
    pos = {i: run.hinge(b[i]) for i in b}
    sp = sum(pos.values())
    sn = sp - sum(b.values())
    a = w[z,]
    return [
        (-a - sp + pos[j], a + b[j] - sn + pos[j] - b[j])
        for j in range(p)
    ]


def shift(run, w, n, m, L):
    p, z = n // 2, n
    mass = {(i, j): run.hinge(-w[i, j] - L, "edge")
            for i, j in combinations(range(n), 2) if i < p}
    total = sum(mass.values())
    threshold = total
    for j, (u, v) in enumerate(margins(run, w, z, m, p)):
        outside = sum(f for e, f in mass.items() if j not in e)
        threshold = run.low(threshold, run.high(outside, 2*total - run.low(u, v)))
    D = run.hinge(threshold)
    moved = 0
    for (i, j), f in mass.items():
        delta = run.hinge(f - D - L, "move")
        moved += delta
        w[z,] += delta
        w[i, z] -= delta
        w[j, z] -= delta
        w[i, j] += delta
    return moved, total + moved


def transfer(run, w, n, m):
    for j, (a, b) in enumerate(margins(run, w, n, m, n // 2)):
        pos, neg = run.hinge(a), run.hinge(b)
        u, v = run.low(pos, 2 * neg), run.low(neg, 2 * pos)
        w[n,] += u
        w[j, n] -= u + v
        w[j,] += v


def full(run, n, m, raw):
    w = raw.copy()
    p = n // 2
    L = run.hinge(w[p,])
    for h in range(n+1, m):
        cap(run, w, h, m)
    _, X = shift(run, w, n, m, L)
    transfer(run, w, n, m)
    cap(run, w, n, m)
    f = L - run.hinge(L - X, "monitor")
    group = coords(range(p+1, n))
    w.update(zip(group, run.send_all(L, f, [w[e] for e in group])))
    count = ((m-n)*(3*m-2) + 2*(p*n-p*(p+1)//2)
             + 2*(m-1) + 7*p + 4 + 6*len(group))
    assert len(run.out) == count
    return w, X


def center(j, n, m):
    w = dict.fromkeys(coords(range(m)), 0)
    for i in range(n, m):
        w[i,] = -4**(i-n) - (F(1, 8) if i > n else 0)
        if j is not None:
            w[j, i] = 2**(i-n+1)
        for h in range(n, i):
            w[h, i] = -2**(1+i+h-2*n)
    if j is not None:
        w[j,] = -1
    for i in range(n):
        if i != j:
            w[i, n] = F(1+i, 100*m*m)
            if j is not None:
                w[pair(i, j)] = -w[i, n]
    return w


def on_slice(n, m, v):
    w = dict.fromkeys(coords(range(m)), 0)
    w[n//2,] = 1
    for t, e in enumerate(coords(range(n//2+1, n))):
        w[e] = v if t % 2 else -v
    return w


def centers_and_choices(n=8, m=17):
    p = n // 2
    probes = []
    for j in [None] + list(range(p)):
        run = Run()
        w, X = full(run, n, m, center(j, n, m))
        assert not any(w.values()) and (X > 0) == (j is not None)
        probes.append(run)
    ix = {i for i, tag in enumerate(run.names) if tag in ("edge", "move")}
    monitor = run.names.index("monitor")
    count = 0
    for s in range(2, p+1):
        for ids in combinations(range(1, p+1), s):
            for extra in [(), (0,)]:
                chosen = [probes[i] for i in ids + extra]
                hit = {i for i in ix if sum(q.gaps[i] > 0 for q in chosen) == 1}
                assert len(hit) == 2*s*(n-s)
                # Restore everything except one forced bank hinge, with either monitor.
                tests = [set(), {monitor}]
                for i in sorted(hit):
                    tests.extend([ix - {i}, (ix - {i}) | {monitor}])
                for restored in tests:
                    vectors = []
                    for v in (F(-1, 4), 0, F(1, 4)):
                        trial = Run(chosen, restored)
                        w, X = full(trial, n, m, on_slice(n, m, v))
                        assert X <= -1 and trial.single & ix == hit - restored
                        vectors.append((w, trial.out + trial.gaps))
                    assert vectors[0][0] == vectors[1][0] == vectors[2][0]
                    assert all(x + z == 2*y for x, y, z in zip(*(b for _, b in vectors)))
                    count += 1
    # One active probe with the wrong monitor already collapses the slice.
    for probe in probes[1:]:
        a = full(Run([probe], {monitor}), n, m, on_slice(n, m, F(1, 4)))
        b = full(Run([probe], {monitor}), n, m, on_slice(n, m, F(-1, 4)))
        assert a == b and a[1] <= -1
    rng = Random(729)
    corrected = 0
    for s in range(len(probes) + 1):
        for chosen in combinations(probes, s):
            raw = dict.fromkeys(coords(range(m)), 0)
            raw.update({e: F(rng.randrange(-40, 41), 5) for e in coords(range(n))})
            w, X = full(Corrected(chosen), n, m, raw)
            assert X == 0 and w == raw
            corrected += 1
    print(f"{corrected} internal-correction tests returned the unchanged child input")
    print(f"{len(probes)} centers, {count} adaptive slice tests and {p} monitor omissions passed")


def two_scores(w, n, bits):
    # Compare only the two scores in a fixed fiber. All other bits are fixed.
    common = sum(w[i,] * b for i, b in enumerate(bits))
    common += sum(w[i, j] * bits[i] * bits[j] for i, j in combinations(range(n), 2))
    return common, common + w[n,] + sum(w[i, n]*bits[i] for i in range(n))


def local_price_checks():
    n = 4
    m = n + 1
    rng = Random(928)
    moved = 0
    num = 0
    for j in range(480):
        w = {e: rng.randrange(-8, 9) for e in coords(range(m))}
        if j % 2:
            w[n,] = -50
            w[j % 2, n] = 100
            w[j % 2, 2] = -9
            w[2,] = -1
        w1 = w.copy()
        amount, _ = shift(Run(), w1, n, m, max(w[2,], 0))
        moved += amount > 0
        w2 = w1.copy()
        transfer(Run(), w2, n, m)
        w3 = w2.copy()
        cap(Run(), w3, n, m)
        for bits in product((0, 1), repeat=n):
            vals = [max(two_scores(t, n, bits)) for t in (w, w1, w2, w3)]
            assert len(set(vals)) == 1
            num += 1
    assert moved >= 100
    print(f"{num} conditional two-slot comparisons passed, {moved} nonzero shifts")


if __name__ == "__main__":
    local_price_checks()
    centers_and_choices()
