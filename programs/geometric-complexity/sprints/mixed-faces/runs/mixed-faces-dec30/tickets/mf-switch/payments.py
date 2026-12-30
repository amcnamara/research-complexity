"""Exact numerical checks of the all-column repair, p=m=2.

Prices are in units of 1/128 and bank data in units of 1/2.
The seven products here only test the finite square-balancing identity.
"""
from functools import cache
from itertools import product

S = 128
WORDS = list(product((0, 2), repeat=2))
ATOMS = [(x, y, tuple(a*b//2 for a in x for b in y)) for x, y in product(WORDS, repeat=2)]
# Singly half-valued bits, three equality edges and one opposite edge.
ATOMS.append(((1, 1), (1, 1), (1, 1, 1, 0)))
STATES = list(product(range(4), repeat=4))  # X0, X1, Y0, Y1
C = 48  # 2*2 times the sum of squared lengths of the seven left forms
SCALE = 2 + 2*C


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def entries(a, b, c, d):
    return a+d, c+d, a, d, a+b, c-a, b-d


BASIS = tuple(zip(*(entries(*(int(i == j) for i in range(4))) for j in range(4))))
assert sum(dot(a, a) for a in BASIS) == 12


def readings(f):
    yield from entries(*f)
    for a in BASIS:
        for i in range(4):
            for j in range(i):
                yield a[i]*f[j] - a[j]*f[i]


@cache
def fold(u, v, sign):
    a, b = 2*u+sign, 2*v
    total = 0
    for k in (0, 4, 2):
        l, r = a-k, b-k
        total += max(l, 0)*max(-r, 0) + max(-l, 0)*max(r, 0)
        a, b = abs(l), abs(r)
    assert abs(a-b) == 1 and total == (u-v)**2 + sign*(u-v)
    return total


@cache
def leaf(u, v, f, g, mass):
    assert abs(f) <= 2*mass and abs(g) <= 4
    parts = [(2*mass+i*f)*(4+j*g)*fold(u, v, i*j) for i, j in product((-1, 1), repeat=2)]
    assert min(parts) >= 0 and sum(parts) % 4 == 0
    return sum(parts)//4


@cache
def payment(P, U, T, Y):
    e, f, g, h = T
    s, t, u, v = Y
    left = [e+h, e, f-h, g-e, h, e+f, g+h]
    right = [s+v, u-v, t+v, s+u, t-s, v, s]
    norm = sum(map(abs, T))
    total = 0
    for k, (a, b) in enumerate(zip(readings(P), readings(U), strict=True)):
        total += leaf(a, b, left[k] if k < 7 else 0, right[k] if k < 7 else 0, norm)
    delta = tuple(a-b for a, b in zip(P, U))
    want = sum(delta[2*i+k]*T[2*k+j]*Y[2*i+j] for i, k, j in product(range(2), repeat=3))
    assert total == 2*C*norm*dot(delta, delta) + want
    return total


@cache
def flags(u, side):
    return tuple(int(x == 2*side+1) for x in u)


def rows():
    options = [(2*s+i, 2*s+j) for s, i, j in product(range(2), repeat=3)]
    for a, b in product(options, repeat=2):
        p = a+b
        for T, aligned in (((0, 0, 0, 0), True), ((1, 0, 0, 0), True),
                           ((-1, 0, 0, 0), True), ((1, -1, -1, 1), False)):
            fields = [[S*(2*(r % 2)-1) if r//2 == side else 0 for r in p] for side in range(2)]
            if aligned:
                for j in range(2):
                    side = p[2*j]//2
                    fields[1-side][2*j] -= p[2*j] % 2 * T[0]
            else:
                fields[0][2] -= 1
                fields[1][1] += 2
            yield p, T, fields, aligned


def column(u, j, x, y, V):
    a, b = u[2*j:2*j+2]
    miss = [abs((x, y)[key//2][i]-2*(key % 2)) for i, key in enumerate((a, b))]
    d = sum(miss) + 2*(a//2 != b//2)
    residual = [V[2*k+l] - (u[2*j+k] == 1)*y[l] - (u[2*j+l] == 3)*x[k]
                for k, l in product(range(2), repeat=2)]
    assert max(map(abs, residual)) <= d
    return d, residual, miss


def check():
    columns = {(u, j, k): column(u, j, *atom)
               for u, j, (k, atom) in product(STATES, range(2), enumerate(ATOMS))}
    count = zeros = mixed = 0
    for p, T, F, aligned in rows():
        t = sum(map(abs, T))
        bias = [S*(1-sum(i % 2 for i in p[2*j:2*j+2])) for j in range(2)]
        def score(j, x, y, V):
            return 2*bias[j]+dot(F[0][2*j:2*j+2], x)+dot(F[1][2*j:2*j+2], y)+dot(T, V)
        values = [[score(j, *c) for c in ATOMS] for j in range(2)]
        h = max(map(max, values))
        if aligned:
            assert h == 2*S
        main = [F[key//2][i]*(2*(key % 2)-1) for i, key in enumerate(p)]
        for u in STATES:
            E = [int(a != b) for a, b in zip(p, u)]
            gap = [SCALE*(main[i] - F[b//2][i]*(2*(b % 2)-1)) for i, b in enumerate(u)]
            unused = []
            for i in range(4):
                squared = sum((flags(p,s)[i]-flags(u,s)[i])**2 for s in range(2))
                unused.append(gap[i] - t*(2*E[i]+C*squared))
            assert min(unused) >= 0
            for j in range(2):
                side = p[2*j]//2
                A = F[side][2*j:2*j+2]
                q = [key % 2 for key in p[2*j:2*j+2]]
                B = [F[1-side][2*j+l]+sum(q[k]*T[2*l+k if side else 2*k+l] for k in range(2))
                     for l in range(2)]
                hj = 2*(bias[j]+dot(A,q)+sum(max(b, 0) for b in B))
                assert hj == max(values[j])
                for k, (x,y,V) in enumerate(ATOMS):
                    fixed, free = (y,x) if side else (x,y)
                    d, r, miss = columns[u,j,k]
                    charge = h-hj + sum(2*max(b,0)-b*z for b,z in zip(B,free))
                    for l in range(2):
                        loss = abs(fixed[l]-2*q[l])
                        step = 2*E[2*j+l]+loss-miss[l]
                        assert step >= 0 and abs(A[l]) >= t
                        charge += (abs(A[l])-t)*loss+t*step
                    across = sum(E[2*j:2*j+2])-(u[2*j]//2 != u[2*j+1]//2)
                    assert across >= 0
                    charge += 2*t*across + 4*t*sum(E[2-2*j:4-2*j])
                    charge += t*d-dot(T,r)+2*sum(unused)
                    for s, z, W in ((0, y, T), (1, x, (T[0], T[2], T[1], T[3]))):
                        Y = (0,)*(2*j)+z+(0,)*(2-2*j)
                        charge += payment(flags(p,s), flags(u,s), W, Y)
                    assert charge == h-values[j][k]+2*sum(gap) >= 0
                    if aligned:
                        assert (charge == 0) == (p == u and tuple(2*b for b in q) == fixed)
                    zeros += charge == 0
                    mixed += any(u[i]//2 != u[i+1]//2 for i in (0,2))
                    count += 1
    print(f"entries={count} inconsistent={mixed} zero={zeros} products={payment.cache_info().currsize}")


if __name__ == "__main__":
    check()
