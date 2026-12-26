"""Exact checks for central faces, symmetric proofs and moving collisions."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations
from math import factorial, lcm, comb
from random import Random

from anchor import ch, fo, tr


def subsets(seq):
    t = tuple(seq)
    for r in range(len(t)+1):
        for s in combinations(t, r):
            yield frozenset(s)


def orient_complement(n, missing):
    # Even degrees via a dummy label, then orient along closed trails.
    adj = [set() for _ in range(n+1)]
    for i, j in combinations(range(n), 2):
        if (i, j) not in missing:
            adj[i].add(j)
            adj[j].add(i)
    for i in range(n):
        if len(adj[i]) % 2:
            adj[i].add(n)
            adj[n].add(i)
    directed = set()
    for root in range(n):
        i = root
        while adj[i]:
            j = min(adj[i])
            adj[i].remove(j)
            adj[j].remove(i)
            if n not in (i, j):
                directed.add((i, j))
            i = j
        assert i == root
    assert not any(adj)
    assert {ch.pair(e) for e in directed} == set(combinations(range(n), 2))-missing
    return directed


def check_face(n, e):
    d = orient_complement(n, e)
    for i in range(n):
        counts = [sum(a[k] == i for a in d) for k in (0, 1)]
        assert abs(counts[0]-counts[1]) <= 1
        assert min(counts) >= n//3


def matchings(v):
    if not v:
        yield set()
        return
    a = min(v)
    yield from matchings(v-{a})
    for b in v-{a}:
        for rem in matchings(v-{a, b}):
            yield rem | {(a, b)}


@cache
def symmetric_deficit(labels):
    r = len(labels)
    if r <= 3:
        return fo.deficit(labels).copy()
    result = Counter()
    w = Fraction(1, comb(r, r//2))
    for a in combinations(labels, (r+1)//2):
        b = tuple(i for i in labels if i not in a)
        lower = symmetric_deficit(b)
        ch.inc(result, lower, w)
        for i in a:
            for f, sign in ((symmetric_deficit(tuple(sorted(b+(i,)))), 1), (lower, -1)):
                for e, c in f.items():
                    ch.plus(result, e | ch.star(i, a), sign*w*c)
        for j in b:
            for e, c in symmetric_deficit(tuple(sorted(a+(j,)))).items():
                ch.plus(result, e | ch.star(j, b), w*c)
    return ch.clean(result)


def central():
    rng = Random(68)
    count = 0
    for n in range(3, 9):
        for e in matchings(set(range(n))):
            if n < 6 and e:
                continue
            check_face(n, e)
            count += 1
    print("all free graphs through 8", count)
    for n in range(9, 32):
        edges = list(combinations(range(n), 2))
        for _ in range(40):
            rng.shuffle(edges)
            e, used = set(), Counter()
            for i, j in edges:
                if max(used[i], used[j]) < n//3-1:
                    e.add((i, j))
                    used.update((i, j))
            check_face(n, e)
        if n % 3 == 0:
            # One extra free comparison at the high-degree label.
            k = n//3
            d = orient_complement(n, {(0, i) for i in range(1, k+1)})
            assert min(sum(a[h] == 0 for a in d) for h in (0, 1)) == k-1
    print("920 maximal graphs on 9..31 plus boundary controls")
    for n in range(3, 7):
        labels = tuple(range(n))
        base = fo.deficit(labels).copy()
        base.update(ch.star(i, labels) for i in labels)
        avg = Counter()
        for pi in permutations(labels):
            for w, c in base.items():
                avg[fo.rename(w, pi)] += c
        avg = ch.clean(Counter({w: Fraction(c, factorial(n)) for w, c in avg.items()}))
        assert ch.reduce_poly(avg) == {ch.EMPTY: 1}
        assert len(avg) >= comb(n-1, n//3)
        assert all(tr.one_cycle(w) or any(ch.star(i, labels) <= w for i in labels)
                   for w in avg)
        print("ordering", n, tr.frequencies(avg), "denominator",
              lcm(*(c.denominator for c in avg.values())))
        rec = symmetric_deficit(labels).copy()
        rec.update(ch.star(i, labels) for i in labels)
        assert ch.reduce_poly(rec) == {ch.EMPTY: 1}
        for i in range(n-1):
            names = list(labels)
            names[i], names[i+1] = names[i+1], names[i]
            assert all(rec[fo.rename(w, names)] == c for w, c in rec.items())
        print("recursive", n, tr.frequencies(rec), "denominator",
              lcm(*(c.denominator for c in rec.values())))


def rotations():
    for p in (5, 7, 11, 13, 17):
        count = 0
        minimum = None
        for ds in subsets(range(1, (p+1)//2)):
            if not any((-a-b) % p in ds for a in ds for b in ds):
                continue
            count += 1
            e = frozenset((i, (i+j) % p) for i in range(p) for j in ds)
            assert ch.cycle(e) and len(e) >= 2*p
            triangles = {frozenset((i, j, k)) for i, j in e for b, k in e
                         if j == b and (k, i) in e}
            assert len(triangles) >= p and len(triangles) % p == 0
            if p <= 7:
                # A translation sends the image of 0 back to 0.
                maps = ((0,)+order for order in permutations(range(1, p)))
                aut = [g for g in maps if all((g[i], g[j]) in e for i, j in e)]
                assert all(all(g[i] == (i*g[1]) % p for i in range(p)) for g in aut)
                orbit = factorial(p-1)//len(aut)
                assert orbit >= factorial(p-2)
                minimum = orbit if minimum is None else min(minimum, orbit)
        print("rotations", p, "triangle patterns", count, "min enumerated orbit", minimum)
    for n in range(3, 4097):
        sizes, den, depth = {n}, 1, 0
        while sizes:
            assert max(sizes)-min(sizes) <= 3
            z = min(sizes)
            multiple = comb(z, z//2)
            for j in range(z+1, max(sizes)+1):
                multiple *= j
            child = set()
            for s in sizes:
                assert multiple % comb(s, s//2) == 0
                child.update(q for q in (s//2, s//2+1, (s+1)//2+1) if q > 3)
            den *= multiple
            sizes = child
            depth += 1
        assert den.bit_length() <= 2*n + 8*(1+n.bit_length())**2
    print("depth denominators through 4096")


def functional(n):
    rows = range(n+1)
    holes = range(n)
    u = [frozenset((i, j) for i in rows) for j in holes]
    base = Counter()
    for i in rows:
        r = frozenset((i, j) for j in holes)
        base[ch.EMPTY, r] += 1
        for x in subsets(r):
            if len(x) >= 2:
                base[x, ch.EMPTY] -= (-1)**len(x)
    for col in u:
        for x in subsets(col):
            if len(x) >= 2:
                base[x, ch.EMPTY] += (-1)**len(x)
    out = Counter()
    for s in subsets(holes):
        empty = frozenset().union(*(u[j] for j in s))
        z = Fraction((-1)**len(s), 1+len(s))
        for (x, y), c in base.items():
            if not x & empty:
                out[x, y | empty] += z*c
    out = ch.clean(out)
    for x, y in out:
        if x:
            assert len(x) >= 2 and min(len(set(a)) for a in zip(*x)) == 1
        else:
            assert any(all((i, j) in y for j in holes) for i in rows)
    for group in (0, 1):
        for i in range(n-group):
            def swap(z):
                a = list(z)
                if a[group] in (i, i+1):
                    a[group] = 2*i+1-a[group]
                return tuple(a)
            for (x, y), c in out.items():
                assert out[frozenset(map(swap, x)), frozenset(map(swap, y))] == c
    den = lcm(*(c.denominator for c in out.values()))
    assert lcm(*range(1, n+2)) % den == 0
    # Exact multilinear expansion with a dense array of integer numerators.
    p = [0]*(1 << (n*(n+1)))
    for (x, y), c in out.items():
        pos = sum(1 << (i*n+j) for i, j in x)
        neg = sum(1 << (i*n+j) for i, j in y)
        a = int(c*den)
        t = neg
        while t:
            p[pos | t] += -a if t.bit_count() % 2 else a
            t = (t-1) & neg
        p[pos] += a
    assert p[0] == den and p.count(0) == len(p)-1
    print("functional", n, len(out), str(sum(map(abs, out.values()))),
          max(len(x | y) for x, y in out), "denominator", den)


def cyclic(k):
    # 2k rows and 2k-1 holes. Positive literals are represented by
    # their row names on the fixed paired board. Negatives can be
    # discarded for this check, since fixing a column fixes its positives.
    n = 2*k-1
    hit, fixed, counts = 0, 0, Counter()
    for s in subsets(range(2*k)):
        if not any({j, j+k} <= s for j in range(k)):
            continue
        hit += 1
        length = next(d for d in range(1, k+1)
                      if all((a//k)*k+(a+d) % k in s for a in s))
        assert k % length == 0
        h = k//length
        assert sum({j, j+k} <= s for j in range(k)) >= h
        if length == 1:
            fixed += 1
            assert len(s) == 2*k
        counts[length] += 1
    assert hit == 4**k - 3**k and fixed == 1
    assert all(num % length == 0 for length, num in counts.items())
    print("moving pairs", k, "active", hit, "by period", sorted(counts.items()),
          "full paired orbit", factorial(2*k)//2**k)
    if k <= 4:
        y = frozenset((i, i % k) for i in range(2*k))
        orbit = {frozenset((pi[i], j) for i, j in y)
                 for pi in permutations(range(2*k))}
        assert len(orbit) == factorial(2*k)//2**k
        # All active rows in the same hole instead. Permuting rows has no cost.
        assert len({frozenset((pi[i], 0) for i in range(2*k))
                    for pi in permutations(range(2*k))}) == 1
    assert n >= k


if __name__ == "__main__":
    central()
    rotations()
    for width in (1, 2, 3, 4):
        functional(width)
    for size in (2, 3, 4, 5, 7, 8, 9):
        cyclic(size)
