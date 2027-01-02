"""Direct guard block, strict ordered cuts and incompatible event tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'cc-design-asymmetric'))
import guard as g


def families(prefix, rest):
    if prefix:
        yield prefix
    if len(prefix) < 4:
        for x in sorted(rest):
            yield from families(prefix+(x,), {y for y in rest if y > x
                                                and not g.compatible(x, y)})


def readings(W, h, z, M):
    # Everything here is read from the displayed array including the guard row.
    assert M*h[g.yes] == W and h[g.no]+h[g.yes] == W
    v = {i: M*z[g.pair(i, g.yes)] for i in g.bits}
    tests = 0
    worst = 0
    for A in families((), set(v)):
        value = sum(v[i] for i in A)
        assert g.cut(h, z, W, [g.no, *A])*M == W-value
        worst = max(worst, value)
        tests += 1
    return tests, worst-W


def order(y, n):
    H = 2*sum(y.values())
    D = [sum(v for e, v in y.items() if i in e) for i in g.labels]
    return Q(H-sum(v*a for v, a in zip(D, n))+
             sum(v*(n[i]*n[j]-min(n[i], n[j])) for (i, j), v in y.items()), H)


def example():
    # Uniform within the classes of sizes 1,3,5. All numbers in units of 1/1500.
    classes = [0]+[1]*3+[2]*5
    table = {(0, 1): 60, (0, 2): 24, (1, 1): 0, (1, 2): 148, (2, 2): 198}
    y = Counter({(i, j): table[classes[i], classes[j]] for i, j in g.pairs})
    assert sum(y.values()) == 4500
    assert min(1500-150*i-400*j-630*k+60*i*j+24*i*k+148*j*k+198*comb(k, 2)
               for i, j, k in product(range(2), range(4), range(6))) == 114
    return y


def aligned_tests(y, h, z, W):
    tests = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                counts = [a]+[b]*3+[c]*5
                aligned = [x for x in g.anchor if
                           (x-g.anchor[0])//g.K < counts[(x-g.anchor[0]) % g.K]]
                assert Q(g.cut(h, z, W, aligned), W) == order(y, counts)
                for t in (1, 2):
                    shifted = [x for x in g.anchor if
                               ((x-g.anchor[0])//g.K+t*(x-g.anchor[0])) % g.R0
                               < counts[(x-g.anchor[0]) % g.K]]
                    # The physical label stride is a multiple of the number of slots.
                    assert g.cut(h, z, W, aligned) <= g.cut(h, z, W, shifted)
                    tests += 1
    return tests


def main():
    base = g.background()
    M = sum(base.values())
    baseline = g.core(base)
    cancel = Counter({e: (1 << 130)+i for i, e in enumerate(g.pairs)})
    tests = 0
    for y, n, target in (
            (g.block(0), [3]*3+[0]*6, 0),
            (g.block(1), [3]*3+[0]*6, Q(-1, 8 << 80)),
            (example(), [0]+[3]*3+[1]*5, Q(-1, 150))):
        W, h, z = g.encode(y+cancel, cancel, baseline, M)
        assert (W, h, z) == g.encode(y, Counter(), baseline, M)
        assert max(W, max(z.values())).bit_length() < comb(3*g.R, 2)
        families_count, excess = readings(W, h, z, M)
        assert Q(excess, W) == (Q(1, 8 << 80) if y == g.block(1) else 0)
        cyclic = [g.register[0, 1][1], g.register[0, 2][2], g.register[1, 2][1]]
        if y == g.block(1):
            assert Q(g.cut(h, z, W, [g.no, *cyclic])*M, W) == target
        tests += aligned_tests(y, h, z, W)
        S = [x for x in g.anchor if (x-g.anchor[0])//g.K < n[(x-g.anchor[0]) % g.K]]
        assert order(y, n) == Q(g.cut(h, z, W, S), W) == target
        print('incompatible families, ordered value, mean',
              families_count, target, Q(sum(h[x] for x in S), W))

    # Two T labels instead of three. A violating event family must appear.
    weak = Counter({(i, j): (90 if j <= 2 else 20) if i == 0 else
                    (0 if j <= 2 else 185) if i <= 2 else 132 for i, j in g.pairs})
    assert sum(weak.values()) == 4500
    W, h, z = g.encode(weak, Counter(), baseline, M)
    assert readings(W, h, z, M)[1] > 0
    print('alignment comparisons', tests, 'and a failed local test')



def two_classes(r, a, b, table):
    """Guard triangle tests and all paths of the nested-count certificate."""
    aa, ab, bb = table
    x, y = ((a-1)*aa+b*ab)/(r-1), (a*ab+(b-1)*bb)/(r-1)
    for i, j, k in product((0, 1), repeat=3):
        p, q, t = (x, y)[i], (x, y)[j], (x, y)[k]
        u, v, w = table[i+j], table[i+k], table[j+k]
        assert min(1-p-q+u, p-u, q-u, u, 1-p-q-t+u+v+w, p-u-v+w) >= 0
    # State = previous two counts and totals over earlier positions.
    states = {(a, b, 0, 0): Q(1)}
    for step in range(r):
        new = {}
        for (last_a, last_b, used_a, used_b), value in states.items():
            for i, j in product(range(last_a+1), range(last_b+1)):
                singleton = i*x+j*y
                pairs = (i*(used_a-step)*aa+(i*used_b+j*used_a)*ab+j*(used_b-step)*bb)
                update = value-singleton/r+pairs/(r*(r-1))
                key = (i, j, used_a+i, used_b+j)
                if key not in new or update < new[key]:
                    new[key] = update
        states = new
    return min(states.values())


def larger():
    sys.path.insert(0, str(HERE.parents[3]))
    from controls import block_pairs
    r = 5
    good, bad, free = (block_pairs(t) for t in (Q(2), Q(3, 2), Q(5, 2)))
    assert two_classes(r, 5, 10, good) == 0
    assert two_classes(r, 5, 10, free) == 0
    # Endpoint signs imply every intervening dyadic result by linearity.
    assert two_classes(r, 5, 10, bad) == Q(-1, 8)
    print('five-slot ordered minima 0, 0, -1/8')


if __name__ == '__main__':
    main()
    larger()
