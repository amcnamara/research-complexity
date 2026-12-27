"""Finite identities for law.md, cuts.md and order.md. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import log2
from random import Random
from collections import defaultdict


def sub(s):
    j = s
    while True:
        yield j
        if j == 0:
            return
        j = (j - 1) & s


def mass(x, n, p):
    return p**x.bit_count() * (1-p)**(n-x.bit_count())


def noise():
    # Every binary report on three bits, with an asymmetric pool.
    # The overwritten state may be chosen after seeing the pool.
    theta, rho = F(2, 7), F(4, 5)
    pool = {v: mass(v, 3, theta) for v in range(8)}
    thin = {v: {x: mass(x, v.bit_count(), rho) for x in sub(v)}
            for v in pool}
    totals = []
    scores = envelopes = 0
    for mask in range(1, 255):
        f = [mask >> x & 1 for x in pool]
        g = [sum(p*f[x] for x, p in thin[v].items()) for v in pool]
        q = sum(pool[v]*g[v] for v in pool)
        assert q == sum(f[x]*mass(x, 3, rho*theta) for x in pool)
        delta = {}
        for v in pool:
            for i in pool:
                d = sum((-1)**(i ^ j).bit_count() * g[v & ~i | j]
                        for j in sub(i))
                delta[v, i] = d
                if i & ~v == 0:
                    score = sum(p*f[x]*(-rho/(1-rho))**(i & ~x).bit_count()
                                for x, p in thin[v].items())
                    assert score == d
                    scores += 1
        a = {i: sum(pool[v]*abs(delta[v, i]) for v in pool) for i in pool}
        assert a[0] == q
        records = []
        for u in pool:
            actual = sum(pool[v]*max(g[v & ~u | j] for j in sub(u)) for v in pool)
            bound = sum(a[i] for i in sub(u))
            assert actual <= bound
            records.append((q, actual, bound))
            envelopes += 1
        totals.append(records)

    # Two regions. Optimize the probability of a joint output event
    # separately at each pair of pool vectors, before the thinning.
    rng = Random(966279)
    checks = 0
    for _ in range(120):
        masks = [rng.randrange(1, 255) for _ in range(2)]
        us = [rng.randrange(8) for _ in range(2)]
        E = [ij for ij in product(range(2), repeat=2) if rng.randrange(2)]
        old = cap = norm2 = F(0)
        for i, j in product(range(2), repeat=2):
            pair = [totals[(masks[l] if bit else 255-masks[l])-1][us[l]]
                    for l, bit in enumerate((i, j))]
            q, a, b = [a*b for a, b in zip(*pair)]
            if (i, j) in E:
                old += q
                cap += a
            norm2 += b*b/q
        gammas = []
        for m, u in zip(masks, us):
            g = [sum(p*(m >> x & 1) for x, p in thin[v].items()) for v in pool]
            gammas.append([[g[v & ~u | j] for j in sub(u)] for v in pool])
        def best(v, w):
            return max(sum(((1-a, a)[i]*(1-b, b)[j] for i, j in E), F(0))
                       for a, b in product(gammas[0][v], gammas[1][w]))
        opt = sum(pool[v]*pool[w]*best(v, w) for v in pool for w in pool)
        assert opt <= cap and cap*cap <= old*norm2
        checks += 1
    return scores, envelopes, checks


def entropy(d):
    return -sum(float(p)*log2(float(p)) for p in d.values() if p)


def mi(d):
    a, b = defaultdict(F), defaultdict(F)
    for (x, y), p in d.items():
        a[x] += p
        b[y] += p
    return entropy(a) + entropy(b) - entropy(d)


def copies():
    # Exact conditional probability laws, floating point only for logs.
    rng = Random(123168)
    checked = 0
    for _ in range(80):
        j = rng.randrange(1, 5)
        law = defaultdict(F)
        for _ in range(12):
            r = rng.randrange(1 << j)
            p = rng.randrange(1 << j) & ~r
            law[p, r] += rng.randrange(7)
        z = sum(law.values())
        law = {xy: a/z for xy, a in law.items() if a}
        for t in range(1, 6):
            joint = defaultdict(F)
            for (p, r), mass0 in law.items():
                dist = {p: mass0}
                opt = {u: b for (u, s), b in law.items() if s == r}
                base = sum(opt.values())
                for _ in range(1, t):
                    nn = defaultdict(F)
                    for v, a in dist.items():
                        for u, b in opt.items():
                            nn[u | v] += a*b/base
                    dist = nn
                for v, a in dist.items():
                    assert p & ~v == r & v == 0
                    joint[(p, r), v] += a
            assert sum(joint.values()) == 1
            assert mi(joint) <= j/t + t*mi(law) + 1e-10
            checked += 1
    return checked


def cuts():
    # Signs, repeated positions and both signs of one bit in a clause.
    # One bit per region suffices for the combinatorial test.
    rng = Random(3262)
    tests = passing = strict = 0
    for _ in range(120):
        g = rng.randint(2, 6)
        n = rng.randint(2, 10)
        clauses = []
        for i in range(n):
            h = rng.randrange(g)
            bits = [j for j in range(g) if j != h]
            lits = [(rng.choice(bits), rng.randrange(2))
                    for _ in range(rng.randint(1, 6))]
            lits += [lits[0]]
            clauses.append((h, rng.randrange(4), lits))

        def pair(x, i):
            h, table, lits = clauses[i]
            return (any((x >> b & 1) == s for b, s in lits),
                    bool(table >> (x >> h & 1) & 1))

        def captured(c, i):
            h, _, lits = clauses[i]
            return (c >> h & 1) and all(not (c >> b & 1) for b, _ in lits)

        todo, parts = set(range(n)), []
        while todo:
            v = max(len(set(b for b, _ in clauses[i][2])) for i in todo)
            batch = max(({i for i in todo if captured(c, i)}
                         for c in range(1 << g)), key=len)
            assert len(batch)*(v+1)**(v+1) >= len(todo)*v**v
            assert (len(batch)**.5 <= 2*((v+1)**(v+1)/v**v)**.5
                    * (len(todo)**.5-(len(todo)-len(batch))**.5) + 1e-12)
            parts.append(batch)
            todo -= batch

        for x in range(1 << g):
            groups = [{i for i in batch if not pair(x, i)[1]} for batch in parts]
            chosen = set.union(*groups)
            if not all(any(pair(x, i)) for i in range(n)):
                continue
            assert all(pair(x, i)[0] for i in chosen)
            assert all(pair(x, i)[1] for i in range(n) if i not in chosen)
            passing += 1
            sl = [y for y in range(1 << g) if y.bit_count() == x.bit_count()
                  and all(pair(y, i)[0] for i in chosen)]
            implied = {i for i in range(n) if all(pair(y, i)[0] for y in sl)}
            assert chosen <= implied
            strict += int(chosen < implied)
        tests += 1
    return tests, passing, strict


if __name__ == "__main__":
    print("scores, overwrite envelopes, joint events", noise())
    print("conditional unions", copies())
    print("cut systems, passers, extra implications", cuts())


def divergence(a, b):
    return sum(float(p)*log2(float(p/b[x])) for x, p in a.items() if p)


def verify_reads():
    # Random restrictions to a subset of passing assignments.
    # Full prefixes give the per-position divergence, even when an
    # earlier batch only queried some intervening coordinates.
    rng = Random(45260)
    count = skips = 0
    for _ in range(140):
        size = 6
        laws = [F(1, 2), F(1, 5), F(1, 18)]
        beta = rng.choice(laws)
        bits = list(product(range(2), repeat=size))
        ref = {x: beta**sum(x)*(1-beta)**(size-sum(x)) for x in bits}
        rows = []
        for i in range(size):
            labels = []
            for _ in range(3):
                signs = {v: rng.randrange(2) for v in range(size)
                         if v != i and rng.randrange(3) != 0}
                labels.append((signs, rng.randrange(2)))
            rows.append(labels)

        def vectors(x, h):
            raw = tuple(not any(x[j] == b for j, b in signs.items())
                        for signs, _ in rows[h])
            pred = tuple(x[h] == s for _, s in rows[h])
            return raw, pred

        def good(x):
            return all(not (a and b) for h in range(size)
                       for a, b in zip(*vectors(x, h)))

        keep = {x: ref[x] for x in bits if good(x) and rng.randrange(5)}
        if not keep:
            continue
        total = sum(keep.values())
        law = {x: p/total for x, p in keep.items()}
        pre = defaultdict(F)
        for x, p in law.items():
            for j in range(size+1):
                pre[x[:j]] += p

        def hv(x, j):
            u = x[:j]
            return divergence({a: pre[u+(a,)]/pre[u] for a in [0, 1]},
                              {0: 1-beta, 1: beta})

        full = sum(float(p)*sum(hv(x, j) for j in range(size))
                   for x, p in law.items())
        assert abs(full-divergence(law, ref)) < 1e-10
        for h in range(size):
            joint = defaultdict(F)
            bound = 0
            for x, p in law.items():
                joint[vectors(x, h)] += p
                jobs = [signs for signs, _ in rows[h]]
                charge = hv(x, h)
                for j in range(size):
                    if j == h:
                        continue
                    read = any(j in c for c in jobs)
                    if j > h and read:
                        charge += hv(x, j)
                    if j > h and not read:
                        skips += 1
                    jobs = [c for c in jobs if c.get(j) != x[j]]
                assert len(jobs) == sum(vectors(x, h)[0])
                bound += float(p)*charge
            assert mi(joint) <= bound + 1e-9
            count += 1
    return count, skips


def compulsory_reads():
    tested = 0
    for d in range(2, 10):
        for last in range(d):
            for x in range(1 << d):
                if x & ~(1 << last):
                    continue
                y = x ^ (1 << last)
                for h in range(d):
                    if h == last:
                        continue
                    assert bool(x & ~(1 << h)) != bool(y & ~(1 << h))
                    tested += 1
    return tested


if __name__ == "__main__":
    print("query charges, skipped positions", verify_reads())
    print("mandatory reads", compulsory_reads())
