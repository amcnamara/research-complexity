"""Exact arithmetic controls for thresholds of nonnegative quadratic scores."""
from itertools import combinations, product
from math import isqrt


def mask(points):
    return sum(1 << v for v in points)


def bits(z):
    while z:
        v = z & -z
        yield v
        z ^= v


def value(weights, word):
    return sum(w for e, w in weights.items() if word & e == e)


def greedy(weights, cap):
    """Greedy path at t = 1/cap. Store amounts before scaling by t."""
    loads = {}
    take = {}
    for e, w in weights.items():
        assert e and w > 0
        z = min(w, min(cap - loads.get(v, 0) for v in bits(e)))
        take[e] = z
        for v in bits(e):
            loads[v] = loads.get(v, 0) + z
            assert 0 <= loads[v] <= cap
    tight = sum(v for v in loads if loads[v] == cap)
    assert all(take[e] == weights[e] or tight & e for e in weights)
    return take, tight


def long_tail():
    # Two dominant pairs. The remaining disjoint terms alternate
    # between singletons and pairs with 128 different weights.
    pairs = [3, 12]
    heavy = 1 << 400
    weights = {e: heavy for e in pairs}
    t = 4
    for j in range(128):
        size = 1 + j % 2
        weights[mask(range(t, t+size))] = 1 << j
        t += size
    tail = (1 << 128)-1
    all_tail = (1 << t)-16
    quota = heavy + tail
    take, tight = greedy(weights, tail)
    assert sum(take.values()) == 3*tail and tight == 15
    assert [e for e in weights if take[e] < weights[e]] == pairs
    for a, b in (pairs, pairs[::-1]):
        w = all_tail | a
        assert value(weights, w) == quota
        assert value(weights, a | b) >= quota
        assert all(value(weights, w ^ v) < quota for v in bits(w))
        for old, new in product(bits(a), bits(b)):
            assert value(weights, (w ^ old) | new) < quota
    # A singleton at the full quota creates the off-vertex control.
    z = 1 << t
    extended = dict(weights)
    extended[z] = quota
    assert value(extended, z) == quota and value(extended, all_tail) < quota
    assert all(value(extended, all_tail | e) == quota for e in pairs)
    print("Heavy pair fixture: positions, terms, exact quota ties, capped mass/limit:",
          t, len(weights), 2, sum(take.values()) // tail)


def miniature():
    """All 1024 supports of rank at most two on four points, two weight profiles."""
    words = range(16)
    terms = [mask(e) for size in (2, 1) for e in combinations(range(4), size)]
    stats = [0]*7

    def tree(weights, scale=2):
        # Evaluate one trace, including the exact residual decomposition.
        # At unit capacity every positive integer request fills an edge
        # or meets a previously filled vertex.
        const = weights.get(0, 0)
        w = {e: c for e, c in weights.items() if e and c}
        take, tight = greedy(w, 1)
        if sum(take.values()) < scale:
            take = dict.fromkeys(w, 0)
        mass = sum(take.values())
        assert tight.bit_count() <= 2*scale
        assert all(sum(c for e, c in take.items() if v & e)*scale <= mass for v in bits(15))
        groups = {}
        for e, c in w.items():
            if c == take[e]:
                continue
            v = (e & tight) & -(e & tight)
            assert v
            group = groups.setdefault(v, {})
            group[e ^ v] = group.get(e ^ v, 0) + c - take[e]
        children = {v: tree(g, scale**2) for v, g in groups.items()}
        z = sum(groups)
        for v, child in children.items():
            assert not v & child[0]
            z |= child[0]
        vals = [value(weights, x) for x in words]
        portions = [value(take, x) for x in words]
        for x in words:
            assert vals[x] == const + portions[x] + sum(
                ch[2][x] for v, ch in children.items() if x & v)
        small = [16*portions[x] <= mass and all(ch[3][x] for ch in children.values())
                 for x in words]
        large = [mass <= 16*portions[x] and all(ch[4][x] for ch in children.values())
                 for x in words]
        return z, 16*const+mass, vals, small, large, children

    for flags, powers in product(range(1 << len(terms)), (False, True)):
        weights = {e: (1 << (4*i)) if powers else 1 for i, e in enumerate(terms)
                   if flags >> i & 1}
        z, level, vals, sparse, dense, ch = tree(weights)
        order = sorted(ch, key=lambda v: -ch[v][1])
        p = order[0] if order else 0
        quotas = sorted(set(vals) - {0})
        for e, r in product(words, repeat=2):
            if not sparse[e] or not dense[r] or not vals[e]:
                continue
            for x in bits(e & ~r):
                n = (e ^ x) | r
                solo = not x & z or e & z == x
                if not x & z:
                    assert vals[e] <= vals[n]
                elif solo:
                    assert 16*vals[e] <= level + (ch[x][1] if x in ch else 0)
                for b in quotas:
                    if b > vals[e]:
                        break
                    if p and p != x and vals[e & ~p] < b and 16*b <= level + ch[p][1]:
                        assert vals[n] >= b
                        stats[0] += 1
                    failed = 0
                    if x == p and 16*b <= level + ch[p][1] and vals[r] < b:
                        failed = 1
                    elif x in ch and x != p and not any(v & r for v in order[:order.index(x)]):
                        failed = 2
                    if solo and not failed:
                        assert vals[n] >= b
                        stats[1] += 1
                        stats[2] += x == p
                        stats[3] += x in ch and x != p
                    elif vals[n] < b:
                        stats[4] += not solo and not failed
                        stats[5] += solo and failed == 1
                        stats[6] += solo and failed == 2
    assert stats == [33258, 32055, 7595, 6076, 46273, 6867, 796]
    print("Reserved, local, first, later, failures omitting isolation or either test:", stats)


def cube():
    """Three high seed leaves at m=13, k=4, c=2. Check all 8192 inputs."""
    m = 13
    words = range(1 << m)
    terms = {mask({(a*i+b) % m for i in range(1, 5)})
             for a in range(1, m) for b in range(m)}
    h = [any(w & t == t for t in terms) for w in words]
    losses = [w for w in words if not h[w] and
              all(w >> i & 1 or h[w | 1 << i] for i in range(m))]
    assert len(terms) == 78 and len(losses) == 247
    pins = [3, 3 << 6, 3 << 10]
    # Fill each unpinned slot by the conjunction of one qualifying image.
    image = mask(range(1, 5))
    one = {i: 1 for i in bits(image)}
    one.update({mask(e): 7 for e in combinations(range(1, 5), 2)})
    accepted = missed = 0
    for w in words:
        on = value(one, w) >= 46
        assert on == (w & image == image)
        y = [(1 << m)-1 if on else z for z in pins]
        assert all(h[o] == on for o in y)
        assert sum(o.bit_count() >= 2 for o in y)-1 == 2
        assert on <= h[w]
        accepted += on
        missed += h[w] and not on
    assert (accepted, missed) == (512, 5794)
    print("Prescribed image accepted, other winners missed:", accepted, missed)
    heavy = 1 << 32
    edges = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10,), (11,), (12,)]

    def leaf(j, star=False):
        data = [pins[j]] * len(words)
        for i in range(m):
            if pins[j] >> i & 1:
                continue
            if star:
                weights = {mask([i, q]): 1 for q in range(m) if q != i}
                weights[1 << i] = 1
                quota = 4
            else:
                weights = {mask((i+(j+1)*v) % m for v in e):
                           heavy if f < 2 else 1 << (f-2) for f, e in enumerate(edges)}
                quota = heavy+33
            flag = [value(weights, w) >= quota for w in words]
            for v in range(m):
                assert any(not flag[w] and flag[w | 1 << v] for w in words)
            for w in words:
                if star:
                    assert flag[w] == (bool(w >> i & 1) and w.bit_count() >= 4)
                data[w] |= int(flag[w]) << i
        assert all(w.bit_count() >= 2 for w in data)
        ans = [h[w] for w in data]
        piv = [(w, w | 1 << v) for w in words for v in range(m)
               if not ans[w] and ans[w | 1 << v]]
        shifts = {data[w] ^ data[n] for w, n in piv}
        assert len({w ^ n for w, n in piv}) == 13
        assert sum(1 << i in shifts for i in range(m)) == 11
        print("Leaf, star, essential inputs, singly pivotal slots:", j, star,
              len({w ^ n for w, n in piv}), sum(1 << i in shifts for i in range(m)))
        return data, ans

    def tree(leaves):
        data, ans = zip(*leaves)
        root = [sum(a) >= 2 for a in zip(*ans)]
        fp = sum(root[w] and not h[w] for w in words)
        fn = sum(h[w] and not root[w] for w in words)
        good = full = 0
        for w, n in product(terms, losses):
            full += all(not d[w] & ~d[n] for d in data)
            if all(a[w] <= a[n] for a in ans):
                assert root[w] <= root[n]
                good += 1
        print("Joint answers, joint words, root FP, FN:", good, full, fp, fn)
        return good, full, fp, fn

    leaves = [leaf(j) for j in range(3)]
    mixed = tree(leaves)
    stars = tree([leaf(0, True), leaf(1, True), leaves[2]])
    assert mixed == (19033, 10032, 6, 3169)
    assert stars == (12246, 0, 679, 0)


def private():
    """Reuse the quadratic rows from lb-residual-triples with mixed quadratic slots."""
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

    heavy = 1 << 200
    tail = [{A[0]}, {A[1]}, {A[2]}, set(A[3:5]), set(A[5:7]), set(A[7:9])]
    total = (1 << len(tail))-1

    def data(v, j):
        small = sum(1 << i for i, term in enumerate(tail) if term <= v)
        out = Z.copy()
        for i, (a, b, c) in enumerate(rows):
            one, pair = a in v, b in v and c in v
            w, z = (total, heavy) if j == 0 else (heavy, total)
            if w*one + z*pair + small >= heavy + total:
                out.update(W[i])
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
    long_tail()
    miniature()
    cube()
    private()
