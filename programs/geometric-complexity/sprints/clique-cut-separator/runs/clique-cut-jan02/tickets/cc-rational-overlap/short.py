"""Exact length-threshold and strict-loss controls for globally complemented terms."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from slice import Grid, block_pairs, evaluate, g, moments, total, trade, transfer


def level(r, k):
    return Q(2*(k-r), (r-2)*k*(k-3))


def share(r, k):
    return Q((k-2)*r*(r-1), (r-2)*k*(k-1))


def face(r, k, a):
    return r*g(a)+(k-a)*(a-1)+a*(2-a)


def bounds():
    faces = readings = levels = 0
    for r in range(3, 61):
        for k in range(r+1):
            for a in range(k+1):
                val = face(r, k, a)
                assert val >= 0
                assert (val == 0) == ((k, a) in ((r, 0), (2, 2)) or r == k == a == 3)
                faces += 1
        peak = Q(1, (r-1)*(2*r-5))
        for k in range(r+1, 121):
            t, rho = level(r, k), share(r, k)
            assert 0 < t <= peak <= Q(1, 2)
            assert (t == peak) == (k == 2*r-2)
            assert (0 < rho < 1) or (rho == 1 and k == 4 and r == 3)
            A = Q(k-2, r-2)
            assert (1-t)*face(r, k, 0)+t*face(r, k, k) == 0
            assert (1-t/2)*face(r, k, 0)+(t/2)*face(r, k, k) < 0
            levels += 1
            if k <= 32 or k in (2*r-2, 120):
                for m in range(k+1):
                    avg = 1-Q(m*r, k)+Q(comb(m, 2)*comb(r, 2), comb(k, 2))
                    assert (1-t)*g(m)+t*g(k-m) == A*avg+(1-rho)*comb(m, 2)
                    readings += 1
    return faces, levels, readings


def literal_replay():
    cnt = 0
    for r in range(3, 7):
        k = 7
        t, A = level(r, k), Q(k-2, r-2)
        for bits in product((0, 1), repeat=k):
            short = sum(g(sum(bits[i] for i in S)) for S in combinations(range(k), r))
            pairs = sum(g(2-bits[i]-bits[j]) for i, j in combinations(range(k), 2))
            assert ((1-t)*g(sum(bits))+t*g(k-sum(bits)) ==
                    A*short/comb(k, r)+(1-share(r, k))*pairs)
            cnt += 1
    return cnt


def parity():
    answers = []
    cnt = 0
    for b in (0, 1):
        law = {frozenset(2*i+v for i, v in enumerate(x)): Q(1, 4)
               for x in product((0, 1), repeat=3) if sum(x) % 2 == b}
        Y = moments(law, 9)[1]
        answers.append(Y)
        for r in (3, 4):
            rho = share(r, 5)
            W = {}
            A = Q(3, r-2)
            for mask, w in law.items():
                for S in combinations(sorted(mask | {9, 10}), r):
                    W[S] = W.get(S, 0)+w*A/comb(5, r)
            assert sum(W.values()) == A
            for i, j in combinations(range(11), 2):
                mass = sum(w for S, w in W.items() if i in S and j in S)
                required = sum(w for M, w in law.items() if {i, j} <= M | {9, 10})
                assert mass == rho*required
                cnt += 1
    assert answers[0] == answers[1]
    return cnt


def block_tests():
    def profile(Y):
        x, y, z = Y
        return 4*x+10*y, 5*y+9*z

    tie, half, free = (block_pairs(Q(a, 2)) for a in (4, 3, 5))

    def mix(p, a, b):
        return tuple((1-p)*x+p*y for x, y in zip(a, b))

    models = [(tie, tie), (free, mix(Q(1, 2), tie, block_pairs(Q(3))))]
    for b in (0, 1, 37, 257, 2048):
        f = Q(1, 1 << b)
        models.append((mix(f, tie, half), mix(f/2, tie, block_pairs(Q(1)))))
    ok = miss = 0
    for i, (Y, Z) in enumerate(models):
        assert profile(Y) == profile(Z)
        for r in range(3, 7):
            passes = min(y-share(r, 7)*z for y, z in zip(Y, Z)) >= 0
            assert passes == (i != 2 or r <= 4)
            if passes:
                ok += 1
            else:
                miss += 1
    # Direct shorter marginals when the comparison with genuine 5-masks fails.
    exact = {
        5: [(6, (1, 2, 2)), (1, (2, 2, 1)), (7, (1, 3, 1))],
        6: [(5, (1, 3, 2)), (2, (2, 3, 1))],
    }
    for r, atoms in exact.items():
        A = Q(5, r-2)
        Z = sum(w for w, _ in atoms)
        target = [Q(3, 2), Q(7, 2), Q(2)]
        assert all(sum(v) == r for w, v in atoms)
        for i, a in enumerate(target):
            assert Q(sum(w*v[i] for w, v in atoms), Z) == a*r/7
            assert A*sum(w*comb(v[i], 2) for w, v in atoms)/Z <= a*(a-1)/2
            for j, b in enumerate(target[:i]):
                assert A*sum(w*v[i]*v[j] for w, v in atoms)/Z <= a*b
    return ok, len(exact)


def four_bits():
    grid = Grid(5, [(1, 2), (2, 1)])
    diff = trade(*grid.markers[:2], *grid.fill[:2])
    tests = 0
    for x, S in grid.cuts.items():
        Y = total((1, grid.H), *((grid.B**11, grid.unit(i, 1-b)) for i, b in enumerate(x)))
        src, B = transfer(5, Y)
        assert evaluate(src, S) == 0
        for sign in (-1, 1):
            Y1 = total((1, Y), (sign, diff))
            dest, B1 = transfer(5, Y1)
            assert evaluate(dest, S) == 20*sign
            assert B == B1 and src[()] == dest[()]
            for r in range(3, 7):
                # At the threshold all changes can be paid by reversed pairs alone.
                tau = share(r, 7)
                for e, d in dest.items():
                    if len(e) == 2:
                        v = d-tau*src[e]
                        assert v >= 0 and (v-(1-tau)*src[e]) == 20*sign*diff.get(e, 0)
                tests += 1
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("faces, thresholds, readings", *bounds())
    print("subset replay, parity mixed", literal_replay(), parity())
    print("blocks by reference, by counts", *block_tests())
    print("neighbors including genuine tie reference", four_bits())
