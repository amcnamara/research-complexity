"""Ordered contact identities and fixed controls. No target objective evaluation."""
from itertools import combinations, product


def validity(m):
    # Exhaust possible left sides. The maximal allowed right side is sufficient.
    n = 1 << m
    largest = 0
    for mask in range(1 << n):
        left = [a for a in range(n) if mask >> a & 1]
        right = [x for x in range(n) if all((a & x).bit_count() != 1 for a in left)]
        count = sum(a & x == 0 for a in left for x in right)
        largest = max(largest, count)
    assert largest == 2**m
    print("valid rectangles: m =", m, "maximum disjoint pairs =", largest)


def controls(k):
    idx = list(range(k))
    edges = list(combinations(idx, 2))
    count = 0
    for depth in range(1, k+1):
        labels = range(1, depth+1)
        for f in product(range(depth+1), repeat=k):
            if any(t not in f for t in labels):
                continue
            # Lexicographic integer levels, an exterior perturbation of every
            # nonroot coordinate downwards, and a strict positive apex offset.
            lead = {t: f.index(t) for t in labels}
            z = {t: 1024**(depth+1-t) for t in labels}
            anchor = 1+sum(z.values())
            x = [z.get(f[i], 0) - (0 if i in lead.values() else i+1) for i in idx]
            y = {(i, j): (-2*z.get(f[i], 0) if f[i] == f[j] else 0) - (2*k+1)
                 for i, j in edges}
            # All raw comparisons and all pair tests against all readings are strict.
            assert len(set(x+[0])) == k+1
            assert all(p and all(p+2*u for u in x) for p in y.values())
            u = []
            for i in idx:
                a = sum(y[j, i] for j in range(i))
                assert (x[i]+a > 0) == (i in lead.values()) == (x[i]+2*a > 0)
                assert x[i]+a and x[i]+2*a
                u.append(2*max(x[i]+a, 0)-max(x[i]+2*a, 0))
                assert u[i] == (x[i] if i in lead.values() else 0)
            assert anchor - sum(u) == 1
            one = [z.get(f[i], 0)-x[i] for i in idx]
            two = {(i, j): (-2*z.get(f[i], 0) if f[i] == f[j] else 0)-y[i, j]
                   for i, j in edges}
            assert all(b > 0 or i in lead.values() for i, b in enumerate(one))
            assert min(two.values()) > 0
            # Evaluate the linear decomposition on basis coordinates by
            # tracking each gap coefficient at the selected comparisons.
            for subset in product((0, 1), repeat=k):
                residual = [-int(i in lead.values()) for i in idx]
                for t in labels:
                    val = sum(subset[i] for i in idx if f[i] == t)
                    residual[lead[t]] += (1-val)**2
                for i in idx:
                    if subset[i] and i not in lead.values():
                        if f[i]:
                            residual[lead[f[i]]] += 1
                        residual[i] -= 1
                for i, j in edges:
                    if f[i] == f[j] and f[i] and subset[i] and subset[j]:
                        residual[lead[f[i]]] -= 2
                assert residual == [-b for b in subset]
            count += 1
    for a, b in product((0, 1), repeat=2):
        assert (2*a-2*b) % 2 == 0
    print("one fixed control:", count, "ordered disjoint families, all", 2**k, "columns each")


def incidence(m, depth):
    subsets = list(range(1 << m))
    k = (m+1)*depth
    markers = [1 << (j*(m+1)) for j in range(depth)]
    count = 0
    for sets in product(subsets, repeat=depth):
        levels = [v*(1+2*a) for a, v in zip(sets, markers)]
        assert all(a < (1 << k) for a in levels)
        for j in range(depth):
            for b in subsets:
                column = sum(markers[:j]) + 2*markers[j]*b
                gaps = [(1-(a & column).bit_count())**2 for a in levels]
                assert not any(gaps[:j])
                assert gaps[j] == (1-(sets[j] & b).bit_count())**2
                if not (sets[j] & b):
                    assert gaps[j] == 1
                count += 1
    print("ordered first-gap checks:", count)


if __name__ == "__main__":
    validity(3)
    controls(5)
    incidence(3, 3)
