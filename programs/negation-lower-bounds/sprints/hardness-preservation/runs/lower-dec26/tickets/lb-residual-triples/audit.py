"""Finite controls for induced triple quotas. Use Python 3 without optimization."""
from collections import Counter
from itertools import combinations, product
from math import comb, isqrt


def mask(points):
    value = 0
    for p in points:
        value |= 1 << p
    return value


def count(edges, word):
    return sum(word & e == e for e in edges)


def dependencies():
    """Background of density one half. The center is retained."""
    d = 8
    common = [mask((0, i+1)) for i in range(d)]
    separate = [mask((2*i, 2*i+1)) for i in range(d)]
    shared = Counter(count(common, x) for x in range(1 << (d+1)))
    disjoint = Counter(count(separate, x) for x in range(1 << (2*d)))
    pair = Counter(count(common, x | 1) for x in range(0, 1 << (d+1), 2))
    assert pair == {i: comb(d, i) for i in range(d+1)}
    assert shared == pair + Counter({0: 1 << d})
    assert disjoint == {i: comb(d, i)*3**(d-i) for i in range(d+1)}
    print("Zero counts with joint link, disjoint link, both endpoints retained:",
          shared[0], disjoint[0], pair[0])

    # Small-scale choices D=2, terminal cutoff 8. First take pair {0,1},
    # then singleton p. Its off-vertex count must use the original family.
    for p in (1, 34):
        edges = [mask((0, 1, i+2)) for i in range(32)]
        residual = [mask((p, 35+2*i, 36+2*i)) for i in range(32)]
        graph = edges + residual
        w = mask([0, 1, 2, 3])
        r = mask([2, 3, 35, 36, 37, 38])
        n = (w ^ 1) | r
        assert len(set(graph)) == len(graph) == 64
        assert [e for e in graph if e & 3 != 3] == residual
        assert len(edges)*4 > len(graph) and len(residual) > 8
        assert max(sum(e & y == y for e in residual)
                   for y in map(mask, combinations(range(99), 2))) == 1
        assert all(e & (1 << p) for e in residual)
        for core, h in ((3, graph), (1 << p, residual)):
            link = [e ^ core for e in h if e & core == core]
            # The deterministic core premises use the count comparison
            # and singleton level, independently of (4) and (6).
            assert count(h, w) <= len(link)//16 == 2 <= count(link, r)
        off = [e for e in graph if not (e & (1 << p))]
        assert count(graph, w) == 2
        assert (len(off), count(off, w), count(graph, n)) == (
            (0, 0, 2) if p == 1 else (32, 2, 0))
        print("First singleton, original off-vertex edges, off-vertex hits, new count:",
              p, len(off), count(off, w), count(graph, n))


def miniature():
    """Exercise Trace on every simple triple family on five vertices."""
    words = range(32)
    vertices = [1 << i for i in range(5)]
    pairs = [mask(e) for e in combinations(range(5), 2)]
    triples = [mask(e) for e in combinations(range(5), 3)]

    def counts(edges):
        return [count(edges, w) for w in words]

    local = reserve = no_pair = no_first = no_later = 0
    for flags in range(1 << len(triples)):
        graph = [e for i, e in enumerate(triples) if flags >> i & 1]
        hits = counts(graph)
        degrees = {v: sum(bool(e & v) for e in graph) for v in vertices}
        tails = [min((v for v in vertices if e & v), key=lambda v: (degrees[v], v))
                 for e in graph]
        assert all(tails.count(v)**3 <= 27*len(graph)**2 for v in vertices)
        assert all(hits[w] <= count(tails, w) for w in words)

        stages = []
        rem = graph
        # Use a maximum-codegree pair followed by maximum-degree singletons
        # to arrange nontrivial histories in this very small example.
        while len(rem) > 1:
            options = vertices if stages else pairs
            s = max(options, key=lambda z: sum(e & z == z for e in rem))
            link = [e ^ s for e in rem if e & s == s]
            assert link
            stages.append((s, counts(rem), counts(link)))
            rem = [e for e in rem if e & s != s]
        single = [(s, pay) for s, _, pay in stages if s in vertices]
        groups = [s for s, _, _ in stages if s in pairs]
        terminal = counts(rem)
        if single:
            p, level = single[0]
            off = counts([e for e in graph if not e & p])
        for w, r in product(words, repeat=2):
            if not hits[w] or any(pre[w] > pay[r] for _, pre, pay in stages):
                continue
            for x in vertices:
                if not w & x or r & x:
                    continue
                n = (w ^ x) | r
                kept = not any(w & s == s and x & s for s in groups)
                end = terminal[w] <= terminal[r] or all(not e & x for e in rem)
                for b in range(1, hits[w]+1):
                    if single and x != p and off[w] < b <= level[r]:
                        assert hits[n] >= b
                        reserve += 1
                    if not end:
                        continue
                    # Use the incident edges paid on the background as
                    # levels. The first-hole test may force b directly.
                    failed = 0
                    for j, (v, cost) in enumerate(single):
                        if v == x:
                            if j == 0 and b <= cost[r] and hits[r] < b:
                                failed = 1
                            if j and not any(v0 & r for v0, _ in single[:j]):
                                failed = 2
                    if kept and not failed:
                        assert hits[n] >= b
                        local += 1
                    if hits[n] < b:
                        no_pair += not kept and not failed
                        no_first += kept and failed == 1
                        no_later += kept and failed == 2
    assert (local, reserve, no_pair, no_first, no_later) == (82612, 37023, 62014, 8972, 4)
    print("Local, reserved, drops omitting group, first or later test:",
          local, reserve, no_pair, no_first, no_later)


def cube():
    """Evaluate three actual leaves on all 8192 inputs, and use two full stars."""
    m = 13
    words = range(1 << m)
    terms = {mask((a*i+b) % m for i in range(1, 5))
             for a in range(1, m) for b in range(m)}
    h = [any(w & t == t for t in terms) for w in words]
    losses = [w for w in words if not h[w] and
              all(w >> i & 1 or h[w | 1 << i] for i in range(m))]
    assert len(terms) == 78 and len(losses) == 247
    pins = [3, 3 << 6, 3 << 10]

    # The same three seed leaves can compute one prescribed image.
    # The count test agrees with a single shared four-input conjunction.
    image = mask(range(1, 5))
    complete = [mask(e) for e in combinations(range(1, 5), 3)]
    accepted = missed = 0
    for w in words:
        on = count(complete, w) >= 4
        assert on == (w & image == image)
        supplied = [(1 << m)-1 if on else z for z in pins]
        assert sum(y.bit_count() >= 2 for y in supplied)-1 == 2
        assert all(h[y] == on for y in supplied)
        root = sum(h[y] for y in supplied) >= 2
        assert root == on and root <= h[w]
        accepted += root
        missed += h[w] and not root
    assert (accepted, missed) == (512, 5794)
    print("Single image accepted, other seed winners missed:", accepted, missed)

    def leaf(j, stars=False):
        data = [pins[j]] * len(words)
        for i in range(m):
            if pins[j] >> i & 1:
                continue
            def shifted(a, b):
                return mask((i, (i+a) % m, (i+b) % m))
            pair = {shifted(1, v) for v in range(2, m)}
            matching = {shifted(v, v+1) for v in range(1, m, 2)}
            if stars:
                edges = {shifted(a, b) for a, b in combinations(range(1, m), 2)}
            else:
                edges = (pair, matching, pair | matching)[j]
            assert len(edges) == (66 if stars else (11, 6, 16)[j])
            for w in words:
                on = count(edges, w) >= (1 if stars or j < 2 else 2)
                if stars:
                    assert on == (bool(w >> i & 1) and w.bit_count() >= 3)
                if on:
                    data[w] |= 1 << i
        assert all(y.bit_count() >= 2 for y in data)
        answers = [h[y] for y in data]
        pivotal = [(w, w | 1 << i) for w in words for i in range(m)
                   if not answers[w] and answers[w | 1 << i]]
        shifts = {data[w] ^ data[n] for w, n in pivotal}
        stats = (len({w ^ n for w, n in pivotal}), sum(1 << i in shifts for i in range(m)))
        assert stats == ((12 if j == 0 and not stars else 13), 11)
        print("Leaf, full star, essential arguments and singly pivotal slots:", j, stars, stats)
        return data, answers

    def tree(leaves):
        data, answers = zip(*leaves)
        root = [sum(v) >= 2 for v in zip(*answers)]
        fp = sum(root[w] and not h[w] for w in words)
        fn = sum(h[w] and not root[w] for w in words)
        good = full = 0
        for w, n in product(terms, losses):
            full += all(not d[w] & ~d[n] for d in data)
            if all(a[w] <= a[n] for a in answers):
                assert root[w] <= root[n]
                good += 1
        print("Joint answers, joint data, root FP, FN:", good, full, fp, fn)
        return good, full, fp, fn

    leaves = [leaf(j) for j in range(3)]
    mixed = tree(leaves)
    stars = tree([leaf(0, True), leaf(1, True), leaves[2]])
    assert mixed == (16835, 10242, 192, 1639)
    assert stars == (11518, 0, 805, 0)


def private():
    """Reuse the quadratic rows from lb-residual-induced with new triple slots."""
    m = 65537
    assert all(m % i for i in range(2, isqrt(m)+1))
    rows = [(11431, 13959, 19015), (22648, 28256, 39472),
            (24544, 30176, 41440), (21905, 27305, 38105), (3011, 6157, 12449)]
    W = list(map(frozenset, rows))
    Z = {54698, 55081, 717}
    A = [1796, 4900, 7907, 1571, 1487, 5057, 716, 33003, 9921]
    R = Z | set(A)
    U = set().union(*W)
    X = U | R
    assert len(X) == 27 and len(U) == 15
    terms = set()
    for a, b, c in product(X, repeat=3):
        seq = [a, b, c]
        for _ in range(3):
            seq.append((2*seq[-1] - seq[-2] + a-2*b+c) % m)
        term = frozenset(seq)
        if len(term) >= 3 and term <= X:
            terms.add(term)
    assert terms == set(W)

    def seed(v):
        assert v <= X
        return any(t <= v for t in terms)

    graphs = [[], []]
    for a, b, c in rows:
        graphs[0].append([{b, c, t} for t in [a] + A])
        graphs[1].append([{a, b, c}] + [{a, y, z} for y, z in zip(A[::2], A[1::2])])

    def data(v, j):
        out = Z.copy()
        for row, edges in zip(W, graphs[j]):
            if any(e <= v for e in edges):
                out.update(row)
        return out

    for i, j in product(range(5), range(2)):
        loss = R | (W[i] - {rows[i][j]})
        assert not seed(loss)
        assert seed(data(W[i], j)) and seed(data(loss, j))
        assert not seed(data(loss, 1-j))
    errors = [0, 0]
    both = 0
    bits = sorted(U)
    for code in range(1 << len(bits)):
        v = {p for i, p in enumerate(bits) if code >> i & 1}
        assert seed(R | v) == seed(v)
        wrong = []
        for j in range(2):
            assert seed(data(v, j)) == seed(v)
            wrong.append(seed(data(R | v, j)) != seed(v))
            errors[j] += wrong[-1]
        both += all(wrong)
    designated = other = accepted = 0
    for labels in product(range(2), repeat=5):
        loss = X - {rows[i][j] for i, j in enumerate(labels)}
        assert not seed(loss)
        for i, j in enumerate(labels):
            designated += data(W[i], j) <= data(loss, j)
            other += data(W[i], 1-j) <= data(loss, 1-j)
        agree = all(seed(data(loss, j)) for j in range(2))
        assert agree == (len(set(labels)) == 2)
        accepted += agree
    print("Padded errors, joint errors, designated, opposite, joint acceptance:",
          errors, both, designated, other, accepted)
    assert errors == [7**5-6**5, 7**5-4**5]
    assert both == 7**5-6**5-4**5+3**5
    assert (designated, other, accepted) == (160, 0, 30)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization")
    dependencies()
    miniature()
    cube()
    private()
