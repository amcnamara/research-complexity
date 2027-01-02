"""Exact controls for crossing hit tests in copies.md."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def hit(j):
    return (j-1)*(j-2)//2


def table(r):
    # Two Bernoulli differences. Compute each coefficient from the full law.
    def score(x):
        return (x[0]-x[2]+2*x[1]*x[3],
                4*x[3]-3*x[0]*x[1]*x[-1]+5*x[2]*x[-2]+1)
    words = list(product((0, 1), repeat=r))
    data = {x: score(x) for x in words}
    for p in (Q(1, 12), Q(1, 5), Q(1, 2)):
        prob = {x: p**sum(x)*(1-p)**(r-sum(x)) for x in words}
        total = sum(prob[x]*sum(a*a for a in data[x]) for x in words)
        slopes = []
        for i in range(r):
            for h in range(2):
                slopes.append(sum(prob[x]*data[x][h]*(x[i]-p)
                                  for x in words)/(p*(1-p)))
        assert p*(1-p)*sum(b*b for b in slopes) <= total
    z = (0,)*r
    def row(*indices):
        return data[tuple(int(j in indices) for j in range(r))]
    for i in range(r):
        for h in range(2):
            # Power 1 in the biased first difference on bit i.
            value = 0
            for x in words:
                a = sum(x)-x[i]
                if a <= 1:
                    value += (2*x[i]-1)*data[x][h]*(-1)**(1-a)*comb(r-1-a, 1-a)
            assert value == sum(row(i, j)[h]-row(i)[h]-row(j)[h]+data[z][h]
                                for j in range(r) if i != j)

    for flags in words:
        for i in range(r):
            w, v = 11, -7
            value = sum((flags[i] | flags[j])*v-flags[i]*v-flags[j]*v+w
                        for j in range(r) if j != i)
            assert value == (r-1)*w-flags[i]*(sum(flags)-1)*v
    return r*len(words)


def outer(x):
    return [[a*b for b in x] for a in x]


def add(*mats):
    return [[sum(c) for c in zip(*rows)] for rows in zip(*mats)]


def sub(a, b):
    return [[x-y for x, y in zip(l, r)] for l, r in zip(a, b)]


def tensor(a, b):
    return [[x*y for x in row for y in col] for row in a for col in b]


def merge(u, v):
    # u, v are the four independent positive summands for each copy.
    w, c, g, e = u
    z, d, h, f = v
    m, a, loss = add(w, c), add(c, e), add(w, g)
    n, b, cost = add(z, d), add(d, f), add(z, h)
    first = tensor(w, z)
    rest = add(tensor(c, n), tensor(w, d))
    surplus = add(tensor(e, n), tensor(m, f), tensor(c, d))
    paid = add(tensor(g, n), tensor(m, h), tensor(e, b), tensor(c, f))
    assert add(first, rest) == tensor(m, n)
    assert add(rest, surplus) == add(tensor(a, n), tensor(m, b))
    assert add(first, paid) == sub(add(tensor(loss, n), tensor(m, cost),
                                       tensor(a, b)), tensor(m, n))
    return first, rest, paid, surplus


def crosses():
    vectors = [(1, 0), (1, 2), (0, 1), (2, -3), (1, 1), (3, 1)]
    inputs = [tuple(outer(q) for q in item) for item in combinations(vectors, 4)]
    for u, v in product(inputs, repeat=2):
        merge(merge(u, v), u)
    for j, k in product(range(16), repeat=2):
        assert hit(j+k) == hit(j)+hit(k)-1+j*k
    return len(inputs)**2


def constants():
    tau = Q(1, 2**50)
    assert (64*50000*36+4*2**20+144)*tau < Q(1, 131072)
    assert (1-32*tau)*Q(31, 32)-72*tau > Q(1, 2)
    for j in range(2, 50):
        t = 2**j
        r = t**7
        c = r**3
        R = 2*r*c
        p = Q(1, 16*(4*t)**2)
        b = Q(r, 65536*t*t)
        assert Q(2048*t*t)*b/r == Q(1, 32)
        assert 3*r*c+R-r <= 3*R
        assert (1+2**60*R*R).bit_length() < R
        if j >= 22:
            assert b*p/16 > 64*(4*t)*((8*r/p).numerator.bit_length())
            # Shift the loss by 1/8, use PSD Cauchy across the two summands.
            assert 2*r*r*t/c + 2*Q(1, t**3) < tau/4
            assert 2*r*r*t/c <= Q(1, t**6)*2
            assert (Q(1, 8)*2*r*r*t/c)*4 <= Q(1, t**6)
            eps = Q(1, 1+2**60*R*R)
            assert (1-eps)*(-3*tau/4)+2*R*R*eps <= -tau/2
    return j-1


if __name__ == "__main__":
    print("Pooled row identities", sum(table(r) for r in range(4, 9)))
    print("Three-copy matrix compositions", crosses())
    print("Parameter checks", constants())
