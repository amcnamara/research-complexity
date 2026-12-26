"""Exact two- and three-child tests of the scalar estimate construction."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import prod

Z, ONE = F(0), F(1)
M, R, B = 6, 4, 10
DELTA = F(1, 2**(2*B+6)*(128*R**3)**M)
TINY = F(1, 2**800)
GRID = 16*M
stats = {"floor": 0, "flat": 0, "joins": 0, "scaled": 0}


def round_pair(x):
    if not x:
        return Z, Z
    if x < DELTA:
        stats["floor"] += 1
        return Z, DELTA
    a = x.numerator.bit_length()-x.denominator.bit_length()
    u = F(2)**a
    if u > x:
        u /= 2
    j = x*GRID//u
    lo = j*u/GRID
    return lo, (lo if lo == x else (j+1)*u/GRID)


def energy(slots):
    # The pair (w,x) denotes the real amplitude sqrt(w) x.
    assert all(w >= 0 for w, _ in slots)
    return sum((w*x*x for w, x in slots), Z)


@dataclass
class Entry:
    raw: F
    lo: F
    hi: F
    z: F
    slots: list


def scalar(x):
    assert 0 <= x <= 1
    return Entry(x, x, x, Z, [(ONE, ONE)])


def join(terms):
    stats["joins"] += 1
    s, u, raw = (sum((c*prod(getattr(i, field) for i in kids)
                      for c, kids in terms), Z) for field in ("lo", "hi", "raw"))
    assert s <= raw <= u and raw <= 1
    f, h = round_pair(s)[0], round_pair(u)[1]
    d = h-f
    if not d:
        stats["flat"] += 1
        length = 3 + sum((1 << len(kids))-1 +
                         (1 << (len(kids)-1))*sum(len(a.slots) for a in kids)
                         for _, kids in terms)
        a = scalar(raw)
        a.slots += [(Z, Z)]*(length-1)
        return a
    obs = [((s-f)/d, ONE, []), ((h-u)/d, Z, [(ONE, ONE)])]
    for c, kids in terms:
        assert 0 <= c <= 1
        for mask in range(1, 1 << len(kids)):
            p, v, loss = c/d, ONE, []
            for j, a in enumerate(kids):
                if mask >> j & 1:
                    p *= a.hi-a.lo
                    loss.extend((w, x*v) for w, x in a.slots)
                    v *= a.z
                else:
                    p *= a.lo
            assert energy(loss) == 1-v*v
            obs.append((p, v, loss))
    assert sum(p for p, _, _ in obs) == 1
    z = sum(p*v for p, v, _ in obs)
    assert f+d*z == raw
    out = []
    for p, v, loss in obs:
        out.append((p, v-z))
        out.extend((p*w, x) for w, x in loss)
    assert energy(out) == 1-z*z
    return Entry(raw, f, h, z, out)


def run(bits):
    # Hidden tag guesses global parity. A support test also uses bit 0.
    # Before the root both tag guesses are carried. In the branch of
    # the accepted tag the source has two coordinates per child.
    guesses = [t for t in (0, 1) if t == sum(bits) % 2 and (t or not bits[0])]
    if not guesses:
        return 0, 0
    assert len(guesses) == 1
    t, = guesses
    scale = prod(F(2)**((2*t-1)*(i+1)*400*bit) for i, bit in enumerate(bits))
    # The data below already divide out the matching inside scale.
    leaves = [[scalar(ONE), scalar([Z, TINY, F(1, 3), ONE][(i+t+2*b)%4])]
              for i, b in enumerate(bits)]
    pair = list(product(*leaves[:2]))
    mid = [join(list(zip(cs, pair))) for cs in
           [(F(1, 2), F(1, 8), Z, F(1, 8)), (TINY, Z, F(1, 7), F(1, 3))]]
    triples = list(product(mid, *leaves[2:]))
    cs = [F(1, 2), TINY, Z, F(1, 21), F(1, 13), F(1, 11), Z, F(1, 9)]
    top = join(list(zip(cs, triples)))
    d = top.hi-top.lo
    restored = [(scale*(top.lo-d), ONE), (scale*d/2, 1+top.z)]
    restored.extend((scale*d*w/2, y) for w, y in top.slots)
    a, b, c, e = [p[1].raw for p in leaves]
    u = F(1, 2)+b/8+a*b/8
    v = TINY+a/7+a*b/3
    exact = scale*(u/2+TINY*u*e+u*c*e/21+v/13+v*e/11+v*c*e/9)
    assert F(1, 2**B) <= exact/scale <= 2**B
    assert energy(restored) == exact
    return 1, len(restored)


def gauges():
    # Exhaust interior choices, including a state with zero maximum.
    # For each outgoing state divide the raw source by the inside
    # scale before maximizing, not by a separate per-bit constant.
    tags = [(F(2)**900, [ONE, TINY, Z]), (F(2)**(-900), [TINY, ONE, Z])]
    states = [[v*q for v in vs] for q, vs in tags]
    b = [max(row[i]/q for row, (q, _) in zip(states, tags)) for i in range(3)]
    for d in (2, 3):
        js = list(product(range(3), repeat=d))
        for local in (TINY, ONE, 1/TINY):
            for coeff in ([F(1+j, 5) for j in range(len(js))], [Z]*len(js)):
                def evaluate(xs):
                    return sum(c*prod(states[q][i] for q, i in zip(xs, inds))
                               for c, inds in zip(coeff, js))
                runs = list(product(range(2), repeat=d))
                denom = lambda xs: local*prod(tags[i][0] for i in xs)
                top = max(evaluate(xs)/denom(xs) for xs in runs)
                norm = [(c*prod(b[i] for i in inds)/(top*local) if top else Z)
                        for c, inds in zip(coeff, js)]
                assert all(0 <= x <= 1 for x in norm)
                for xs in runs:
                    out = sum(c*prod(tags[q][1][i] for q, i in zip(xs, inds))
                              for c, inds in zip(norm, js))
                    assert out <= 1 and out*top*denom(xs) == evaluate(xs)
                    stats["scaled"] += 1


if __name__ == "__main__":
    gauges()
    yes, size = zip(*(run(b) for b in product(range(2), repeat=4)))
    assert 0 < sum(yes) < 16 and stats["floor"] > 0
    assert len({s for s in size if s}) == 1
    print("words", len(yes), "accepted", sum(yes), "aligned slots", max(size), stats)
