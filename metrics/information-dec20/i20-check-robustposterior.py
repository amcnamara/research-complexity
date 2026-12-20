"""Exact price and capacity test on skew signed interpolation with an omitted state."""
from fractions import Fraction as F
from itertools import product


def row(p):
    return (1-p, p, F(0))


def mix(weights, rows):
    return tuple(sum(w*x for w, x in zip(weights, col, strict=True))
                 for col in zip(*rows, strict=True))


def l1(x, y):
    return sum(abs(a-b) for a, b in zip(x, y, strict=True))


def trial(bits):
    a, b = F(1, 4), F(3, 4)
    m = 16
    tau, tiny, h, edge = F(1, 16), F(1, 2**bits), F(1, 256), F(7, 64)
    cap = F(1, m)
    bulk = 1-tiny-h-edge
    pi = [tiny, bulk, edge, h]
    clean = [row(a), row(b), row(0), (0, 0, 1)]
    actual = [row(a+a), row(b-a*tiny/bulk), *clean[2:]]
    assert mix(pi, clean) == mix(pi, actual)
    sample = [0]+[1]*(m-1)
    anchors = [actual[i] for i in sample]
    d = [l1(x, y) for x, y in zip(clean, actual)]
    avg, delta = sum(d[i] for i in sample)/m, sum(x*y for x, y in zip(pi, d))
    assert avg <= delta+tau and delta == tiny

    # Exact feasibility in twice the symmetric hull. With both values
    # present there is one pair of aggregate coefficients. With just
    # one available the coefficient must be 1 by the row sum.
    def covered(i, mask):
        if i == 3:
            return False
        available = {j for j, on in zip(sample, mask) if on}
        if available != {0, 1}:
            return i in available
        u = (b-clean[i][1])/(b-a)
        return abs(u)+abs(1-u) <= 2

    # Use the same coefficients against every binary price vector.
    coeff = [[F(1)]+[F(0)]*(m-1), [F(0)]+[F(1, m-1)]*(m-1),
             [F(3, 2)]+[-F(1, 2*(m-1))]*(m-1), [F(0)]*m]
    for i in range(3):
        assert mix(coeff[i], [clean[j] for j in sample]) == clean[i]
        assert sum(map(abs, coeff[i])) <= 2
    loads = mix(pi, [[abs(c)/2 for c in cs] for cs in coeff])
    assert loads[0] > cap
    worst = excess = F(0)
    for left, right in product([0, 1], range(m)):
        # The m-1 repeated anchors are exchangeable in both tests.
        mask = [left]+[1]*right+[0]*(m-1-right)
        miss = sum(p for i, p in enumerate(pi) if not covered(i, mask))
        worst = max(worst, miss-1+sum(mask)*cap)
        excess = max(excess, sum(w*(v-cap) for w, v in zip(mask, loads)))
    assert worst == cap-tiny <= tau
    assert 0 < excess == loads[0]-cap <= worst-h
    clipped = [[c*min(F(1), cap/v) for c, v in zip(cs, loads)] for cs in coeff]
    kept = mix(pi, [[abs(c)/2 for c in cs] for cs in clipped])
    assert max(kept) == cap and sum(loads)-sum(kept) == excess
    residuals = [l1(x, mix(cs, anchors)) for x, cs in zip(actual, clipped)]
    loss = sum(p*y for p, y in zip(pi, residuals))
    assert loss <= delta+h+2*excess+2*avg <= delta+2*tau+2*avg
    assert residuals[-1] == 1
    # Maximize tests separately for each prefix, including the hidden state.
    signs = list(product((-1, 1), repeat=3))
    for x, cs, err in zip(actual, clipped, residuals):
        y = mix(cs, anchors)
        assert err == max(sum(w*(p-q) for w, p, q in zip(s, x, y)) for s in signs)
    print(bits, "bits, subset defect, excess, true error", *map(float, (worst, excess, loss)))


if __name__ == "__main__":
    for n in [12, 100, 1000, 4096]:
        trial(n)
