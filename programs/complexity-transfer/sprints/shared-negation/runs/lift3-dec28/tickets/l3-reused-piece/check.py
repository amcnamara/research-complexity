"""Finite controls for one physical descending chain and the affine band tests."""
from itertools import combinations, product


def space_dim(row):
    # Rank over F_2 after translation by an arbitrary member.
    if not row:
        return 0
    x = min(row)
    basis = {}
    for t in row:
        b = x ^ t
        while b:
            j = b.bit_length()
            if j in basis:
                b ^= basis[j]
            else:
                basis[j] = b
                break
    return len(basis)


def rank(word):
    return sum(map(space_dim, word))


def label(word):
    # Singleton groups on a four-regular square of a cycle.
    r = rank(word)
    limit = (4*len(word))//7
    code = 0
    for j in range(limit.bit_length()-1, -1, -1):
        cut = (2*code+1) << j
        code = 2*code + (cut <= limit and r >= 7*cut)
    assert code == r//7
    return code


def square(n):
    edges = [(v, (v+d) % n) for d in (1, 2) for v in range(n)]
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        adj[u].append(i)
        adj[v].append(i)
    assert all(len(es) == 4 for es in adj)
    return edges, adj


def at(adj, v, ones):
    return sum(1 << i for i, e in enumerate(adj[v]) if e in ones)


def pin(word, adj, v, e, bit):
    bitmask = 1 << adj[v].index(e)
    word[v] = {t for t in word[v] if bool(t & bitmask) == bit}


def canonical(adj, ones):
    return [{at(adj, v, ones)} for v in range(len(adj))]


def covered(word, adj, slopes, mark):
    # Offset path from the fixed charge n-1 to the mark.
    n = len(adj)
    offsets = set(range(mark, n-1))
    for i, row in enumerate(word):
        rhs = (i == n-1) ^ (at(adj, i, offsets).bit_count() % 2)
        assert rhs == int(i == mark)
        mask = at(adj, i, slopes)
        assert all((t & mask).bit_count() % 2 == rhs for t in row)


def sub(x, y):
    return all(a <= b for a, b in zip(x, y))


def meet(x, y):
    return [a & b for a, b in zip(x, y)]


def reuse(rounds):
    n, local = 130, 128
    edges, adj = square(n)
    full = [set(range(16)) for _ in range(n)]
    top = full.copy()
    assert rank(top) % 7 == 2
    inside = {i for i, (v, w) in enumerate(edges) if max(v, w) < local}
    # A uniform distribution on coherent rows with these bits fixed.
    known = {i: 0 for i in range(len(edges)) if i not in inside}
    # Forbid all the original repair ports on the positive side.
    known.update({i+n: 1 for i in range(8)})
    repairs = [(i, at(adj, i, set(range(i)))) for i in range(8)]
    columns = []
    for extra in (set(), {n}, {n+20, n+90}, {i for i in inside if i >= n}):
        slopes = set(range(local-1)) | extra
        col = [{t for t in range(16)
                if (at(adj, i, slopes) & t).bit_count() % 2 == (i == 0)}
               for i in range(n)]
        covered(col, adj, slopes, 0)
        for i, repair in repairs:
            assert repair not in col[i]
            fixed = col.copy()
            fixed[i] = col[i] | {repair}
            assert sub(canonical(adj, set(range(i))), fixed)
            assert not repair & (1 << adj[i].index(n+i))
        columns.append((col, slopes))
    assert len({label(c) for c, _ in columns}) == 1
    start = len(known)
    history = [top]
    old = []
    used = set()
    replay = 0

    def verify_survivors():
        # At each vertex every completion of the remaining independent
        # edge choices must be enabled. Free choices enumerate at most 16.
        for v in range(local):
            for t in range(16):
                if all(e not in known or known[e] == (t >> j) & 1
                       for j, e in enumerate(adj[v])):
                    assert t in top[v]

    for r in range(rounds):
        before = top
        top = top.copy()
        for j in range(7):
            e = next(i for i in sorted(inside) if i not in known
                     and not (set(edges[i]) & used))
            u, v = edges[e]
            used.update((u, v))
            # Both values occur on this previously unfixed edge.
            bit = (r+j) % 2
            known[e] = bit
            if j == 0:
                for i in adj[u]:
                    known.setdefault(i, (i+r) % 2)
                q = at(adj, u, {i for i in known if known[i]})
                neg = before.copy()
                pin(neg, adj, u, e, 1-bit)
                pin(neg, adj, v, e, bit)
                mark = v if bit else u
                covered(neg, adj, {e}, mark)
                assert sub(neg, before) and rank(neg)+2 == rank(before)
                assert q not in neg[u] and label(neg) == label(before)
                top = neg.copy()
                top[u] = top[u] | {q}
                assert rank(top)+1 == rank(before) and label(top) == label(before)
                old.append((neg, u, q, e, mark))
            else:
                pin(top, adj, u, e, bit)
            verify_survivors()
        assert len(known)-start <= 10*(r+1)
        assert sub(top, before) and rank(top) == rank(before)-7
        assert sum(len(a-b) for a, b in zip(before, top)) == 63
        assert label(top)+1 == label(before)
        for neg, u, q, e, mark in old:
            clipped = meet(top, neg)
            only = top.copy()
            only[u] = only[u]-{q}
            assert q in top[u] and only == clipped
            covered(clipped, adj, {e}, mark)
            assert rank(clipped)+1 == rank(top) and label(clipped) == label(top)
            replay += 1
        history.append(top)

    lower = canonical(adj, {i for i in known if known[i]})
    lower[local:] = full[local:]
    for col, slopes in columns:
        final = meet(col, top)
        covered(final, adj, slopes, 0)
        assert label(lower) < label(final) < label(top)
        assert all(sub(lower, z) and sub(final, z) for z in history)
    assert sum(len(a-b) for a, b in zip(full, top)) == 63*rounds
    return [label(x) for x in history], replay, len(known)-start, label(lower), label(final)



def plane_test():
    planes = [{x for x in range(16) if (x & m).bit_count() % 2 == r}
              for m in range(1, 16) for r in range(2)]
    hits = 0
    best = 0
    for p in planes:
        for q in set(range(16))-p:
            for new in planes:
                if q in new:
                    best = max(best, len(new & (p | {q})))
                    assert len(new & (p | {q})) <= 5
                    hits += 1
    assert best == 5
    return hits, best


def boundary_tests():
    # Four cyclic groups. A two-bit string at group i is the restriction
    # of the crossing assignment to the two edges incident to i.
    def local(w, i):
        return 2*((w >> i) & 1) + ((w >> ((i-1) % 4)) & 1)

    def points(i, mask):
        hull = 15 if mask.bit_count() >= 3 else mask
        return sum(1 << w for w in range(16) if hull >> local(w, i) & 1)

    def joint(masks):
        answer = 65535
        for i, m in enumerate(masks):
            answer &= point[i][m]
        return answer

    def connected(c):
        return c not in ((0, 2), (1, 3))

    point = [[points(i, mask) for mask in range(16)] for i in range(4)]
    dim = [space_dim([i for i in range(4) if mask >> i & 1]) for mask in range(16)]
    families = [[c for k in range(1, d+1)
                 for c in combinations(range(4), k) if connected(c)] for d in range(5)]
    pos = neg = high = 0
    for top in ((15, 15, 15, 15), (3, 12, 15, 15), (5, 15, 10, 15)):
        space = joint(top)
        assert space
        for masks in product(*[[m for m in range(16) if m & ~t == 0] for t in top]):
            loss = sum(dim[t]-dim[m] for t, m in zip(top, masks))
            real = joint(masks)
            # The full monotone membership test accepts a fraction
            # at least 2^(-loss) if any assignment survives.
            if real:
                assert real.bit_count() * (1 << loss) >= space.bit_count()
            for d, family in enumerate(families):
                passes = all(masks)
                if passes:
                    for comp in family:
                        possible = space
                        for i in comp:
                            possible &= point[i][masks[i]]
                        if not possible:
                            passes = False
                            break
                if real:
                    assert passes
                    pos += 1
                elif loss <= d:
                    assert not passes
                    neg += 1
                else:
                    high += 1
    return pos, neg, high


def nonlocal_top():
    # Opposite endpoint pins on a path of length five. Extra edges free.
    # All connected tests of at most two groups in the original adjacency
    # graph pass even though the negative has only two units of rank loss.
    n = 12
    edges, adj = square(n)
    top = [set(range(16)) for _ in range(n)]
    slopes = set(range(5))
    for i in range(1, 5):
        mask = at(adj, i, slopes)
        top[i] = {x for x in top[i] if (x & mask).bit_count() % 2 == 0}
    neg = top.copy()
    pin(neg, adj, 0, 0, 0)
    pin(neg, adj, 5, 4, 1)
    covered(neg, adj, slopes, 5)
    assert rank(top)-rank(neg) == 2
    zero, one = canonical(adj, set()), canonical(adj, slopes)
    assert sub(zero, top) and sub(one, top)
    tests = [(v,) for v in range(n)] + edges
    for selected in tests:
        assert any(all(row[i] <= neg[i] for i in selected) for row in (zero, one))
    assert not any(all(row[i] <= neg[i] for i in (0, 5)) for row in (zero, one))
    return len(tests)


if __name__ == "__main__":
    print("words, historical clips, conditioned bits, low row, last clipped column", reuse(7))
    print("hyperplane pairs and maximum retained", plane_test())
    print("affine passes, near failures, outside cutoff", boundary_tests())
    print("physical adjacency tests fooled by the path", nonlocal_top())
