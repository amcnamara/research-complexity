"""Finite checks of structural comparisons. Run with Python 3 and assertions on."""

from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random


def thresholds():
    # Scaled endpoints. The five columns are the possible ordered
    # (D versus D*, P, Q) combinations, including D>D* with P false.
    a, b, alpha, beta, N = 4, 18, 29, 37, 62
    U = N + 1
    columns = [(-1, 0, 0), (0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]
    count = reserved = edges = 0
    for H in (4, 5, 8, 11, 12):
        for B in (H, H+1, 2*H):
            h, mid = H//4, H//2
            offsets = [i + (B-H)*(i >= mid) for i in range(H)]
            lam = [min(j, mid) + max(0, j-mid-(B-H)) for j in range(B+1)]
            places = [beta+j if j < B-h else alpha+1+j-B for j in range(B)]
            assert len(set(places)) == B
            assert all(0 <= w <= alpha or beta <= w <= N for w in places)
            first, star, last = alpha-h+1, H+h+1, 2*H+2
            low = [1+i for i in range(H)]
            high = [star+1+i for i in range(H-h)] + [1+H+i for i in range(h)]
            assert sorted(low + high + [0, star, last]) == list(range(last+1))
            high_by_code = dict(zip(offsets, high))

            def table(w, bit):
                if w < first:
                    return 0
                if w <= alpha:
                    return high[H-h+w-first] if bit else 0
                if w < beta:
                    return star
                if w < beta+h and not bit:
                    return high[w-beta]
                return last

            # At each threshold the two cutoffs are determined separately.
            endpoints = [(next(w for w in range(U) if table(w, 0) >= j),
                          next(w for w in range(U) if table(w, 1) >= j))
                         for j in range(1, last+1)]
            assert all(y <= x for x, y in endpoints)

            for code in range(B):
                scores = {}
                for c, z, bit, w in product(range(5), range(2), range(2), range(U)):
                    d, p, q = columns[c]
                    # Original cut vector, computed without the new partition.
                    cuts = []
                    for j in range(B+1):
                        t = w >= beta+min(j, h) or bit and w >= first+max(0, j-B+h)
                        cuts.append(bool(q and (z or t) or
                                         z and p and w >= a+lam[j] or
                                         z and w >= b and (d > 0 or d == 0 and code >= j)))
                    assert cuts == sorted(cuts, reverse=True)
                    old = sum(cuts)-1 if cuts[0] and not cuts[-1] else None
                    G = q or z and (p or w >= b and d >= 0)
                    F = q and z or z and w >= b and d > 0
                    aa = q and not z
                    bb = z and p and not q and w < b
                    dd = z and w >= b and d == 0
                    assert (not F or G) and sum((aa, bb, dd)) == int(G and not F)
                    if aa:
                        base, pos = U+w, table(w, bit)
                    elif bb:
                        base, pos = U+w, max(0, w-a+1) if w < a+H else last
                    elif dd:
                        base, pos = U+places[code], high_by_code.get(code, last)
                    elif F:
                        base, pos = 2*U+w, last
                    else:
                        base, pos = w, 0
                    if old in offsets:
                        i = offsets.index(old)
                        assert pos == (low[i] if bb else high[i])
                        assert base == U+(a+i if bb else places[old])
                    if pos in low + high:
                        assert old == offsets[(low if pos in low else high).index(pos)]
                        reserved += 1
                    assert (pos == star) == (aa and alpha < w < beta)
                    assert (U+alpha < base < U+beta) == (pos == star)
                    assert int(q or z and p) + int(bool(z and w >= b)) == 1 or not (G and not F)
                    for j, (x, y) in enumerate(endpoints, 1):
                        # The code predicate is arbitrary off equality.
                        code_cut = high_by_code.get(code, last) >= j if d == 0 else not bit
                        b_cut = w >= a+j-1 if j <= H else w >= a+H
                        gate = (F or q and (w >= x or bit and w >= y) or z and p and b_cut or
                                z and w >= b and d >= 0 and code_cut)
                        assert bool(gate) == (pos >= j)
                    scores[c, z, bit, w] = (base, pos)
                    count += 1
                # A positive report at equality cannot change its code on
                # comparable inputs. Outside equality each score ignores code.
                for s, (base, pos) in scores.items():
                    for idx, v in enumerate(s):
                        nxt = s[:idx] + (v+1,) + s[idx+1:]
                        if nxt in scores:
                            b2, p2 = scores[nxt]
                            assert base <= b2 and pos <= p2
                            edges += 1
    print("guard states, reserved cases, ordered steps", count, reserved, edges)


def arrays():
    # Compare the row total to the cumulative weight on every scaled reset.
    # The fixed C cancels from all comparisons.
    count = 0
    for b, q in product((12, 16, 21), range(2, 7)):
        M = b*q
        for m in range(2, b-1):
            for a, d in product(range(m+1), range(m+1)):
                limit = (b-m-1)//(d+1)
                if not limit:
                    continue
                alpha, beta = q*(a+1), M*M-q*(m+1)+q*a+1
                inc = q*(d+1)-1
                rows = [q*a+1+z*inc for z in range(limit+1)]
                assert q*a + 1 == rows[0] <= rows[-1] <= M-q*(m+1-a)+1
                for r in range(1, M*limit):
                    z, rem = divmod(r, M)
                    w = (M-rem)*rows[z] + rem*rows[z+1]
                    assert w == M*(q*a+1) + r*inc
                    assert alpha+m < w < beta-m
                    assert q*a+1 < q*(a+1) <= q*(a+d+1)
                    assert 2*w - (2*w+1) == -1
                    count += 1
    print("interior reset weights", count)


def sampler():
    n = 625
    def upper(p):
        return sum(comb(n, j)*p**j*(25-p)**(n-j) for j in range(250, n+1))
    low = Fraction(upper(9), 25**n)
    high = 1 - Fraction(upper(11), 25**n)
    assert max(low, high) < Fraction(1, 4)
    assert Fraction(500**2, 4*n*19**2) == Fraction(100, 361) < Fraction(5, 18)
    assert 1 + Fraction(5, 18)*Fraction(1, 3) == Fraction(59, 54)
    assert 3*Fraction(59, 54)**3/4 < Fraction(49, 50)
    assert 501*Fraction(49, 50)**512 < 501*Fraction(1, 2**10) < 1
    print("exact endpoint tails, displayed as decimals", float(low), float(high))


def completions():
    # Four codes with two weight cycles and one sign cycle, scaled as
    # in the parent check. Graphs here are edge sets with labelled vertices.
    k, ell = 96, 5
    n, outside = k+ell, range(k+ell, 2*k)
    core, singles = range(n), range(2*ell, n)
    e = comb(n, 2) - 3*ell
    a0 = 7*k*k//10
    pairs = list(combinations(range(2*k), 2))
    rng = Random(20261226)
    upper = k*k//10

    def pair(u, v):
        return (u, v) if u < v else (v, u)

    def report(graph):
        degrees = [0]*(2*k)
        for a, b in graph:
            degrees[a] += 1
            degrees[b] += 1
        assert min(degrees) >= 1
        marks = {v for v, d in enumerate(degrees) if d >= k-1}
        return degrees, marks

    def observe(graph, seed):
        # Eight names, chosen adaptively from earlier answers.
        available = list(range(2*k))
        seen, bits = [], []
        for step in range(8):
            v = available.pop(seed % len(available))
            bits.extend(pair(u, v) in graph for u in seen)
            seen.append(v)
            seed = seed*17+step+1+sum((j+1)*b for j, b in enumerate(bits))
        return seen, bits

    tests = replayed = hits = 0
    for code in range(4):
        inside = set(combinations(core, 2))
        for i in range(ell):
            inside.remove((2*i, 2*i+1))
            selected = (code >> i) & 1 if i < 2 else int(i == ell-1)
            for anchor in (2*ell, 2*ell+1):
                inside.remove((2*i+selected, anchor))
        assert len(inside) == e
        cross = {(v, outside[(i+j) % len(outside)])
                 for i, v in enumerate(singles) for j in range(48)}
        cross.update([(0, n), (2, n), (2, n+1)])
        x = inside | cross
        degrees, marks = report(x)
        assert marks == set(core) and len(x) == e + len(singles)*48 + 3
        assert all(sum(pair(v, w) in inside for w in core if v != w) >= k-1 for v in core)
        assert max(degrees[v] for v in outside) < 0.8*k
        decoded = 0
        for v in core:
            ext = sum((v, w) in cross for w in outside)
            if 1 <= ext <= 2 and degrees[v]-ext == n-2:
                decoded |= 1 << (ext-1)
        assert decoded == code
        assert 25*len(x) >= 11*len(pairs)

        def complete(S):
            assert len(S) <= upper
            incidence = {v: 0 for v in outside}
            for u, v in S:
                if u in incidence:
                    incidence[u] += 1
                if v in incidence:
                    incidence[v] += 1
            z = min(incidence, key=incidence.get)
            assert 3*incidence[z] < k
            extra = [pair(z, u) for u in range(2*k) if u != z
                     and pair(z, u) not in S and pair(z, u) not in x]
            y = inside | (x & S) | {edge for edge in cross if z in edge}
            y.update(extra[:k-1-degrees[z]])
            for v in outside:
                y.add((next(u for u in core if (u, v) in cross), v))
            assert len(y) < a0
            y.update(sorted(cross-y)[:a0+code-len(y)])
            assert len(y) == a0+code and 25*len(y) <= 9*len(pairs)
            assert y & S == x & S
            assert report(y)[1] == marks | {z}
            return y

        settings = [set(), set(pairs[:upper]), set(pairs[-upper:]),
                    set(sorted(cross)[:upper]), set(sorted(x)[:upper])]
        settings += [set(rng.sample(pairs, upper)) for _ in range(24)]
        for S in settings:
            complete(S)
            tests += 1
        for _ in range(24):
            seeds = rng.sample(range(10**6), upper//comb(8, 2))
            transcripts = [observe(x, s) for s in seeds]
            S = {edge for names, _ in transcripts for edge in combinations(sorted(names), 2)}
            y = complete(S)
            assert transcripts == [observe(y, s) for s in seeds]
            tests += 1
            replayed += len(seeds)
            hits += len(S)
    print("completions, adaptive histories, union sizes summed", tests, replayed, hits)


if __name__ == "__main__":
    assert __debug__
    thresholds()
    arrays()
    sampler()
    completions()
