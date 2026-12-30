"""Check (10)-(15) on the complete two-mode, one-pair length chart."""
from itertools import product
from random import Random

from replay import Wire, forward, larger, switches, top

# Prices are [endpoints, two offsets, two (X,Y) pairs, four interior C].
# The three centers have different winners. rho is the positive first
# endpoint price. Nonzero ray neighborhoods of radius 500/30 are disjoint.
CENTERS = (
    [1, -1000, -1000, -1000] + [0]*8 + [33, -7, 19, 4],
    [1, -1000, 1000, -1000, 1000, -500, -500, 1000] + [0]*4 + [2, -17, 3, 6],
    [1, -1000, -1000, 1000] + [0]*4 + [-500, 1000, 1000, -500, -3, 9, 14, -1],
)


def words(a, c):
    zero = 0*a[0]
    yield a[0], None
    yield a[1], None
    for k in range(2):
        start = 4 + 4*k
        x = [zero]+a[start:start+2]
        y = [zero]+a[start+2:start+4]
        for i, j in product(range(3), repeat=2):
            cell = 2*(i-1)+j-1 if i*j else None
            yield a[2+k]+x[i]+y[j]+(c[cell] if i*j else zero), cell


def optimum(price):
    scores = sorted(words(price[:12], price[12:]), key=lambda v: -v[0])
    value, cell = scores[0]
    return value, cell, value-scores[1][0]


def norm(wires):
    return top(larger(w, -1*w) for w in wires)


def clip(residuals, h):
    pairs, out = [], []
    for d in residuals:
        plus, minus = (d+h).pos(), (d-h).pos()
        pairs.append((plus.key, minus.key))
        out.append(plus-h-minus)
    return pairs, out


def original(a, c):
    # Two different signed orders with identical outputs and opposite
    # coefficients. This deliberately includes true reconvergence.
    scores = [v for v, _ in words(a, c)]
    return 2*top(scores)-top(scores[::-1])


def design(endpoint):
    tape = []
    a = [Wire(tape, 'x', i) for i in range(12)]
    c = [Wire(tape, 'x', i+12) for i in range(4)]
    zero = 0*a[0]
    if endpoint:
        m = larger(a[0], a[1])
        u0 = top(score for score, _ in list(words(a, [zero]*4))[2:])
        h = (u0+3*norm(c)-m).pos()
        pairs, out = clip(c, h)
        return tape, m+(original(a, out)-m).pos(), [pairs]

    rho = a[0].pos()
    correction = zero
    table = c[:]
    labels = []
    for center in CENTERS:
        _, winner, margin = optimum(center)
        assert margin > 500
        residuals = [w-v*rho for w, v in zip(c, center[12:])]
        u = -500*rho+30*norm(w-v*rho for w, v in zip(a, center[:12]))
        h = (u+32*norm(residuals)).pos()
        pairs, clipped = clip(residuals, h)
        labels.append(pairs)
        for j in range(4):
            delta = clipped[j]-residuals[j]
            table[j] = table[j]+delta
            if j == winner:
                correction = correction-delta
    return tape, original(a, table)+correction, labels


def probes():
    yield [0]*16
    for center in CENTERS:
        # The second-to-last offset below is partial clipping, H = 12 < 16.
        for u in (0, 1, 15, 16, 17):
            yield center[:12]+[x+d for x, d in zip(center[12:], [u, -u, 1, -1])]
    for bits in product((-1, 1), repeat=4):
        yield CENTERS[0][:12]+list(bits)
    rng = Random(33)
    for _ in range(400):
        yield [rng.randint(-1000, 1000) for _ in range(16)]
    for _ in range(40):
        yield [rng.randint(-1, 1) for _ in range(16)]


def check(endpoint):
    tape, out, labels = design(endpoint)
    gaps = {g: i for g, (op, i, _) in enumerate(tape) if op == 'h'}
    rows = [(x, forward(tape, x), optimum(x)) for x in probes()]
    for _, values, (v, _, _) in rows:
        assert values[out.key] == v
    refs = [(i, c[:12]+[v+(-1)**j for j, v in enumerate(c[12:])])
            for i, c in enumerate(CENTERS)]
    if endpoint:
        refs = [(0, CENTERS[0][:12]+list(bits)) for bits in product((-1, 1), repeat=4)]
    comparisons, changes = 0, 0
    for i, ref in refs:
        _, old, margin = optimum(ref)
        assert margin > 0
        vals = forward(tape, ref)
        policy = {g: int(vals[a] > 0) for g, a in gaps.items()}
        chosen = []
        for plus, minus in labels[i]:
            assert policy[plus] == policy[minus]
            chosen.append(minus if policy[plus] else plus)
        slopes = []
        for j in range(4):
            ray = [0]*16
            ray[12+j] = 1
            vals = forward(tape, ray, policy)
            slopes.append({g: vals[a] for g, a in gaps.items() if vals[a]})
        for _, current, (_, winner, margin) in rows:
            if not margin:
                continue  # value test only on true ties
            z, grad = switches(tape, current, out, policy)
            for j, slope in enumerate(slopes):
                assert grad.get(12+j, 0) == (winner == j)
                observed = {g: w*slope[g] for g, w in z.items() if g in slope}
                delta = int(winner == j)-int(old == j)
                assert observed == ({chosen[j]: delta} if delta else {})
                comparisons += 1
                changes += bool(delta)
    print("endpoint" if endpoint else "prescribed", len(gaps), "hinges,",
          len(rows), "values,", len(refs), "references,", comparisons,
          "individual derivative decompositions,", changes, "nonzero")


if __name__ == "__main__":
    check(False)
    check(True)
