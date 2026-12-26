"""Exhaust small score laws. Also compare the ordered and unordered tests."""
from itertools import product, combinations_with_replacement


def scores(n, top):
    # Enumerate all monotone maps into the integer interval.
    a = []
    def choose(x):
        if x == 2**n:
            yield tuple(a)
            return
        lo = max((a[x ^ (1 << b)] for b in range(n) if x >> b & 1), default=0)
        for j in range(lo, top + 1):
            a.append(j)
            yield from choose(x+1)
            a.pop()
    yield from choose(0)


def tables(law):
    return [[sum(s[x] >= i for s in law) for x in range(len(law[0]))]
            for i in range(4)]


def run(f, U, n, width, ordered=True):
    words = range(len(f))
    band = [x.bit_count()//width for x in words]
    live = [1]*len(f)
    cuts = [live]
    for i in (1, 2, 3):
        active = (x for x in words if live[x] and f[x] == i % 2)
        levels = {}
        for x in active:
            j = band[x] if ordered else 0
            levels[j] = min(levels.get(j, U[i][x]), U[i][x])
        live = [any(U[i][x] >= h and (not ordered or band[x] > j or
                    (band[x] == j and (i % 2 == 0 or f[x]))) for j,h in levels.items())
                for x in words]
        cuts.append(live)
    cuts.append([0]*len(f))
    fail = any(live[x] and not f[x] for x in words)
    if not fail:
        score = [next(i for i in range(4) if not cuts[i+1][x]) for x in words]
        assert all(score[x] % 2 == f[x] for x in words)
        for b in range(n):
            assert all(score[x] <= score[x | 1 << b] for x in words)
    return fail


def check_small():
    n = 2
    targets = list(product(range(2), repeat=4))
    triples = count = ok = improved = 0
    for law in combinations_with_replacement(scores(n, 3), 3):
        U = tables(law)
        triples += 1
        for width in (1, 2):
            for f in targets:
                if width > 1 and any(f[x] > f[x | 1 << b] for b in range(n) for x in range(4)):
                    continue
                yes = [i for i in range(4) if f[i]]
                no = [i for i in range(4) if not f[i]]
                b = [x.bit_count()//width for x in range(4)]
                obstruct = raw = False
                for a,c,d,e in product(yes,no,yes,no):
                    if U[1][a] <= U[1][c] and U[2][c] <= U[2][d] and U[3][d] <= U[3][e]:
                        raw = True
                        if b[a] < b[c] <= b[d] < b[e]:
                            obstruct = True
                assert run(f, U, n, width) == obstruct
                count += 1
                ok += not obstruct
                improved += raw and not obstruct
    print("triples, tests, successful, order needed", triples, count, ok, improved)


def compare():
    n = 6
    words = range(1 << n)
    def target(x):
        w = x.bit_count()
        if w < 3:
            return int(x & 3 == 3)
        if w == 3:
            return x & 1
        return int(w > 4 or x & 3 != 0)
    f = list(map(target, words))
    def base(x):
        return 2 + 2*((x >> 1) & 1) - f[x]
    def compress(z, r, bit):
        if z <= 2*r:
            return z
        if z >= 2*r+3:
            return z-2
        return 2*r + bit
    law = [[compress(base(x),r,a) if x.bit_count() == 3 else
            2*(x.bit_count() > 3) + f[x] for x in words] for r,a in product(range(2),repeat=2)]
    assert all(s[x] <= s[x | 1 << b] for s in law for x in words for b in range(n))
    U = tables(law)
    assert run(f,U,n,1,False) and not run(f,U,n,1)
    sides = [[x for x in words if f[x] == 1-i%2] for i in range(4)]
    err = [[sum(s[x] == i for s in law) for x in words] for i in range(4)]
    separate = sum(max(err[i][x] for x in side) for i,side in enumerate(sides))
    # First build the legal yes-to-no pairs to keep the check small.
    pairs = [(a,c) for a,c in product(*sides[:2]) if a.bit_count() < c.bit_count()]
    ordered = [(*p,*q) for p,q in product(pairs,repeat=2)
               if p[1].bit_count() <= q[0].bit_count()]
    charge = max(sum(err[i][x] for i,x in enumerate(row)) for row in ordered)
    gap = min(max(U[i][row[i-1]]-U[i][row[i]] for i in range(1,4)) for row in ordered)
    assert separate == 4 and charge == 2 and gap > 0
    print("ordered tuples, separate and ordered costs, minimum gap (units of 1/4)",
          len(ordered), separate, charge, gap)


if __name__ == "__main__":
    check_small()
    compare()
