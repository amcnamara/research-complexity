"""Exact controls for fidelity, variation and the common gap. Python 3.13."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def prob(x):
    return tuple(F(v, sum(x)) for v in x)


def det(a):
    if not a:
        return F(1)
    return sum((-1)**j * x * det([v[:j] + v[j+1:] for v in a[1:]])
               for j, x in enumerate(a[0]))


def volume(a):
    return det([[dot(x, y) for x in zip(*a)] for y in zip(*a)])


def frames():
    rng = Random(84470)
    tables = vectors = directions = 0
    for r in (1, 2, 3, 4):
        for size in sorted({r, 2*r-1, 2*r, 2*r+2}):
            for run in range(4):
                # independent actual rows, then repetitions, zeros and rare atoms
                a = [prob([int(i == j) + run for j in range(r)]) for i in range(r)]
                while len(a) < size:
                    a.append(prob([1] + [rng.randrange(9) for _ in range(r-1)]))
                pi = prob([2**(10*run)] + [1]*(size-1))
                m = min(2*r, size)
                inds = max(combinations(range(size), m),
                           key=lambda ids: volume([a[i] for i in ids]))
                b = [a[i] for i in inds]
                v = volume(b)
                assert v > 0
                d = [sum(x)/m for x in zip(*b)]
                assert min(d) > 0 and sum(d) == 1
                for i, x in enumerate(a):
                    # determinant lemma for leverage
                    u = volume(b + [x])/v - 1
                    assert 0 <= u <= 1
                    assert all(f <= m*t for f, t in zip(x, d))
                    if i not in inds:
                        swaps = sum(volume(b[:j]+[x]+b[j+1:])/v for j in range(m))
                        assert swaps == (m-r)*(1+u)+u <= m
                        assert (m+1-r)*u <= r
                    vectors += 1
                for h in product((-2, 0, 1), repeat=r):
                    g = [dot(x, h) for x in a]
                    z = [dot([p*t for p, t in zip(pi, g)], x) for x in zip(*a)]
                    norm2 = dot(pi, [t*t for t in g])
                    var = sum(map(abs, z))
                    gram = sum(y*y/t for y, t in zip(z, d))
                    assert var**2 <= gram and gram**2 <= m*m*norm2*var**2
                    directions += 1
                tables += 1
    return tables, vectors, directions


def rare():
    for j in range(1, 257):
        p = F(1, 4**(j+3))
        pi = ((1-p)/2, (1-p)/2, p)
        a = (p, 2*p, 1-p)
        mu = dot(pi, a)
        s2 = dot(pi, [x*x for x in a]) - mu**2
        d = (a[0]+a[1])/2
        xx = dot(pi, [(1-x)**2 for x in a])
        xy = dot(pi, [x*(1-x) for x in a])
        yy = dot(pi, [x*x for x in a])
        tr = xx/(1-d) + yy/d
        determinant = (xx*yy-xy*xy)/(d*(1-d))
        assert p/4 <= s2 <= 3*p/2
        assert determinant == s2/(d*(1-d))
        assert tr <= 3 and determinant >= tr/18
        assert 4*s2 < 9*p and (1-p)/d > 2
        assert dot(pi, [x*(x-mu) for x in a]) == s2
    # common gap test at N = 512, q = 3, r = 2, accuracy = 1/4
    for k in range(241):
        kap = F(1, 2**k)
        j = next(j for j in range(1, 257) if F(3, 2**(j+3)) < kap)
        root = F(1, 2**(j+3))
        h = 10**6 * 512 * 3 * 2 * 4 / kap
        assert root >= kap/16 and root/6 > h**(-40)
    return j, k+1


def signs():
    count = 0
    for theta in (F(1, 2), F(3, 4), F(1, 2**100)):
        for length in range(1, 9):
            sign = [(-1)**sum(w) for w in product((0, 1), repeat=length)]
            for c, e in product(range(-3, 4), repeat=2):
                z = [(c+theta*e*s)/len(sign) for s in sign]
                assert len(sign)*dot(z, z) == c*c + theta**2*e*e
                assert sum(map(abs, z)) == max(abs(c), theta*abs(e))
                count += 1
    return count


if __name__ == '__main__':
    print("tables, history leverages, signed tests:", frames())
    print("256 rare scales, last selected cut index and gap tests:", rare())
    print("parity checks:", signs())
