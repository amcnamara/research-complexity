"""Exact finite controls for observed wires, tensor interpolation and absolute sums."""
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ge-unary-sparse-cost"))
from slice import route, fall


def atom(size, c, word):
    r = word.bit_count()
    return F(fall(c, r)*fall(size-c, size-r), factorial(size))


def layer(size, c, terminal, interpolate):
    # The clearing factor z(8-z) belongs to the left layer. For the last
    # link the kernel is frozen at z=2 even though c varies.
    def cleared(t, x):
        z = 2 if terminal else 2+t
        mass = atom(size, t, x)
        return mass*z*(8-z), mass

    if not interpolate:
        return [cleared(c, a) for a in range(2**size)]
    nodes = list(range(-size-(0 if terminal else 2), 1))
    weights = [prod(F(c-y, x-y) for y in nodes if x != y) for x in nodes]
    return [tuple(sum(w*cleared(t, a)[j] for w, t in zip(weights, nodes))
                  for j in (0, 1)) for a in range(2**size)]


def signatures():
    # Average over one actual block on eight wires. Observe one inner bit
    # and a final bit. Keep the joint counts needed for the degree-one kernel.
    single, pair = Counter(), Counter()
    for p in permutations(range(8)):
        src = route(p)[-2][1]
        single[src, p[0]] += 1
        for pos, a in enumerate(p):
            pair[src, p[0], pos, a] += 1
    sig = {}
    for x in {3+4*i for i in range(16)} | set(range(16)):
        def key(a, b):
            return (x >> a & 1)*2 + (x >> b & 1)
        count = [0]*4
        dots = [[0]*8 for _ in range(4)]
        for (a, b), w in single.items():
            count[key(a, b)] += w
        for (a, b, pos, j), w in pair.items():
            if x >> j & 1:
                dots[key(a, b)][pos] += w
        for y in {sum(3 << (2*j) for j in range(4) if b >> j & 1) for b in range(16)}:
            def entry(k):
                dot = sum(t for pos, t in enumerate(dots[k]) if y >> pos & 1)
                return count[k], 7*(8*dot-x.bit_count()*y.bit_count()*count[k])
            sig[x, y] = [entry(k) for k in range(4)]
            assert sum(v for v, _ in sig[x, y]) == factorial(8)
            assert sum(v for _, v in sig[x, y]) == 0
    return sig


def joint(sig, interpolate):
    # Two main links and the terminal. Carry all 4^3 observation words.
    c = [F(3), F(5, 2), F(9, 4)]
    prev = {(): [F(1)]*8}
    for i, t in enumerate(c):
        cells = layer(3 if not i else 4, t, i == 2, interpolate)
        z = 2 if i == 2 else 2+t
        denom = z*(8-z)*factorial(8)
        after = {}
        for read, weights in prev.items():
            for k in range(4):
                vals = []
                for b in range(1 if i == 2 else 16):
                    y = 3 if i == 2 else sum(3 << (2*j) for j in range(4) if b >> j & 1)
                    total = 0
                    for a, (w, (r, s)) in enumerate(zip(weights, cells, strict=True)):
                        x = a if i == 2 else 3+4*a
                        lo, hi = sig[x, y][k]
                        total += w*(r*lo+s*hi)
                    vals.append(total/denom)
                after[read+(k,)] = vals
        prev = after
    return {w: v[0] for w, v in prev.items()}


def sign_control():
    weights = [F(1, 2)]*3+[F(-1, 2)]
    signs = [sum(w*(-1)**((j & i).bit_count()) for i, w in enumerate(weights))
             for j in range(4)]
    assert signs == [1, 1, 1, -1]
    assert sum(map(abs, weights)) == 2
    print("two-bit marginal", weights, "signs", signs)


if __name__ == "__main__":
    sign_control()
    sig = signatures()
    exact = joint(sig, False)
    assert exact == joint(sig, True)
    assert len(exact) == 64 and sum(exact.values()) == 1
    print("joint wire cells", len(exact), "variation", sum(map(abs, exact.values())))
    print("negative cells", sum(v < 0 for v in exact.values()))
