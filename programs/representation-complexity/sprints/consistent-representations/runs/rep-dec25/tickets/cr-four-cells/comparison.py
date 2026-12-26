"""Check the lower proof by exact fractional deletion, independently of the row bound."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random

G = range(8)
D = {0, 1, 2, 4}
A = {0, 3, 5, 6}
planes = [tuple((i & m).bit_count() % 2 for i in G) for m in (7, 1, 2, 4)]
opposite = tuple(min(i, i ^ 7) for i in G)
maps = planes + [opposite]
stats = Counter()


def incidence():
    off = set(G) - D
    charges = Counter()
    for c, q in zip((0, 1, 2, 4), planes, strict=True):
        test = {i for i in G if q[i] == q[c]}
        assert test & D == {c} and test - D == off - {c ^ 7}
        charges.update(test - D)
        assert {i for i in G if opposite[i] == opposite[c]} == {c, c ^ 7}
    assert charges == Counter({c: 3 for c in off})
    assert {c ^ 7 for c in D} == off
    assert {c for c in G if not planes[0][c]} == A
    for q in maps:
        assert all(q[i ^ j] == q[i] ^ q[j] for i, j in product(G, repeat=2))


def prices(table, q):
    """Return the exact best test coefficient by class, with a witness cap.

    table[(parity, atom weight)] counts repeated atoms. Remove heavy atoms
    first, splitting the last one. Check the residual and the witness cap.
    """
    by_cell = [Counter() for _ in G]
    totals = [0] * 8
    for (c, w), k in table.items():
        assert w >= 0 and k >= 0
        if w and k:
            by_cell[c][w] += k
            totals[c] += k*w
    price = []
    for u in range(max(q) + 1):
        part = [c for c in G if q[c] == u]
        j = max(part, key=totals.__getitem__)
        rest = sum(totals[c] for c in part if c != j)
        missing = max(totals[j] - rest, 0)
        kept = totals[j] - missing
        assert all(2*(kept if c == j else totals[c]) <= kept + rest for c in part)
        cost = F()
        if missing:
            for w, k in sorted(by_cell[j].items(), reverse=True):
                take = min(missing, w*k)
                cost += F(take, w)
                missing -= take
                if not missing:
                    clipped = sum(min(w, a)*v for a, v in by_cell[j].items())
                    assert cost*w == clipped - rest
                    stats["split removals"] += int(0 < take % w)
                    break
        assert not missing
        price.append(cost)
    return price


def product_check():
    rng = Random(208)
    for q in maps:
        h = max(q) + 1
        one = Counter((q.index(i), 1) for i in range(h))
        for trial in range(201):
            def sample():
                return Counter((rng.randrange(8), rng.choice((0, 1, 1, 3, 5, 17, 301)))
                               for _ in range(rng.randrange(1, 20)))
            f, g = (one, one) if not trial else (sample(), sample())
            fg = Counter()
            for ((i, a), k), ((j, b), l) in product(f.items(), g.items()):
                fg[i ^ j, a*b] += k*l
            r, s, z = (prices(t, q) for t in (f, g, fg))
            for u in range(h):
                assert z[u] <= sum(r[v]*s[v ^ u] for v in range(h)) <= h*max(r)*max(s)
                stats["product classes"] += 1
            if not trial:
                assert max(r) == max(s) == 1 and z[0] == h
                stats["sharp factors"] += 1


def bound(table, lengths):
    b = prod(comb(m, m//2) for m in lengths)
    for q in maps:
        power = 2 if q == opposite else 1
        scale_squared = b*b * max(1, sum(lengths)-1)**power
        if max(lengths) >= 5 and min(lengths) >= 5:
            cell = 1 << (sum(lengths)-3)
            if scale_squared < cell*cell:
                stats[f"nontrivial rank {power}"] += 1
        assert max(prices(table, q))**2 <= scale_squared
        stats["quadratic comparisons"] += 1


def scores():
    rng = Random(3901)
    # Dense fields and interactions on individual bits. Every coefficient is nonzero.
    for lengths in ((0, 0, 0), (3, 0, 2), (6, 1, 0), (2, 2, 2), (5, 5, 5)):
        n = sum(lengths)
        labels = [1 << j for j, r in enumerate(lengths) for _ in range(r)]
        for _ in range(8):
            coeff = [[rng.choice((-9, -2, -1, 1, 3, 7)) for _ in range(i+1)]
                     for i in range(n)]
            z = [0] * (1 << n)
            c = [0] * (1 << n)
            for x in range(1, 1 << n):
                i = x.bit_length()-1
                y = x ^ (1 << i)
                z[x] = z[y] + coeff[i][i] + sum(coeff[i][j] for j in range(i) if y >> j & 1)
                c[x] = c[y] ^ labels[i]
            offset = min(z)
            bound(Counter((u, 1 << (v-offset)) for u, v in zip(c, z, strict=True)), lengths)
            # Check the separation of doubled energy at actual even cuts.
            for d in {0, len(z)-1, *(rng.randrange(len(z)) for _ in range(48))}:
                if c[d]:
                    continue
                for x, e in enumerate(z):
                    a, b = x & d, x & ~d
                    assert c[x] == c[x ^ d] == c[a] ^ c[b]
                    assert e + z[x ^ d] + z[0] + z[d] == z[a] + z[a ^ d] + z[b] + z[b ^ d]
                stats["full-word mask checks"] += 1

    # Count-symmetric quadratics on larger cubes where cardinality alone fails.
    for n in (5, 9, 13, 17):
        for _ in range(5):
            a, b, c = [rng.choice((-2, -1, 1, 2)) for _ in range(3)]
            table = Counter()
            for i, j, k in product(range(n+1), repeat=3):
                z = (a*i+b*j+c*k-n)**2 + (i-j)**2
                table[(i % 2) + 2*(j % 2) + 4*(k % 2), z] += comb(n, i)*comb(n, j)*comb(n, k)
            high = max(v for _, v in table)
            bound(Counter({(u, 1 << (high-v)): w for (u, v), w in table.items()}), (n,)*3)
    for n in (151, 191, 221):
        # The last two blocks are free, aggregated separately by parity.
        table = Counter()
        for i in range(n+1):
            w = 1 << (3*((n-n//2)**2 - (i-n//2)**2))
            for rest in range(4):
                table[2*rest + i % 2, w] += comb(n, i) << (2*n-2)
        bound(table, (n,)*3)


def cut_totals():
    for n in range(250):
        b = lambda k: comb(k, k//2)
        assert sum(comb(n, j)*b(j)*b(n-j) for j in range(0, n+1, 2)) == b(n)**2
        for j in range(2, n, 2):
            assert 4*(j-1)*max(1, n-j-1) <= (n-1)**2
            stats["proper cut sizes"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    incidence()
    product_check()
    cut_totals()
    scores()
    print(dict(stats))
