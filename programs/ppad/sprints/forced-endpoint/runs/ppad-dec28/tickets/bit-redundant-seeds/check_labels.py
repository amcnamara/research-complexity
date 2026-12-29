"""Integer checks for both parts of the separated-name comparison."""
from random import Random
from fractions import Fraction

def walsh(values):
    data = list(values)
    step = 1
    while step < len(data):
        for i in range(0, len(data), 2*step):
            for j in range(i, i+step):
                p, q = data[j], data[j+step]
                data[j], data[j+step] = p+q, p-q
        step *= 2
    return data

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def example(m, rng):
    n = 1 << m
    rows = range(n)
    wt = [r.bit_count() for r in rows]
    k = 5
    terms = []
    for i in range(k):
        h = sum(1 << j for j in rng.sample(range(m), 2))
        terms.append((h, h & rng.randrange(n)))
    # Decision on the bit at one of two sites, or parity on two
    # more sites, determined by the result at a first site.
    decoder = []
    for i in range(k):
        a, b, c, d = rng.sample(range(m), 4)
        decoder.append([((x >> b) if (x >> a) & 1 else (x >> c) ^ (x >> d)) & 1
                        for x in rows])
    part_a, part_b = {}, {}
    multi = 0
    for x in rows:
        names = [i for i, (h,t) in enumerate(terms) if x & h == t]
        good = [i for i in names if decoder[i][x]]
        if wt[x] % 2 == 0 and good:
            multi += int(len(names) > 1)
            part_a[x] = rng.choice(good)
        if wt[x] % 2 == 1 and len(names) == 1 and not good:
            part_b[x] = names[0]
    total_a = walsh(int(x in part_a) for x in rows)
    total_b = walsh(int(x in part_b) for x in rows)
    # Average over two boxes. Keep the multiplicities as integers.
    z = [i+j for i in range(m-3) for j in range(3)]
    p = [sum(t >= j for t in z) for j in range(m+1)]
    def form(a, b):
        return sum(p[wt[r]]*a[r]*b[r] for r in rows)
    residual = 0
    diagonal = 0
    nonzero = 0
    for i, (h, _) in enumerate(terms):
        a = walsh(int(part_a.get(x) == i) for x in rows)
        b = walsh(int(part_b.get(x) == i) for x in rows)
        diagonal += form(a, b)
        diff = [v-w for v, w in zip(total_b, b)]
        assert all((y & h) != terms[i][1] for y in part_b if part_b[y] != i)
        assert sum(p[wt[r & ~h]]*a[r]*diff[r] for r in rows) == 0
        residual += sum((p[wt[r]] - p[wt[r & ~h]])*a[r]*diff[r] for r in rows)
        def times(v):
            return walsh(u*f for u, f in zip(walsh(v), decoder[i]))
        assert times(a) == [n*u for u in a]
        assert times(b) == [0]*n
        assert all(v == 0 or wt[j] <= 3 for j, v in enumerate(walsh(decoder[i])))
        for t in set(z):
            u = [v if wt[r] <= t else 0 for r, v in enumerate(b)]
            hi = [v if wt[r] > t else 0 for r, v in enumerate(a)]
            cross = dot(hi, times(u)) - dot([v-w for v,w in zip(a, hi)],
                                           times([v-w for v,w in zip(b, u)]))
            assert cross == n*dot(a, u)
            energy = sum(a[r]**2+b[r]**2 for r in rows if t-3 < wt[r] <= t+3)
            assert 2*abs(cross) <= n*energy
            nonzero += int(cross != 0)
    assert form(total_a, total_b) - diagonal == residual
    return multi, int(residual != 0), nonzero

def main():
    rng = Random(77)
    tests = [example(m, rng) for m in range(6, 10) for _ in range(12)]
    stats = tuple(map(sum, zip(*tests)))
    assert all(stats)
    assert Fraction(2,1024) / (Fraction(1,2)-Fraction(1,16)-Fraction(1,2**20)) < Fraction(1,200)
    assert 2*(Fraction(2,199)+Fraction(1,128)) < Fraction(1,24)
    assert (Fraction(1,3)-3*Fraction(1,24))/4 == Fraction(5,96)
    print("examples",len(tests),"multiple first-side matches, nonzero residuals, nonzero cuts",stats)

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
