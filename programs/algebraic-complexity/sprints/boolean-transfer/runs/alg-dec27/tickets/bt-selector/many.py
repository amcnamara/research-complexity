"""Checks for the fallback on more addresses. Standard library only."""
from functools import lru_cache, reduce
from itertools import product
from operator import xor
from random import Random

from pair import bit, degree, span, spaces
from three import assign, possible, preferred


def patterns():
    # At most eleven distinct profiles. Repetition cannot create a new
    # conflict and only increases intersection dimensions and participation.
    states = [(len(w).bit_length()-1, p) for w in spaces(2)
              for p in {preferred(w, i, j) for i, j in product(range(2), repeat=2)}]
    assert len(states) == 11
    blocked = []
    for choice in range(1 << 11):
        keep = [s for i, s in enumerate(states) if (choice >> i) & 1]
        if not possible([s[1] for s in keep]):
            active = [r for r, _ in keep if r]
            blocked.append((len(active), sum(active)))
    assert min(a for a, r in blocked) == 3 and min(r for a, r in blocked) == 5
    assert (3, 5) in blocked
    return len(blocked)


@lru_cache(None)
def charts(n):
    bases = spaces(n)
    return bases, list(bases)


def transition(rng, n, c, r):
    bases, choices = charts(n)
    # Ports A and B, with linear parts a and b and unrelated offsets on z.
    while True:
        a, b = rng.sample(range(1, 1 << n), 2)
        plane = span([a, b])
        eligible = [w for w in choices if len(plane & w) == (1 << r)]
        if eligible:
            w = rng.choice(eligible)
            break
    c1, c2 = [[rng.getrandbits(1) for _ in range(1 << c)] for _ in range(2)]
    offsets = {a: c1, b: c2, a ^ b: [x ^ y for x, y in zip(c1, c2)]}
    chart = [a, b]
    for e in rng.sample(range(n), n):
        if 1 << e not in span(chart):
            chart.append(1 << e)
    inv = {assign(chart, v): v for v in range(1 << n)}
    assert len(inv) == (1 << n)
    # Choose two independent nonzero directions u,t. When only one
    # belongs to w, keep that one as a free stored input.
    if r == 1:
        t = next(iter((w & plane) - {0}))
        u = rng.choice(sorted(plane - w))
    else:
        u, t = rng.sample(sorted(plane - {0}), 2)
    codes = {(bit(u, v), bit(t, v), val >> 2): v for val, v in inv.items()}
    assert len(codes) == (1 << n)
    # Make an odd projected table on (z,w), remembering one lift per point.
    lifts = {(z, assign(bases[w], v)): v
             for z, v in product(range(1 << c), range(1 << n))}
    yes = {name for name in lifts if rng.getrandbits(1)}
    if len(yes) % 2 == 0:
        yes.symmetric_difference_update([next(iter(lifts))])
    side = rng.getrandbits(1)
    if r == 2:
        side = reduce(xor, (bit(u, lifts[z, j]) ^ offsets[u][z] for z, j in yes))
    stored = int(r != 0)
    cols = [inv[1 << i] for i in range(2, n)]
    after = {assign(cols, m) for m in w}
    assert len(after) << r == len(w)
    # Exhaust every new input, including both values of a retained bit.
    # Check all reconstructed linear forms against their common slopes.
    observed, targets = {}, {}
    for z, y, residual in product(range(1 << c), range(1 << stored), range(1 << (n-2))):
        p = side ^ offsets[u][z]
        q = y if stored else 0
        v = codes[p, q, residual]
        x0 = codes[p, q, 0]
        label = (z, y, tuple(bit(d, residual) for d in sorted(after)))
        old = (z, assign(bases[w], v))
        assert observed.setdefault(label, old) == old
        assert targets.setdefault(old, label) == label
        ports = {m: bit(m, v) ^ h[z] for m, h in offsets.items()}
        assert ports[u] == side
        if u == a ^ b:
            assert ports[a] & ports[b] == (1 ^ side) & ports[a]
        else:
            assert ports[a] & ports[b] == side & ports[u ^ a ^ b]
        assert v == x0 ^ inv[residual << 2]
        for form in bases[w]:
            assert bit(form, v) == bit(form, x0) ^ bit(assign(cols, form), residual)
    assert len(observed) == len(targets) == len(lifts) >> (r == 2)
    assert len(yes & targets.keys()) & 1
    return degree(offsets[u]) > 1


def triple_block(k):
    # Scalar selector among three disjoint monomials of length k.
    # Address 11 gets their XOR. Test the claimed maximum pair degree.
    def f(x):
        a, b, c = (int(((x >> (k*i)) & ((1 << k)-1)) == (1 << k)-1) for i in range(3))
        s, t = x >> (3*k) & 1, x >> (3*k+1) & 1
        return a ^ (s & (a ^ b)) ^ (t & (a ^ c))
    cube = range(1 << (3*k+2))
    assert degree(f(x) for x in cube) == k+1
    assert degree(f(x) & f(x ^ (1 << (3*k))) for x in cube) == 2*k+1


if __name__ == "__main__":
    print("blocking subsets of the eleven states", patterns())
    rng = Random(774)
    for r in range(3):
        trials = [transition(rng, n, c, r)
                  for n in range(2, 6) for c in range(4) for _ in range(60)]
        print("rank", r, "total", len(trials), "nonlinear offsets", sum(trials))
    for k in range(1, 6):
        triple_block(k)
    print("five three-block degree gaps checked")
