"""Exact Fourier, finite-population and shared-report checks on small families."""

from fractions import Fraction as Q
from itertools import combinations, product


def signs(f, k):
    return [1-2*(f >> u & 1) for u in range(1 << k)]


def edges(k):
    return [(u, u | (1 << i)) for u in range(1 << k) for i in range(k) if not u >> i & 1]


def monotone(k):
    pairs = edges(k)
    for f in range(1 << (1 << k)):
        if all((f >> a & 1) <= (f >> b & 1) for a, b in pairs):
            yield f


def iid(f, k, den):
    # Uniform first string, flip each bit with probability 1/den.
    h = signs(f, k)
    mass = sum((den-1)**(k-(u ^ v).bit_count())
               for u, x in enumerate(h) for v, y in enumerate(h) if x != y)
    return Q(mass, (2*den)**k)


def fourier():
    funcs = tests = 0
    for k in range(1, 5):
        m = 2**k
        for f in monotone(k):
            funcs += 1
            h = signs(f, k)
            a = [Q(sum(x*(-1)**((u & s).bit_count()) for u, x in enumerate(h)), m)
                 for s in range(m)]
            assert sum(v**2 for v in a) == 1
            inf = [Q(sum(x != h[u ^ (1 << j)] for u, x in enumerate(h)), m)
                   for j in range(k)]
            assert inf == [a[1 << j] for j in range(k)]
            assert sum(inf) == sum(s.bit_count()*v*v for s, v in enumerate(a))
            for den in (4, 8, 16):
                corr = sum((1-Q(2, den))**s.bit_count()*v*v for s, v in enumerate(a))
                assert corr == 1-2*iid(f, k, den) and corr >= Q(1, 2*k)
                tests += 1
    print("monotone functions, paired noise tests", funcs, tests)


def pairs():
    # All balanced pairs at distance 1/4 with eight positions.
    for support in combinations(range(8), 4):
        u = sum(1 << i for i in support)
        for i in support:
            for j in range(8):
                if not u >> j & 1:
                    yield u, u ^ (1 << i) ^ (1 << j)


def shuffle():
    population = list(pairs())
    assert len(set(population)) == len(population) == 1120
    checks = disjoint = overlap = 0
    for k in (1, 2, 3):
        fs = list(monotone(k))
        for start in range(len(fs)):
            rows = [fs[(start+j) % len(fs)] for j in range(8)]
            centers = [iid(f, k, 4) for f in rows]
            outputs = []
            uses = [{j ^ i for i in range(k)} for j in range(8)]
            for x in range(256):
                values = []
                for j, f in enumerate(rows):
                    addr = sum((x >> (i ^ j) & 1) << i for i in range(k))
                    values.append(f >> addr & 1)
                outputs.append(values)
            # Center each row at its own iid mean before summing.
            deltas = [[Q(a ^ b)-c for a, b, c in zip(outputs[x], outputs[y], centers)]
                      for x, y in population]
            d2 = sum((sum(v)/8)**2 for v in deltas)/len(deltas)
            assert d2 <= Q(5*k*k, 8)
            for i, j in product(range(8), repeat=2):
                if uses[i] & uses[j]:
                    overlap += 1
                    continue
                val = sum(v[i]*v[j] for v in deltas)/len(deltas)
                assert abs(val) <= Q(4*k*k, 8)
                disjoint += 1
            checks += 1
    print("shuffled pairs, maps, disjoint and overlapping row pairs",
          len(population), checks, disjoint, overlap)


def common():
    # Repeat a 64-bit block. All maps stay within translated blocks.
    q = 64
    n = 1 << 20
    mask = (1 << 64)-1
    x = (1 << 32)-1
    y = x ^ (15 << 28) ^ (15 << 32)
    assert x.bit_count() == y.bit_count() == 32
    assert q*(x ^ y).bit_count() == 8*64
    # Include repeated offsets. Specify one threshold per map.
    family = [(u, h) for k in (1, 2, 3, 4) for u in (list(range(k)), [2]*k)
              for h in range(1, k+1)]
    assert 80*len(family)*4**4 < n

    def code(z, u, h):
        v = sum(1 << i for i in range(64)
                if sum(z >> (i ^ j) & 1 for j in u) >= h)
        return (v & mask).to_bytes(8, "little")*(n//64)

    worst = 0
    for u, h in family:
        a, b = code(x, u, h), code(y, u, h)
        rx = int.from_bytes(a*4+b*4, "little")
        for tx in (a, b):
            score = (rx ^ int.from_bytes(tx*8, "little")).bit_count()
            assert 4*score < 8*n
            worst = max(worst, score)
    print("binary profiles N, maps, largest report error", n, len(family), Q(worst, 8*n))


if __name__ == "__main__":
    fourier()
    shuffle()
    common()
