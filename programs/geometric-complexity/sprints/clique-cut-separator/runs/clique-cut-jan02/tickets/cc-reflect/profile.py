"""Odd names, thin affine slices and the decoded rank-two control."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random

from support import rank


def bits(x, w):
    return [x >> j & 1 for j in range(w)]


def fibers():
    checks = 0
    for w in range(2, 9):
        half = 1 << (w-1)
        for z in range(1, half, 2):
            diffs = []
            for j in range(1, w):
                a = half if j == w-1 else half + (1 << j)
                b = 1 << j
                for u, v in ((a, a-z), (b+z, b)):
                    assert 0 < min(u,v) <= max(u,v) < 2*half and u-v == z
                    diffs.append([i-l for i, l in zip(bits(u,w)+bits(v,w),
                                                      bits(u-1,w)+bits(v-1,w))])
            assert rank(diffs) == 2*w-2
            for row in diffs:
                assert sum(a*(1 << j) for j, a in enumerate(row[:w])) == sum(
                    b*(1 << j) for j, b in enumerate(row[w:]))
                assert row[0] + row[w] == 0
            # On odd differences these two independent linear readings are
            # exactly the decoded number and the constant one.
            checks += 1
    return checks


def rounded():
    rng = Random(521)
    n = 0
    for dim in range(2, 13):
        for extra in range(6):
            theta = Q(1, 2**12)
            scale = 2**24
            vertices = [[0]*dim + [1]*extra]
            for j in range(dim):
                vertices.append([int(i == j) for i in range(dim)] +
                                [int(k % 2) for k in range(extra)])
            # A point in the affine hull, possibly outside the simplex.
            z = [Q(rng.randint(-50, 80), 37) for _ in range(dim)]
            coeff = [1-sum(z), *z]
            q = theta/(dim+1)
            target = [(1-theta)*a+q for a in coeff]
            rounded_rest = [Q(2*(v*scale//2),scale) for v in target[1:]]
            actual = [1-sum(rounded_rest), *rounded_rest]
            adj = [v-(1-theta)*a for v, a in zip(actual, coeff)]
            assert sum(adj) == theta and min(adj) > 0
            for col in zip(*vertices):
                val = 1 + scale*sum(a*b for a,b in zip(actual, col))
                assert val.denominator == 1 and val % 2 == 1
                n += 1
    return n


def loss_vector(r, pairs, test):
    return [2-r*((i in test)+(j in test))+r*(r-1)*((i in test) and (j in test))
            for i,j in pairs]


def paired():
    # Direct negative body is the segment [0, e_0 - e_1] in edge space.
    # Choose a vertex on each side of a tie and include zero.
    r = 3
    pairs = list(combinations(range(3*r), 2))
    d = len(pairs)
    scale = 2**48
    tests = [loss_vector(r, pairs, t) for i in range(4)
             for t in combinations(range(3), i)]
    yes = [[0]*d]
    no = []
    for choice in combinations(range(3*r), r):
        pure = [int(i in choice and j in choice) for i,j in pairs]
        yes.append([1+scale*c for c in pure])
        i = pure.index(1)
        bad = [scale*c for c in pure]
        bad[i] -= 1
        no.append((bad, loss_vector(r, pairs, pairs[i])))
    neg = [-1]+[0]*(d-1)
    no.append((neg, [1]+[0]*(d-1)))
    a = [1,-1]+[0]*(d-2)
    zero = [0]*d

    def dot(u, v):
        return sum(s*t for s,t in zip(u,v))

    def winner(z):
        return a if dot(z,a) > 0 else zero

    done = 0
    for z in yes:
        for t, b in no:
            assert dot(t,b) <= -1
            q, v = winner(z), winner(t)
            gamma = [i+j-k for i,j,k in zip(b,q,v)]
            terms = (dot(z, gamma), dot(t, v)-dot(t,q), -dot(t,b)-1)
            assert min(terms) >= 0
            assert dot(z,gamma)-dot(t,gamma) == 1+sum(terms)
            done += 1
    for z in yes[1:]:
        for u in tests:
            assert dot(z,u) >= 0
    return done


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print("Probe ranks", fibers())
    print("Rounded affine coordinates", rounded())
    print("Decoded payment identities", paired())
