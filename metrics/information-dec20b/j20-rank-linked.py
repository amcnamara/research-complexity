"""Exact local signed correction, tests of random readout variance and support."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from random import Random

rng = Random(133)
perms = [tuple((i+j)%3 for i in range(3)) for j in range(3)]


def words(m):
    return list(product((0, 1), repeat=m))


def read(table, i, bits):
    for pair, bit in zip(table, bits, strict=True):
        i = pair[bit][i]
    return 2 if i == 0 else -1


def add(dst, src, a=1):
    for k, v in src.items():
        if v:
            dst[k] += a*v
    return dst


def mat(law):
    return tuple(x*y for x in law for y in law)


def cond(row, w):
    b = sum(c << (len(w)-1-i) for i, c in enumerate(w))
    n = len(row) >> len(w)
    a = row[n*b:n*b+n]
    m = sum(a)
    return m, tuple(x/m for x in a) if m else a


def advance(mix, w):
    out = defaultdict(F)
    for law, value in mix.items():
        p, z = cond(law, w)
        out[z] += value*p
    return out


def second(mix, n):
    ans = [F(0)]*n**2
    for row, value in mix.items():
        if value:
            for i, x in enumerate(row):
                if x:
                    for j, y in enumerate(row):
                        ans[i*n+j] += value*x*y
    return ans


def lift(w, mix, envelope=False):
    out = defaultdict(F)
    for a, lam in mix.items():
        if not lam:
            continue
        for t, f in zip((F(0), F(1, 2), F(1)), (-3, 4, -1)):
            p = [F(0)]*(len(a) << len(w))
            offset = int("".join(map(str, w)), 2)
            p[(offset ^ 1)*len(a)] = 1-t
            for j, x in enumerate(a):
                p[offset*len(a)+j] = t*x
            assert sum(p) == 1 and min(p) >= 0
            out[tuple(p)] += lam*(abs(f) if envelope else f)
    return out


def corrections(m):
    table = [rng.choices(perms, k=2) for _ in range(m)]
    delta = F(1, 2**11)
    X, E, D = {}, {}, {}
    signed = defaultdict(F)
    bound = defaultdict(F)
    for j in range(m+1):
        k = 2**(m-j)
        p = tuple((delta if z else 1-delta)/k for x in words(m-j) for z in (0, 1))
        a = [tuple(p[h]+delta*(2*(h % 2)-1)*read(table[j:], i, x)/k
                   for h, x in enumerate(x for x in words(m-j) for z in (0, 1)))
             for i in range(3)]
        assert all(sum(row) == 1 and min(row) >= 0 for row in a)
        d = [(v-sum(t)/3)/2**j for v, t in zip(mat(p), zip(*map(mat, a)))]
        b = 4*delta**2 / (k*k*2**j)
        assert max(map(abs, d)) <= b
        for w in words(j):
            D[w] = d
            X[w], E[w] = defaultdict(F), defaultdict(F)
            for r, (i, l) in enumerate(product(range(2*k), repeat=2)):
                atom = tuple(F((g == i)+(g == l), 2) for g in range(2*k))
                X[w][atom] += 2*d[r]
                E[w][atom] += 2*b
            assert second(X[w], 2*k) == d
            if not w:
                add(signed, X[w])
                add(bound, E[w])
            else:
                nu = add(X[w].copy(), advance(X[w[:-1]], w[-1:]), -1)
                env = add(E[w].copy(), advance(E[w[:-1]], w[-1:]))
                add(signed, lift(w, nu))
                add(bound, lift(w, env, True))
    assert sum(bound.values()) == (32+512*m)*delta**2
    assert sum(signed.values()) == 0
    assert all(abs(v) <= bound[a] for a, v in signed.items())
    for w, d in D.items():
        actual = second(advance(signed, w), 2**(m-len(w)+1))
        assert actual == d
    return len(D), sum(map(len, D.values())), sum(v<0 for v in signed.values())


def dispersion():
    m = 2
    bits = words(m)
    # Arbitrary test on the pair of indices. Initial states are fixed and
    # potentially different. Two-readout second moment should be <=2^-m.
    H = [rng.choice((-1, 1)) for _ in range(len(bits)**2)]
    total = count = 0
    for table in product(list(product(perms, repeat=2)), repeat=m):
        l = [read(table, 0, x) for x in bits]
        r = [read(table, 1, x) for x in bits]
        total += sum(h*a*b for h, (a, b) in zip(H, product(l, r)))**2
        count += 1
    value = F(total, count*len(bits)**4)
    assert 0 < value <= F(16, 2**m)
    for size in (2, 4):
        assert sum(all(w.count(i) != 1 for i in (0, 1)) for w in words(size))*2 == 2**size
    return count, value


def separation():
    checked = 0
    for _ in range(100):
        p = {(0, 0): F(1)}
        for _ in range(32):
            a, b, c, d = rng.choices(perms, k=4)
            q = defaultdict(F)
            for (x, y), v in p.items():
                q[a[x], b[y]] += v/2
                q[c[x], d[y]] += v/2
            assert len(q) >= len(p)
            assert min(q.values()) >= min(p.values())/(1+(len(q)>len(p)))
            assert min(q.values()) >= F(1, 256)
            p = q
            checked += 1
    return checked


def hulls(n):
    # Enumerate the possible homogeneous systems with a constant appended.
    inputs = [w+(1,) for w in words(n)]
    eqns = list(product(range(3), repeat=n+1))
    supports = []
    for a in eqns:
        support = sum(1 << i for i, w in enumerate(inputs)
                      if sum(x*y for x, y in zip(w, a)) % 3 == 0)
        supports.append(support)
    counts = defaultdict(int)
    for observed in supports:
        if not observed:
            continue
        assert observed.bit_count()*4 >= len(inputs)
        options = [b for b in supports if (observed & b) == observed]
        counts[len(options)] += 1
        assert observed in options and len(options) <= 9
        assert all(256*(observed & ~b).bit_count() >= len(inputs)
                   for b in supports if (observed & ~b))
    return dict(counts)


if __name__ == '__main__':
    print('prefix counts, ordered second cells, negative coefficients')
    for m in (1, 2, 3):
        print(m, corrections(m))
    print('tables and pair variance', dispersion())
    print('paired-state updates', separation())
    print('compatible slice counts', hulls(5))
