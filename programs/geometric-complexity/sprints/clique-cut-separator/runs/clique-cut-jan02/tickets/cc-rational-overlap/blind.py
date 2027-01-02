"""Exact finite checks of hidden signs, interpolation and a physical comparison family."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod
from random import Random
from rigid import base
from slice import g, total, trade


def sign(t):
    return int(t > 0)-int(t < 0)


def survival():
    checks = errors = 0
    # The form (sum z_a)^2 on the singleton coordinates of a single group.
    # A selected slot e_0 is replaced by e_0 - sigma_0 sigma_a e_a.
    for l in range(4, 14):
        failure = 0
        for sigma in product((-1, 1), repeat=l):
            good = []
            for i in range(1, l):
                v = -sigma[0]*sigma[i]
                assert sigma[0]+v*sigma[i] == 0
                if 1+v:
                    good.append(i)
            if len(good) < 2:
                failure += 1
            else:
                i, j = good[:2]
                assert (1-sigma[0]*sigma[i])*(1-sigma[0]*sigma[j]) == 4
            checks += 1
        assert failure == 2*l
        assert Q(failure, 2**l) <= 4*Q(3, 4)**(l-1)
        errors += failure
    return checks, errors


def micro():
    tests = 0
    l = 4
    for sigma in product((-1, 1), repeat=2*l):
        for u, v in product((-1, 1), repeat=2):
            x = [a*(u if i < l else v) for i, a in enumerate(sigma)]
            for i in range(2*l):
                for j in range(2*l):
                    # Constant and singleton replacements in one group.
                    if i != j and i//l == j//l:
                        assert x[i] == sigma[i]*sigma[j]*x[j]
                        assert 1 == sigma[i]*sigma[j]*x[i]*x[j]
                        tests += 2
                        for k in range(2*l):
                            if k not in (i, j):
                                assert x[i]*x[k] == sigma[i]*sigma[j]*x[j]*x[k]
                                tests += 1
    return tests


def interpolation():
    # A varying fiber for each outer coordinate. Evaluate outside the original grid.
    def extend(values, t):
        return sum(y*prod(Q(t-j, i-j) for j in values if j != i) for i, y in values.items())

    def f(x, y):
        return (3*x-2*y)**3 + 2*x*y-11*y+1

    cnt = 0
    for T in combinations(range(8), 4):
        for v in (-100, 0, 10, 200):
            data = {i: extend({j+i: f(i, j+i) for j in T}, v) for i in T}
            for u in (-33, 1, 112):
                assert extend(data, u) == f(u, v)
                cnt += 1
    return cnt


def physical():
    r, l, m = 18, 3, 3
    n = 3*r
    rng = Random(58731)
    H = 1 << 256
    mark = {0, 1}
    blocks = [(set(), set()) for _ in range(m)]
    for i in range(m):
        for a in range(l):
            sig = rng.randrange(2)
            j = 2+2*(i*l+a)
            blocks[i][sig].add(j)
            blocks[i][1-sig].add(j+1)
    F = set(range(2+2*m*l, n))
    f, h = sorted(F)[:2]
    Z = {e: H*v for e, v in base(r, F, mark, blocks).items()}
    # Add independent tight masks through one and two markers and through literals.
    for _ in range(400):
        a = rng.choice([0, 1])
        b = rng.choice([j for j in range(2+2*m*l) if j != a])
        A = sorted([a, b]+rng.sample(sorted(F), r-2))
        w = rng.randrange(H)
        for e in combinations(A, 2):
            Z[e] += w
    neg = {e: rng.randrange(H, 2*H) for e in Z}
    cuts = {x: mark.union(*(block[b] for b, block in zip(x, blocks)))
            for x in product((0, 1), repeat=m)}

    # Fixed real-valued tests simulated exactly by integer coefficients.
    edges = sorted(Z)
    a = [rng.randrange(-9, 10) for e in edges]
    b = [rng.randrange(-9, 10) for e in edges]

    def signature(Y):
        P = [Y[e]+neg[e] for e in edges]
        N = [neg[e] for e in edges]
        tests = [sum(s*x+t*y for s, t, x, y in zip(a, b, P, N)),
                 sum(s*x*y+t*(x-y)**2 for s, t, x, y in zip(a, b, P, N)),
                 sum(s*(x-y)**3+t*x*y*y for s, t, x, y in zip(a, b, P, N))]
        return tuple(map(sign, tests))

    ref = signature(Z)
    assert all(ref)
    cnt = 0
    for t in product((-1, 0, 1), repeat=m):
        active = [min(B[int(z > 0)]) for z, B in zip(t, blocks) if z]
        delta = total((1, trade(0, 1, f, h)),
                      *((-1, trade(0, j, f, h)) for j in active),
                      *((1, trade(i, j, f, h)) for i, j in combinations(active, 2)))
        Y = total((1, Z), (1, delta))
        assert min(Y.values()) > 0 and signature(Y) == ref
        assert all(sum(w for e, w in delta.items() if i in e) == 0 for i in range(n))
        for word, S in cuts.items():
            read = sum(w for (i, j), w in delta.items() if i in S and j in S)
            assert read == g(sum(i in S for i in active))
            cnt += 1
    # One dedicated filler pair per possible monomial, at one common bit.
    reserved = iter(sorted(F))
    keys = [()]+[(i,) for i in range(m)]+list(combinations(range(m), 2))
    pads = {I: (next(reserved), next(reserved)) for I in keys}
    shift = 1 << 71
    for t in product((-1, 0, 1), repeat=m):
        chosen = {i: min(blocks[i][int(v > 0)]) for i, v in enumerate(t) if v}
        adj = {}
        for I, pad in pads.items():
            if any(i not in chosen for i in I):
                continue
            labels = ([0, 1] if not I else [0] if len(I) == 1 else [])
            labels += [chosen[i] for i in I]
            update = trade(*labels, *pad)
            assert not set(adj).intersection(update)
            adj.update({e: v*(-1)**len(I) for e, v in update.items()})
        assert all(sum(v for e, v in adj.items() if i in e) == 0 for i in range(n))
        for e, v in adj.items():
            assert abs(v) == 1
            w = ((Z[e]+neg[e]) if v > 0 else neg[e])//H*H
            assert w ^ (w+shift) == shift
        for S in cuts.values():
            val = sum(v for (i, j), v in adj.items() if i in S and j in S)
            assert val == g(sum(i in S for i in chosen.values()))
    return cnt, ref


def sizes():
    count = 0
    for l in (128, 192, 256, 512, 1024):
        R = 2*l*l
        d = comb(3*R, 2)
        w = 3*R*d*d*(d-1)  # rigorous lower bound from H0 and the scale
        D = l//16
        assert 2**D * Q(3, 4)**(l//2) < Q(1, 2**(l//10))
        logT = 4*d*(2*d).bit_length()
        # Upper bound from the displayed interpolation estimate.
        exponent = 2*d*(D+1)*(logT+l+20*(d*D).bit_length())+10*D*d.bit_length()
        assert exponent < min(w//8, R**6)
        assert w > 4*R**6
        count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("signed restrictions, two-fresh failures", *survival())
    print("copy replacements, extrapolations", micro(), interpolation())
    print("physical readings, stable test signs", *physical())
    print("width budgets", sizes())
