"""Finite checks for mixing.md and moments.md. Requires pinned faces.py in Git."""

from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from pathlib import Path
from subprocess import check_output
from types import ModuleType


def overlap():
    tests = 0
    for r in range(2, 14):
        for k in range(1, r):
            for fixed in range(14-r):
                a = fixed+k
                for j in range(1, a+1):
                    # Count intersections with a fixed k-set by direct enumeration
                    # of possible sizes and their hypergeometric multiplicities.
                    count = comb(r, k)
                    v = 1+comb(a, j)
                    probs = [(Q(comb(k, l)*comb(r-k, k-l), count),
                              Q(1+comb(fixed+l, j), v)) for l in range(k+1)]
                    assert sum(p for p, x in probs) == 1
                    assert sum(p*x*x for p, x in probs) <= sum(p*x for p, x in probs)
                    assert sum(p*x for p, x in probs) <= Q(1, v)+(1-Q(k*(r-k), a*r))**j
                    tests += 1
    return tests


def sums(m):
    return [(2*i-m, Q(comb(m, i), 2**m)) for i in range(m+1)]


def pairing():
    tests = 0
    for v in range(1, 6):
        u = 2*v*v
        for d in range(1, 9):
            mean = sum(prob*x**d for x, prob in sums(u))
            if d % 2:
                assert mean == 0
            else:
                h = d//2
                ways = prod(range(1, d, 2))
                assert ways*prod(u-i for i in range(h)) <= mean <= ways*u**h
            # Condition on the shared signs. The other two sums are independent.
            for w in range(v+1):
                shared = 2*w*w
                private = sums(u-shared)
                cov = sum(p*sum(q*(x+y)**d for y, q in private)**2
                          for x, p in sums(shared))-mean**2
                assert 0 <= cov <= prod(range(1, 2*d, 2))*shared*u**(d-1)
                tests += 1
    return tests


def score():
    m2, m4, m6, m8 = (2**i * prod(range(1, 2*i, 2)) for i in range(1, 5))
    assert 8*m2-m4-2 == 2
    assert m8-16*m6+68*m4-288*m2+4 == 4
    tests = 0
    for v in range(1, 50):
        for s in range(-2*v*v, 2*v*v+1, 2):
            a = 8*s*s*v*v-s**4-2*v**4
            assert min(a-16*s*v**3, a+16*s*v**3) <= -2*v**4
            assert 8*s*s*v*v+s**4+2*v**4+abs(16*s*v**3) <= 82*v**8
            tests += 1
    return tests


def laws(d):
    u = [81**i for i in range(d+1)]
    prior = [Q(1, 9**(i*i)) for i in range(d+1)]
    def lift(i, z):
        return prod(Q(z-t, u[i]-t) for t in u if t != u[i])
    c = [sum(p*lift(i, -t) for p, t in zip(prior, u))/prior[i]
         for i in range(d+1)]
    assert max(map(abs, c)) <= Q(5, 3)
    for a in range(d+1):
        assert sum(p*t**a*(z-(-1)**a) for p, t, z in zip(prior, u, c)) == 0
    classes = {True: [], False: []}
    for i, j in product(range(d+1), repeat=2):
        for s, t in product((1, -1), repeat=2):
            p = (3+s*c[j]+t*c[i]+s*t*c[i]*c[j])/12
            assert p >= Q(1, 54)
            mass = 2*p*prior[i]*prior[j]/sum(prior)**2
            classes[s == t == 1].append((mass, s*u[i], t*u[j]))
    for rows in classes.values():
        assert sum(p for p, x, y in rows) == 1
    for a, b in product(range(d+1), repeat=2):
        left, right = [sum(p*x**a*y**b for p, x, y in rows)
                       for rows in classes.values()]
        assert left == right >= 1
    return (d+1)**2


def inversion(n):
    reject = [(7, -1)]*3+[(-1, 7)]*3+[(-5, -5)]*2
    assert [sum(x**a*y**b for x, y in reject) for a, b in [(1, 0), (0, 1), (1, 1)]] == [8]*3
    scores = [(1, 1) if x.bit_count() % 2 == 0 else reject[(5*x+x//8) % 8]
              for x in range(1 << n)]
    tests = 0
    for x in range(1 << n):
        active = [0, 0]
        total = [0, 0]
        u = x
        while True:
            y = u
            while True:
                for i in (0, 1):
                    mult = (scores[y][i]-1)//2
                    active[i] += abs(mult)
                    total[i] += (-1)**((u ^ y).bit_count())*mult
                tests += 1
                if not y:
                    break
                y = (y-1) & u
            if not u:
                break
            u = (u-1) & x
        assert max(active) <= 4*3**x.bit_count()
        assert tuple(2*t+1 for t in total) == scores[x]
        assert all(z > 0 for z in scores[x]) == (x.bit_count() % 2 == 0)
    return tests


def geometry():
    rev = "a86f577887c6d02b338950c60c9ac9fdab2d8405"
    path = ("programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/"
            "tickets/bit-few-faces/faces.py")
    source = check_output(["git", "show", rev+":"+path],
                          cwd=Path(__file__).resolve().parent)
    board = ModuleType("geometry")
    exec(compile(source, path, "exec"), board.__dict__)
    tests = 0
    for row in product((-1, 0, 1), repeat=3):
        m = 4
        grid = board.empty(m)
        w = len(grid)-1
        expected = {(w-1, 0, 0): 1}
        for i, sign in enumerate((row+(0,))*3+(1, 1)):
            if sign:
                y = 4*i+2
                bit = int(sign > 0)
                grid[y][w], grid[y+1][w] = bit, 1-bit
                expected[w-1, y, 0] = -sign
                expected[w, y, 1] = sign
        faces, boxes, ports = board.inspect(grid)
        assert faces == expected
        assert len(faces) == 6*sum(map(abs, row))+5
        assert len(faces) == ports[1, 0]+ports[2, 0]
        assert set(boxes) == {(1, 0), (2, 0)}
        assert 2*boxes[2, 0]-1 == 3*(2*sum(row)+1)
        for x, y, _ in faces:
            assert ((x >= w) == (boxes[x//(w//2), y//(w//2)] > 0)) == (sum(row) >= 0)
        tests += 1
    return tests


if __name__ == "__main__":
    print("overlap bounds", overlap(), "pairing bounds", pairing())
    print("rejecting score tests", score())
    print("matched moments", sum(laws(d) for d in range(1, 7)))
    print("nested choices", inversion(8), "seam boards", geometry())
