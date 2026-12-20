"""Exact controls for dense two-copy splits and fixed-cap posteriors."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod
from random import Random

WORDS = range(64)
TRIPLES = (7, 56)


def parity(x):
    return (-1)**x.bit_count()


def normalize(row):
    return [F(w, sum(row)) for w in row]


def moment(row, mask):
    return sum(w*parity(x & mask) for x, w in enumerate(row))


def lower_kl(q):
    # log z >= 2(1 - 1/sqrt(z)), including the zero-weight limit
    # after multiplication by q. Round each square root up.
    scale = 10**18
    upper = sum(1 + isqrt(p.numerator*scale**2//(64*p.denominator)) for p in q)
    return 2*(1 - F(upper, scale))


def split(row):
    total = sum(row)
    m = [moment(row, t) for t in TRIPLES]
    assert 8*lower_kl(normalize(row))*total >= 3*sum(map(abs, m))
    agree = [0, 0]
    nonempty = 0
    for flip in WORDS:
        joint = [w*row[x ^ flip] for x, w in enumerate(row)]
        weight = sum(joint)
        if not weight:
            continue
        nonempty += 1
        left, right = [0]*64, [0]*64
        for x, w in enumerate(joint):
            left[x & flip] += w
            right[x & ~flip] += w
        for x, w in enumerate(joint):
            assert joint[x ^ flip] == w
            assert w*weight == left[x & flip]*right[x & ~flip]
        for j, triple in enumerate(TRIPLES):
            num = moment(joint, triple)
            changed = triple & flip
            k = changed.bit_count()
            if k % 2:
                assert num == 0
            elif k == 2:
                a, b = moment(joint, triple ^ changed), moment(joint, changed)
                assert num*weight == a*b
                assert 2*weight*abs(num) <= a*a+b*b
            else:
                agree[j] += num
    for j, triple in enumerate(TRIPLES):
        marg = [sum(row[x] for x in WORDS if x & triple == t)
                for t in WORDS if t & triple == t]
        assert agree[j] == sum(parity(i)*w*w for i, w in enumerate(marg))
        assert 8*abs(agree[j]) <= (2*abs(m[j])*total +
                                  8*sum(w*w for w in marg)-total**2)
    return nonempty, m[0]*m[1] < 0


def fixed_cap(row):
    p = normalize([prod(5+parity(x & t) for t in TRIPLES) for x in WORDS])
    q = normalize(row)
    # Uniform with probability 2/3, dense q with probability 1/3.
    parts = ([F(2, 3*64)]*64, [w/3 for w in q])
    mixture = list(map(sum, zip(*parts)))
    assert sum(x*x/y for x, y in zip(p, mixture)) <= 2
    joint = [[x*c/y for x, c, y in zip(p, part, mixture)] for part in parts]
    assert list(map(sum, zip(*joint))) == p
    for post, part in zip(joint, parts):
        for x, w in enumerate(post):
            assert w*mixture[x] == part[x]*p[x]


def main():
    rng = Random(880)
    count = mixed = 0
    for i in range(16):
        edges = {e: [rng.randrange(1, 5) for _ in range(4)]
                 for e in combinations(range(6), 2)}
        if i % 2 == 0:
            edges[0, 5][1] = 0
            edges[0, 5][2] = 0
        fields = [rng.randrange(1, 5) for _ in range(6)]
        row = []
        for x in WORDS:
            bit = [(x >> j) & 1 for j in range(6)]
            w = prod(a**b for a, b in zip(fields, bit))
            row.append(w*prod(c[2*bit[j]+bit[k]] for (j,k), c in edges.items()))
        checks, opposite = split(row)
        count += checks
        mixed += opposite
        fixed_cap(row)
    assert count == 768 and mixed
    print("16 dense laws, 8 hard constraints,", count, "positive masks,",
          mixed, "opposite-sign cases, 16 posterior lifts")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions on")
    main()
