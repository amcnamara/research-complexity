"""Finite checks of the three-step comparison, including signed address lookups.

Run at the repository root. No random test draws, floating point or working
tree imports. The earlier test is retrieved as published at REV.
"""
from fractions import Fraction
from hashlib import sha256
from itertools import product
from subprocess import check_output

REV = "bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699"
OLD = ("programs/geometric-complexity/sprints/simultaneous-linear-queries/"
       "runs/queries-dec31/tickets/slq-check-address/stress.py")
DIGEST = "b858d1beef2a55ed483a0e68e86646e3f8ce4835b79c062f551d6145d813c8e9"


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def neg(x):
    return tuple(-s for s in x)


def sign_words(d):
    return tuple(product((-1, 1), repeat=d))


def kernel(x, y):
    d = len(x)
    same = sum(a == b for a, b in zip(x, y, strict=True))
    return 2 * (1 << same) + (1 << (d-same))


def paths():
    # Enumerate all minority placements. Reverse the middle step for the
    # endpoint convention. The starting cell has lower corner all ones.
    total = 0
    for d in range(1, 6):
        words = sign_words(d)
        for x in words:
            start = tuple(1 + int(s < 0) for s in x)
            counts = dict.fromkeys(words, 0)
            for placement in product(range(3), repeat=d):
                pos = start
                for k in range(3):
                    y = tuple(-s if j == k else s for s, j in zip(x, placement))
                    pos = tuple(a+b for a, b in zip(pos, y))
                    assert all(0 <= a <= 3 for a in pos)
                    counts[neg(y) if k == 1 else y] += 1
                assert pos == tuple(1 + int(s > 0) for s in x)
                total += 1
            assert all(t == kernel(x, y) for y, t in counts.items())
        # All quadratic forms follow by polarization from entries.
        for y in words:
            for i, j in product(range(d), repeat=2):
                lhs = sum(kernel(x, y)*x[i]*x[j] for x in words)
                assert 3*lhs == (8*int(i == j) + y[i]*y[j])*3**d
    print("Three-step paths", total, "and all moment entries through dimension 5")


def profile(left, right, d, side):
    words = sign_words(d)
    counts = {}
    for x in words:
        count = 0
        for z in product(range(side - 1), repeat=d):
            plus = tuple(a + int(t > 0) for a, t in zip(z, x))
            minus = tuple(a + int(t < 0) for a, t in zip(z, x))
            count += left(plus) != right(minus)
        counts[x] = count
    return counts


def compare(counts, d, side, tests):
    # The exact boundary count is tighter than the union bound.
    boundary = (side-1)**d - (side-3)**d
    for x in counts:
        rhs = sum(kernel(x, y)*n for y, n in counts.items())
        assert 3**d * (counts[x] - boundary) <= rhs
    p = sum(counts.values())
    for w in tests:
        Q = sum(dot(x, w)**2 * n for x, n in counts.items())
        assert 2*Q <= (8*p+3*boundary*2**d)*dot(w, w)
    return Fraction(p, (side-1)**d * 2**d)


def nested():
    source = check_output(["git", "show", f"{REV}:{OLD}"])
    if sha256(source).hexdigest() != DIGEST:
        raise ValueError("unexpected earlier stress source")
    scope = {"__name__": "published_stress"}
    exec(compile(source, OLD, "exec"), scope)
    stage, signed = scope["stage"], scope["signed"]
    outer = stage(1, 2, [3, 1, 2], 1)
    inner = stage(2, 5, [22, 21, 19, 14, 7, 8, 26, 14, 22, 26], 3)
    assert (len(outer), len(inner)) == (30, 146)

    def output_slice(coeff, width):
        # A fixed input unit contracts D tensor v to a multiple of v.
        i, j, _ = next(iter(coeff))
        return tuple(coeff.get((i, j, k), 0) for k in range(width))

    vertices = tuple(product(range(4), repeat=4))
    selected = [(29, 145), (2, 5), (11, 17), (0, 25)]
    labels, vectors = [], []
    for l, k in selected:
        H, Dv = outer[l]
        G, Ew = inner[k]
        labels.append({a: signed(tuple(signed(a[r::2], H) for r in range(2)), G)
                       for a in vertices})
        vectors.append(tuple(t*s for t in output_slice(Dv, 6)
                             for s in output_slice(Ew, 10)))
    assert sorted(set(labels[0].values())) == list(range(7))
    assert all(len(v) == 60 and any(v) for v in vectors)

    def mixed(weights):
        # Multiplying a path's selected label by any fixed weight of its
        # address is a linear combination of indicator decoder columns.
        return {a: tuple(sum(w(t[a])*v[i] for t, v, w in zip(labels, vectors, weights))
                         for i in range(60)) for a in vertices}

    def identity(t):
        return t

    def flip(t):
        return (-1)**abs(t) * (t+5)

    def flag(t):
        return int(t == 2)

    a = mixed([identity, flip, identity, flip])
    b = mixed([flag, identity, flip, flag])
    tests = tuple(product((-1, 0, 1), repeat=4))
    rates = []
    for f, g in [(labels[0], labels[0]), (a, a), (a, b)]:
        rates.append(compare(profile(f.get, g.get, 4, 4), 4, 4, tests))
    print("Nested toy on 256 vertices, changes", [str(r) for r in rates])


def translated():
    # Two translated arguments in dimension two. A rational product taper
    # permits comparison with integer weights. Test the time-reversed step.
    words = sign_words(2)
    masks = [(1, 1), (-1, 1)]
    weights = [10**(3-i)*11**i for i in [0, 1, 2, 3, 2, 1, 0]]
    rho = Fraction(11, 10)**4
    volume = sum(weights)**4
    boundary = volume - sum(weights[1:-1])**4
    counts = {}
    for x in words:
        v = tuple(s*t for mask in masks for s, t in zip(mask, x))
        n = 0
        for z in product(range(7), repeat=4):
            a = tuple(r + int(t > 0) for r, t in zip(z, v))
            b = tuple(r + int(t < 0) for r, t in zip(z, v))
            if (a[0] + a[1] - a[2] + a[3]) % 5 != (b[0] - b[1] + b[2] + b[3]) % 5:
                n += weights[z[0]]*weights[z[1]]*weights[z[2]]*weights[z[3]]
        counts[x] = n
    for x in counts:
        assert 9*(counts[x]-boundary) <= rho*sum(kernel(x,y)*n for y,n in counts.items())
    for w in product(range(-2, 3), repeat=2):
        Q = sum(dot(w, x)**2*n for x, n in counts.items())
        assert (3-rho)*Q <= dot(w,w)*(8*rho*sum(counts.values()) + 12*boundary)
    print("Two simultaneous translations, rational taper, total weight", volume)


def controls():
    tests = tuple(product((-1, 0, 1), repeat=3))
    a = lambda z: int(sum(z) >= 17)
    b = lambda z: int(z[0] - z[1] >= 3)
    for f, g in [(a, a), (b, b), (a, b)]:
        compare(profile(f, g, 3, 13), 3, 13, tests)
    # Without endpoint consistency the change indicator can select two
    # antipodal words. This exceeds the bound even including the boundary.
    d = 8
    side = d**4
    delta = 1 - Fraction(side - 3, side - 1)**d
    p = Fraction(2, 2**d)
    assert d*p > 4*p + 3*delta/2
    print("Larger box and two-color controls passed, unconstrained edges fail at d=8")


if __name__ == "__main__":
    assert __debug__
    paths()
    nested()
    translated()
    controls()
