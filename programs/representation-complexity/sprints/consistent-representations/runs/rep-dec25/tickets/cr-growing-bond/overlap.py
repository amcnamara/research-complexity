"""Exact arithmetic for overlapping scopes, including a noncommuting split."""

from fractions import Fraction as Q
from itertools import product
from math import prod

# The basis is 1, sqrt(3) i, j, sqrt(3) k.
one = (1, 0, 0, 0)
basis = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))


def mul(v, w):
    a, b, c, d = v
    e, f, g, h = w
    return (a*e-3*b*f-c*g-3*d*h, a*f+b*e+c*h-d*g,
            a*g+c*e+3*(d*f-b*h), a*h+d*e+b*g-c*f)


def norm(v):
    return sum(m*x*x for m, x in zip((1, 3, 1, 3), v))


def ordered(values):
    z = one
    for a in values:
        z = mul(z, a)
    return z


def split(a, x, y):
    # x and y depend on the inside. The middle quaternion depends on
    # the outside after its inside symbol has been specified.
    coeff = [[x[i]*y[j] for j in range(4)] for i in range(4)]
    out = [0]*4
    for i, j in product(range(4), repeat=2):
        for r, q in enumerate(mul(mul(basis[i], a), basis[j])):
            out[r] += coeff[i][j]*q
    return tuple(out)


def weights(nodes):
    n = len(nodes)
    d = []
    for x in nodes:
        poly = [Q(1)]
        for y in nodes:
            if y == x:
                continue
            old = poly
            poly = [Q(0)]*(1+len(old))
            for j, value in enumerate(old):
                poly[j] -= value*y/(x-y)
                poly[j+1] += value/(x-y)
        d.append(sum(p*((-1)**(i+1)-Q(sum(y**(i+1) for y in nodes), n))/(i+1)
                     for i, p in enumerate(poly)))
    for k in range(1, n+1):
        mean = Q(sum(y**k for y in nodes), n)
        assert mean + k*sum(v*y**(k-1) for v, y in zip(d, nodes)) == (-1)**k
    return d


def signed_data(w):
    # Conditional hidden parity signs. Both signs share the same local tree.
    vals = []
    for mask in product((0, 1), repeat=len(w)):
        phi = -1 if sum(mask) == 1 else 1
        vals.append(phi*prod(s for s, bit in zip(w, mask) if bit))
    x = Q(sum(vals), len(vals))
    lists = [[Q((1+sign*y)**2, 2*len(vals)) for y in vals] for sign in (1, -1)]
    assert sum(lists[0]) == 1+x and sum(lists[1]) == 1-x
    return x, lists


def exceptional(x, lists, a, r, h):
    b = (r-1)*a**(2*h)
    assert a + b <= 1
    parts = [1-a-b]+[a*u for u in lists[0]]
    parts += [b*(x**j)**2*u*v for j in range(h) for u in lists[0] for v in lists[1]]
    assert min(parts) >= 0
    assert sum(parts) == 1+a*x-(r-1)*(a*x)**(2*h)
    return sum(parts)


def check():
    scopes = [(0, 6), (1, 2), (2, 3, 6), (3, 4, 5)]
    count = len(scopes)
    r = 64*count**4
    a = Q(1, 256)
    g = Q(1, count**2)
    nodes = [i*i for i in range(1, count+1)]
    d = weights(nodes)
    assert all(g*(r+t)+v >= 0 for t, v in zip(nodes, d))
    tables = {w: signed_data(w) for k in (2, 3) for w in product((-1, 1), repeat=k)}
    for x, lists in tables.values():
        for h in range(1, 9):
            exceptional(x, lists, a, r, h)
    tested = reordered = 0
    for word in product((-1, 1), repeat=7):
        data = [tables[tuple(word[i] for i in s)] for s in scopes]
        z = [a*x for x, _ in data]
        cert = [exceptional(x, lists, a, r, 1) for x, lists in data]
        total = 0
        for root, (t, v) in enumerate(zip(nodes, d), 1):
            q = [(1+x/2, x/2, root*x, 0) for x in z]
            # The unrotated h = 1 factors all use the same complex line.
            # Reverse one axis on the crossing factor to test a general lift.
            q[2] = (1+z[2]/2, -z[2]/2, root*z[2], 0)
            assert all(norm(w) == 1+x+(1+t)*x**2 for x, w in zip(z, q))
            for j in range(count):
                other = ordered(q[:j]+q[j+1:])
                assert norm(other) == prod(norm(w) for i, w in enumerate(q) if i != j)
                total += (g*cert[j]+(g*(r+t)+v)*z[j]**2)*norm(other)
                tested += 1
                if j == 0:
                    # Restrict to the cut {1,...,5}. Crossing factor 2
                    # separates by its four possible symbols at (2,3).
                    parts = []
                    for symbol in product((-1, 1), repeat=2):
                        zz = a*tables[symbol+(word[6],)][0]
                        outside = (1+zz/2, -zz/2, root*zz, 0)
                        if symbol == word[2:4]:
                            parts.append(split(outside, q[1], q[3]))
                    assert parts == [other]
                    reordered += other != ordered((q[1], q[3], q[2]))
        assert total == prod(1+x for x in z)
    assert 0 < reordered < tested
    return 8*len(tables), tested, reordered


if __name__ == "__main__":
    print("reserves, distinguished products, order changes", check())
