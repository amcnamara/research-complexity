"""Exact finite controls for joint.md. No asymptotic claim from sampling."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def signed():
    # Count the main sink and, when mixed, the two ends of the detached edge.
    for q, r in ((2, 1), (2, 2), (2, 3), (4, 1)):
        n = 2*q - 1
        sigma = (-1)**r * 2**r
        mask = (4**r-1)//3
        layers = [0]*(n+1)
        for x in range(1 << (2*r*n)):
            pairs = x ^ (x >> 1)
            s = sum((pairs >> (2*r*i)) & mask == mask for i in range(n))
            layers[s] += (-1)**x.bit_count()
        red = []
        for s in range(n+1):
            extra = int(s not in (0, q))
            rs, bs = int(s == q) + extra, int(s != q)
            red.append(rs)
            assert rs == int(s > 0) == rs % 2
            assert rs + bs - extra == 1
            assert layers[s] == sigma**n * (-1)**(n-s) * comb(n, s)
        assert abs(sum(a*b for a, b in zip(layers, red))) == 2**(r*n)
        assert abs(layers[q]) == comb(n, q)*2**(r*n)
        assert layers[q] + layers[q-1] == 0
    print("Full raw alternating sums distinguish three legal completions at four sizes")


def mixed():
    # Two bits per block and q=2. Group by the entire pass pattern.
    groups = {}
    for row in product((0, 1), repeat=6):
        pattern = tuple(x ^ y for x, y in zip(row[::2], row[1::2]))
        s = sum(pattern)
        value = 2 if s == 0 else 0 if s == 2 else F(1+6*row[0], 8)
        assert 0 <= value <= 2 and abs(value-round(value)) <= F(1, 8)
        groups.setdefault(pattern, []).append(value)
    assert len(groups) == 8
    for pattern, values in groups.items():
        s = sum(pattern)
        assert F(sum(values), len(values)) == (2 if s == 0 else 0 if s == 2 else F(1, 2))

    # Mixed fourth-power faces with one fixed pass, q=64 and r=3.
    q = 64
    Q = q*q//2
    for a in range(5, 14):
        def extension(s, on_face=False):
            if on_face:
                assert 1 <= s <= a+1 < q
                return 1 + F((s-1)**4, 16) - F(1, 32)
            return Q if s == 0 else 0

        assert extension(0) == Q and extension(q) == 0
        table = [extension(1+t, True) for t in range(a+1)]
        assert all(0 <= x <= Q and abs(x-round(x)) == F(1, 32) for x in table)

        def top(f):
            return sum((-1)**(a-i)*comb(a, i)*f(x) for i, x in enumerate(table))

        assert top(lambda x: x) == 0
        assert top(round) == -F((-2)**(a-1), 16)
    print("Averaging test on all 64 raw rows and fourth powers on 5-13 moving blocks")


def interpolation():
    for R in (2**16, 2**20):
        for d in range(1, 11):
            nodes = [1+i*(R-1)//d for i in range(d+1)]
            weights = [prod(F(v, v-u) for v in nodes if v != u) for u in nodes]
            for j in range(d+1):
                assert sum(a*u**j for a, u in zip(weights, nodes)) == int(j == 0)
            cost = sum(map(abs, weights))
            # Two rounded inputs at the base and two away from it.
            assert F(2, 8)*(1+cost) < 1
    print("Missing vertex weights reproduce degrees 0-10, including the swap error budget")


def subsets(x):
    s = x
    while s:
        yield s
        s = (s-1) & x


def thin():
    # Recover the homogeneous parts from a signed polynomial on b=16 bits.
    b, ell, d = 16, 2, 3
    assert ell**4 == b
    orders = range(1, d+1)
    size = 1 << b
    parts = [[0]*size for _ in range(d+1)]
    coeff = {s: (19*s + s*s + 5) % 37 - 18
             for s in range(1, size) if s.bit_count() <= d}
    for s, c in coeff.items():
        parts[s.bit_count()][s] = c
    for j in orders:
        values = parts[j]
        for i in range(b):
            bit = 1 << i
            for s in range(size):
                if s & bit:
                    values[s] += values[s ^ bit]
        energy = sum(c*c for s, c in coeff.items() if s.bit_count() == j)
        assert size*energy <= 4**j * sum(x*x for x in values)
    values = [sum(v) for v in zip(*parts)]
    Z = max(map(abs, values))
    assert all(max(map(abs, parts[j])) <= (d+1)*(2*d)**d*Z for j in orders)
    faces = [sum(1 << i for i in u) for u in combinations(range(b), ell)]
    mass = {u: sum(abs(coeff[s]) for s in subsets(u)) for u in faces}
    expected = sum(abs(c) * F(comb(ell, s.bit_count()), comb(b, s.bit_count()))
                   for s, c in coeff.items())
    assert F(sum(mass.values()), len(faces)) == expected
    bound = sum(abs(c) * F(ell, b)**s.bit_count() for s, c in coeff.items())
    u = min(faces, key=mass.get)
    assert max(abs(values[s]-values[0]) for s in subsets(u)) <= mass[u] <= expected <= bound
    print("Homogeneous energy on 65536 rows, mean and minimum surviving mass", expected, mass[u])


def transfer(T, a, b, c):
    # On ten tied groups the leading term depends on the first bit.
    # After its removal, the linear term can still depend on the second.
    q = 2**20
    Q = q*q//2
    w = q - 2*T*(q//(4*T))
    cube = range(1 << 10)
    P, G, label, u = {}, {}, {}, {}
    for y in cube:
        u[y] = w - 2*T*y.bit_count()
        A = a + 2*T*(y & 1)
        B = b + 2*T*((y >> 1) & 1)
        base = A*u[y]**2 + B*u[y]
        G[y], rem = divmod(base+c, 2*T)
        assert rem == 0 and abs(c) < T and (A, B) != (T, 0)
        P[y] = G[y] + F(2*((y >> 2) & 1)-1, 8)
        assert 0 <= P[y] <= Q and round(P[y]) == G[y]
        label[y] = A, B, c
    assert len(set(label.values())) == 4
    # In this example we can directly exhibit the two faces through zero.
    first = [y for y in cube if y and y & 1 == 0]
    last = [y for y in first if y & 2 == 0]
    assert len({label[y] for y in first}) == 2
    assert all(2*abs(2*T*P[0] - label[y][0]*w*w) < w*w for y in first)
    assert {label[y][0] for y in first} == {a}
    D = {y: 2*T*P[y]-a*u[y]**2 for y in cube}
    assert all(2*abs(D[0]-label[y][1]*w) < w for y in last)
    assert {label[y][1] for y in last} == {b}
    for y in last:
        residues = [v for v in range(1-T, T) if (a*u[y]**2+b*u[y]+v) % (2*T) == 0]
        assert residues == [c]
        j = (w-u[y])//(2*T)
        lift = G[y] + j*(a*(w+u[y])+b)
        assert 2*T*lift == a*w*w+b*w+c
        assert abs(P[0]-lift) <= F(1, 8) and G[0] == lift
    print("Shared coefficients and transported remainder", a, b, c)


def blue():
    for T in (1, 2, 3, 6, 60):
        q = 128
        hits = [(A, B) for A in range(-2*T, 2*T+1) for B in range(1-q, q)
                if abs(T*q*q-A*q*q-B*q) < T]
        assert hits == [(T, 0)]
        # The forced pair fails at w=1 for any integer rounded value.
        assert min(abs(2*T*z-T) for z in (0, 1)) == T
    print("Blue forces the excluded pair for every tested period")


if __name__ == "__main__":
    signed()
    mixed()
    interpolation()
    thin()
    transfer(2, 2, -2, 0)
    transfer(60, 24, 0, -24)
    blue()
