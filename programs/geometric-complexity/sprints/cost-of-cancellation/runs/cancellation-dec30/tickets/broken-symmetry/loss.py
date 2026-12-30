"""Checks for (10) on finite clique patterns and integer outer products."""
from itertools import combinations, product

from packets import edge, packets, stage


def swap(groups, i, j):
    A, B, C, D = groups[i]
    other = C if i > j else groups[(i + 1) % len(groups)][0]
    rename = dict(zip(B + other, other + B))
    cliques = stage(groups, j)[0]
    changed = [tuple(rename.get(x, x) for x in K) for K in cliques]
    assert sum(set(x) != set(y) for x, y in zip(cliques, changed)) == 2
    assert all(any(a in K and b in K for K in changed) == (i > j)
               for a in A for b in B)
    assert set(A + B) <= set().union(*changed)
    return changed


def pairs(K):
    return zip(K[::2], K[1::2])


def readings(A, B, a, b):
    return tuple(((a == u) - (a == v)) * ((b == x) - (b == y))
                 for (u, v), (x, y) in product(pairs(A), pairs(B)))


def check(L, d):
    groups = packets(L, d)
    root = 4*d*L
    p = (d//2)**2
    choices = []
    signed = {tuple(s*(i == k) for i in range(p))
              for k in range(p) for s in (-1, 1)}
    fixed = set()
    for A, B, C, D in groups:
        samples = {readings(A, B, a, b): (a, b) for a, b in product(A, B)}
        assert signed <= samples.keys()
        choices.append([samples[t] for t in sorted(signed)])
        for half in A, B, C, D:
            fixed.update(edge(half[0], x) for x in half[1:])
        fixed.update((edge(A[0], C[0]), edge(B[0], D[0]), edge(A[0], root)))

    # A segment varying two pair entries, with h at its midpoint.
    A, B, C, _ = groups[1]
    pos, neg = edge(A[0], C[0]), edge(A[0], B[0])
    rows = []
    for j in range(L):
        original = stage(groups, j)[0]
        for i in [None, *range(L)]:
            cliques = original if i is None else swap(groups, i, j)
            high = {edge(u, v) for K in cliques for u, v in combinations(K, 2)}
            slope = int(pos in high) - int(neg in high)
            if i is None:
                assert slope == (1 if j == 0 else -1)
            rows.append((i is None, cliques, high, abs(slope)))

    tests, max_loss = 0, 0
    for joins in product(*choices):
        tree = fixed | set(joins)
        assert len(tree) == root
        bits = {u for a, b in joins for u in (a, b)}
        bits.update(x for _, _, C, D in groups for x in (C[0], D[0]))
        for original, cliques, high, loss2 in rows:
            loss = len(cliques)*(2*d-1) - len(tree & high)
            max_loss = max(max_loss, loss)
            assert 0 <= loss <= (0 if original else 2)
            assert all(len(bits.intersection(K)) == 2 for K in cliques)
            # Tree slack doubled and binary slack in the sums with that segment.
            assert 2*loss + loss2 <= (1 if original else 5)
            assert loss2 <= 1  # binary pair prices are -2
            tests += 1
    assert max_loss == 2
    print("groups", L, "half-size", d, "tuples", (2*p)**L, "row checks", tests)


def arrays(L, T):
    count = 0
    # U and W share the right factor Z. Test all binary factor entries.
    for bits in product((0, 1), repeat=3*L*T):
        def entry(k, j, i):
            return sum(bits[(k*L+j)*T+o]*bits[(2*L+i)*T+o] for o in range(T))
        D = B = delta = trace2 = 0
        for k, j, i in product(range(2), range(L), range(L)):
            v = entry(k, j, i)
            B = max(v, B)
            D += (j == i)*v
            trace2 += v*entry(k, i, j)
            delta += ((i <= j) == bool(k))*v
        assert D*D <= 2*T*trace2 <= 2*T*B*(D+2*delta)
        count += 1
    print("groups", L, "orbits", T, "factor assignments", count)


if __name__ == "__main__":
    for dims in [(2, 2), (4, 3), (3, 4), (2, 5)]:
        check(*dims)
    arrays(3, 1)
    arrays(2, 2)
