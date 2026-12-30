"""Test the repeated reductions (27)-(28) on the two-payload tape."""

from itertools import combinations

from modes import (ETA, L, Model, N, Q, W, hinges, norm, larger, run,
                   tests, top, truth, zrank)


class Repeated(Model):
    def __init__(self, k):
        self.k = k
        super().__init__(True)

    def four(self):
        # Override just the call schedule. Retain every original signed
        # evaluation, mask, charge, and full table on the same chart.
        x = self.x
        self.H0 = norm(x[:-L])
        self.H = larger(self.H0, norm(x[-L:]))
        self.silent.update(hinges(self.tape))
        r = [0*self.H]*W
        self.history = [r]
        self.samples = []
        saved = []
        for h in reversed(range(1, self.k+1)):
            eps = ETA/(16*W*h)
            samples = []
            for j in range(h+1):
                offsets = [a-b+((i+1)*j*eps)*self.H
                           for i, (a, b) in enumerate(zip(x, r))]
                samples.append(self.original(offsets+x[W:]))
            self.samples.append(samples)
            for a, b in zip(samples, samples[1:]):
                g, d = self.candidate((1/eps)*(b-a))
                saved.append(g)
                r = [s+t for s, t in zip(r, d)]
            self.history.append(r)
        self.last = self.original([a-b for a, b in zip(x, r)]+x[W:])
        return top([self.last]+saved)


def prices(k):
    # The first case has one too many perfect ties. The second has the
    # same price pattern with a unique winner at the lowest name.
    for gap in [0, Q(1, 2048)]:
        yield [-256, -150, gap]+[0]*k+[-100]*(5-k)+[24]*24+[3]*L
    for chosen in combinations(range(2, W), k):
        for gap in [0, Q(1, 31)]:
            yield [-256, -150]+[gap*i if i in chosen else -100 for i in range(2, W)]+[24]*24+[3]*L
    yield from list(tests())[::7]


def check(k):
    g = Repeated(k)
    q = k*(k+1)//2
    assert len(g.calls) == q+k+1 and len(g.private_sites) == q
    rows, refs = [], []
    levels = [0]*k
    for idx, x in enumerate(prices(k)):
        vals, bits, ray, grad, u, v = run(g.tape, x, g.out, g.gaps, 231+idx)
        modes = truth(x, ray)
        best, _, word = modes[0]
        assert vals[g.out.key] == best
        assert [grad.get(i, 0) for i in range(N)] == [int(i in word) for i in range(N)]
        H = vals[g.H.key]
        if idx in (0, 1):
            assert vals[g.last.key] == best and vals[g.history[-1][2].key] == 0
            assert all(vals[a.key] > 0 for a in g.history[-1][3:3+k])
            if idx == 1:
                assert g.calls[-1].intersection(u.keys() | v.keys())
        if idx < 4 or idx % 23 == 9:
            refs.append(bits)
        if not vals[g.H0.key] or modes[k][0] > best-ETA*H:
            continue
        rows.append((grad, u, v))
        assert vals[g.last.key] < best
        assert not g.silent.intersection(u.keys() | v.keys())
        for j, (old, new) in enumerate(zip(g.history, g.history[1:])):
            if any(t == best and vals[old[w[0]].key] == 0 for t, _, w in modes):
                # Some previously unsuppressed close name gets at least H/8.
                levels[j] += 1
                assert any(t > best-ETA*H and vals[old[w[0]].key] < H/8
                           and vals[new[w[0]].key]-vals[old[w[0]].key] >= H/8
                           for t, _, w in modes)
    assert all(levels)
    ranks, _ = zrank(g.tape, g.gaps, rows, refs, N, L)
    print('k', k, len(g.calls), 'calls,', len(g.gaps), 'hinges,', idx+1,
          'values and gradients,', len(rows), 'covered,', len(refs),
          'references, ranks', ranks, 'rounds with uncharged winner', levels)


if __name__ == '__main__':
    check(3)
    check(4)
