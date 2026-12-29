"""Finite checks of the layered unary examples, using integer labels 2*i + sign."""
from itertools import product
from typing import NamedTuple


class Layers(NamedTuple):
    sign: tuple
    alpha: tuple
    beta: tuple
    gamma: tuple

    def live(self, z):
        return z % 2 == self.sign[z // 2]

    def targets(self):
        zs = (self.alpha[self.beta[b]] for b in self.gamma)
        return tuple(z // 2 if self.live(z) else None for z in zs)

    def records(self):
        n, m, k = len(self.sign), len(self.alpha), len(self.beta)
        c, d = 0, 1
        x = range(2, 2 + 2*n)
        r = range(x.stop, x.stop + n)
        t = range(r.stop, r.stop + m)
        w = range(t.stop, t.stop + k)
        y = range(w.stop, w.stop + 2*n)
        # Each pair is (wire or constant zero, complement).
        zero = (None, 0)
        select = [(r[0] if self.live(z) else d, 0) for z in range(2*n)]
        s = ([(r[0], 1), zero] +
             [(i, int(self.live(z))) for z, (i, _) in enumerate(select)] +
             [(c, 0)] * n + [(x[a], 0) for a in self.alpha] +
             [(t[b], 0) for b in self.beta] +
             [(r[z // 2] if self.live(z) else d, 0) for z in range(2*n)])
        p = ([(r[0], 0), zero] + select + [(w[b], 0) for b in self.gamma] +
             [(y[a], 0) for a in self.alpha] + [zero] * (k + 2*n))
        assert len(s) == len(p) == 2 + 5*n + k + m
        return s, p


def evaluate(records, v):
    return sum((((v >> i) & 1) ^ neg) << j
               for j, (i, neg) in enumerate(records) if i is not None)


def kind(h):
    n = len(h)
    if h.count(None) > 1:
        return None
    missing = set(range(n)) - set(h)
    if len(missing) != h.count(None):
        return None
    complete = [next(iter(missing)) if t is None else t for t in h]
    v, seen = 0, set()
    while v not in seen:
        seen.add(v)
        v = complete[v]
    return int(None in h) if len(seen) == n else None


def check(x, exhaustive=False):
    colour = kind(x.targets())
    assert colour is not None
    s, p = x.records()
    u = evaluate(s, 0)
    assert u & 1 and evaluate(p, 0) == evaluate(p, u) == 0
    if exhaustive:
        candidates = range(1 << len(s))
    else:
        # Each tail must be in the image of the predecessor. Enumerate just
        # the assignments to the distinct input names read by its records.
        wires = sorted({i for i, _ in p if i is not None})
        candidates = {evaluate(p, sum(b << i for b, i in zip(bits, wires)))
                      for bits in product(range(2), repeat=len(wires))}
    edges = {}
    for a in candidates:
        b = evaluate(s, a)
        if evaluate(p, b) == a:
            edges[a] = b
    tails, heads = set(edges), set(edges.values())
    assert len(heads) == len(tails)
    assert 0 in tails - heads
    endpoints = (tails ^ heads) - {0}
    assert {a & 1 for a in endpoints} == {colour}
    assert (len(tails), len(endpoints)) == ((2, 1) if colour else (4, 3))
    v = edges[u]
    if colour:
        assert edges == {0: u, u: v}
    else:
        r = u ^ v
        assert edges == {0: u, u: v, v: r ^ edges[r], r: edges[r]}
        assert len(tails | heads) == 6
    return colour


def census(n, m, k, exhaustive=False):
    counts = [0, 0, 0]
    for values in product(product(range(2), repeat=n),
                          product(range(2*n), repeat=m),
                          product(range(m), repeat=k),
                          product(range(k), repeat=n)):
        x = Layers(*values)
        if kind(x.targets()) is None:
            counts[2] += 1
        else:
            counts[check(x, exhaustive)] += 1
    print((n, m, k), "blue, red, outside cycle pair", counts)
    return counts


def move(values, i, v):
    return values[:i] + (v,) + values[i+1:]


def transcript(x):
    # One predicate per row per list. The second and third masks use
    # earlier replies and the final beta test can detect the beta change.
    one = (x.sign, tuple(z // 2 for z in x.alpha),
           tuple(a % 2 for a in x.beta), tuple(b % 2 for b in x.gamma))
    two = (tuple(z % 2 == one[0][z // 2] for z in x.alpha),
           tuple(a % 2 == one[0][0] for a in x.beta),
           tuple(b % 2 == one[2][0] for b in x.gamma))
    three = (tuple(two[0][a] for a in x.beta),
             tuple(b % 2 == two[1][0] for b in x.gamma))
    return one, two, three


def switch():
    # n = 2. All addresses initially live, including unused ones.
    original = Layers((0, 1), (3, 0, 0), (0, 1, 0), (0, 1))
    first = original._replace(alpha=move(original.alpha, 2, 1))
    intact = first._replace(beta=move(first.beta, 2, 2))
    broken = intact._replace(gamma=move(intact.gamma, 0, 2))
    ref, early, last, alt = map(transcript, (original, first, intact, broken))
    assert ref[0] == early[0] and ref[1] != early[1]
    assert early[:2] == last[:2] and early[2] != last[2]
    assert last == alt
    assert [check(x, True) for x in (original, first, intact, broken)] == [0, 0, 0, 1]
    s, p = intact.records()
    for i in range(len(intact.gamma)):
        other = intact._replace(gamma=move(intact.gamma, i, 2))
        assert check(other, True) == 1
        q, v = other.records()
        assert q == s
        assert sum(a != b for a, b in zip(p, v)) == 1
        assert [a[1] for a in p] == [a[1] for a in v]
    print("successive changes and every single break passed")


if __name__ == "__main__":
    census(1, 2, 2, True)
    census(2, 2, 2, True)
    census(2, 3, 3)
    census(3, 3, 3)
    switch()
