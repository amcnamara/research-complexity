"""Independent finite checks of the unary block family and the mass witnesses."""
from fractions import Fraction
from itertools import product
from math import comb, isqrt, prod


def odd(x):
    return x.bit_count() % 2


def print_pair(r, d, x):
    # Coordinates are numbered from one. Use zero or minus one for constants.
    size = 1 << d
    first = (r + 1 + size) // size
    m = (first+r)*size - 1
    width = m.bit_length()
    S = [0] * (m+1)
    P = S.copy()
    S[1] = 2
    for j in range(r):
        S[j+2] = -1
        for a in range(size):
            if odd(a):
                S[(first+j)*size+a] = 2 + (j-1) % r
        P[j+2] = (first+j)*size+x[j]

    def rec(name):
        if name <= 0:
            return '0' * (width+1) + ('10' if name == -1 else '00')
        assert 1 <= name <= m
        return '1' + format(name, '0%db' % width) + '01'

    return m, ''.join(map(rec, S[1:] + P[1:]))


def decode(m, bits):
    w = m.bit_length()+3
    assert len(bits) == 2*m*w
    rows = []
    for i in range(0, len(bits), w):
        row = bits[i:i+w]
        name = int(row[1:-2], 2)
        if row[0] == '1':
            assert 1 <= name <= m and row[-2:] == '01'
            rows.append(name)
        else:
            assert name == 0 and row[-1] == '0'
            rows.append(-int(row[-2]))
    return rows[:m], rows[m:]


def evaluate(rows, word):
    return sum(((word >> (a-1) & 1) if a > 0 else -a) << j
               for j, a in enumerate(rows))


def graph(r, d):
    m, first = print_pair(r, d, [0]*r)
    w = m.bit_length()+3
    positions = [(m+j+2)*w - 3-k for j in range(r) for k in range(d)]
    assert len(set(positions)) == r*d
    assert all(first[i] == '0' for i in positions)
    colors = [0, 0]
    for x in product(range(1 << d), repeat=r):
        m1, word = print_pair(r, d, x)
        assert m1 == m
        expected = list(first)
        for j, i in enumerate(positions):
            expected[i] = str(x[j//d] >> (j % d) & 1)
        assert word == ''.join(expected)
        S, P = decode(m, word)
        assert all(a == 0 for i, a in enumerate(P) if not 1 <= i <= r)
        u = evaluate(S, 0)
        assert u != 0 and evaluate(P, 0) == evaluate(P, u) == 0
        # All vertices at the smaller dimensions. Otherwise P forces
        # every possible tail to have zeros off the clock coordinates.
        domain = range(1 << m) if m <= 15 else (t << 1 for t in range(1 << r))
        edges = {}
        for a in domain:
            b = evaluate(S, a)
            if evaluate(P, b) == a:
                edges[a] = b
        red = prod(map(odd, x))
        assert edges == ({0: u, u: evaluate(S, u)} if red else {0: u})
        assert edges.keys()-set(edges.values()) == {0}
        sinks = set(edges.values())-edges.keys()
        assert len(sinks) == 1 and sinks.pop() & 1 == red
        colors[red] += 1
    assert colors[1] == 2**((d-1)*r)
    return m, sum(colors)


def cubes(r, d):
    n = r*d
    full = (1 << (1 << n))-1
    high = [sum(1 << x for x in range(1 << n) if x >> i & 1) for i in range(n)]
    ybits = [sum(1 << x for x in range(1 << n)
                 if odd((x >> (j*d)) & ((1 << d)-1))) for j in range(r)]
    fibers = []
    for y in product((0, 1), repeat=r):
        f = full
        for a, b in zip(ybits, y):
            f &= a if b else full ^ a
        assert f.bit_count() == 2**(n-r)
        fibers.append((f, y))
    target = fibers[-1][0]
    lifted = 0
    for indices in product(range(d), repeat=r):
        a = full
        for j, i in enumerate(indices):
            a &= high[j*d+i]
        lifted ^= a
    assert lifted == target
    plus = sum(1 << x for x in range(1 << n) if odd(x) == r % 2)
    assert plus.bit_count() == 1 << (n-1) and plus & target == target
    faces = []
    for fixed in product((-1, 0, 1), repeat=n):
        if all(fixed[j*d:(j+1)*d].count(-1) == 1 for j in range(r)):
            mask = full
            for h, b in zip(high, fixed):
                if b != -1:
                    mask &= h if b else full ^ h
            assert (target & mask).bit_count() == 1
            faces.append(mask)
    assert len(faces) == (d * 2**(d-1))**r
    for pat in product((-1, 0, 1), repeat=n):
        mask = full
        for h, b in zip(high, pat):
            if b != -1:
                mask &= h if b else full ^ h
        assert abs(2*(plus & mask).bit_count() - mask.bit_count()) <= 1
        k = [d-pat[j*d:(j+1)*d].count(-1) for j in range(r)]
        hits = sum(odd(face & mask) for face in faces)
        assert hits == prod(t * 2**(d-t) for t in k) <= 2**(n-r)
        for f, y in fibers:
            counts = [2**(d-1-t) if t < d else int(
                sum(pat[j*d:(j+1)*d]) % 2 == y[j]) for j, t in enumerate(k)]
            assert (mask & f).bit_count() == prod(counts)
    return 3**n

def interpolation(D, k):
    nodes = [1] + [D*j*j for j in range(1, k+1)]
    weights = [prod(Fraction(y, y-x) for y in nodes if y != x) for x in nodes]
    assert abs(weights[0]) <= 1 + Fraction(4, D)
    assert all(abs(weights[j]) <= Fraction(4, D*j*j) for j in range(1, k+1))
    assert sum(map(abs, weights)) + 1 <= 2 + Fraction(12, D)
    for p in range(k+1):
        assert sum(a*x**p for a, x in zip(weights, nodes)) == int(p == 0)


def chebyshev(r):
    k = 3 * (1+isqrt(r-1))

    def T(z):
        x = Fraction(r+1-2*z, r-1)
        a, b = 1, x
        for _ in range(k):
            a, b = b, 2*x*b-a
        return a

    denom = T(0)
    assert denom >= 10
    assert all(abs(T(z)) <= 1 for z in range(1, r+1))



def survival(d):
    # Leave u positions free. For each width, count partial
    # assignments with a surviving term and with a surviving full block.
    u = (d+1)//2
    v = d-u
    B = 1 + Fraction(2**v, 6)
    total = comb(d, u)*2**v
    for t in range(d+1):
        alive = sum(comb(t, j)*comb(d-t, u-j)*2**(v-t+j)
                    for j in range(max(0, t-v), min(u, t)+1))
        cover = comb(t, u)*2**(d-t)
        if t:
            assert 6*alive <= 5*total
        assert cover * 2**v <= total
        assert alive + (B-1)*cover <= total
        if d <= 8:
            # Test t fixed literals, all zero by symmetry.
            raw = [pat for pat in product((-1, 0, 1), repeat=d)
                   if pat.count(-1) == u and 1 not in pat[:t]]
            assert alive == len(raw)
            assert cover == sum(-1 not in pat[t:] for pat in raw)


if __name__ == '__main__':
    assert __debug__
    rows = [(r, d, *graph(r, d)) for r in range(1, 5) for d in range(1, 6)
            if r*d <= 10]
    print('blocks width vertex-bits assignments')
    for row in rows:
        print(*row)
    print('assignments', sum(row[-1] for row in rows))
    print('exhaustive assignments', sum(row[-1] for row in rows if row[2] <= 15))
    print('cubes', sum(cubes(r, d) for r in range(1, 5) for d in range(1, 5)
                       if r*d <= 8))
    for d in range(2, 65):
        survival(d)
    print('survival probabilities checked for block widths 2 through 64')
    for D in (4, 16, 64, 1024):
        for k in range(21):
            interpolation(D, k)
    for r in range(2, 65):
        chebyshev(r)
    print('84 interpolation formulas and 63 Chebyshev polynomials checked')
