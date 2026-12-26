"""Finite checks of the degree sequences, selector capacities and rank accounting."""
from itertools import combinations, product


def panel(h):
    # Two small even cycles as compatibility examples, with one bit per edge.
    flags = [(i, (i + b) % h) for i in range(h) for b in range(2)]
    m = len(flags)
    n, k = 12*m, 6*m
    f = k-h-1
    assert f+h < k and f+1+1 < k and f-1+h+1 < k
    assert 2+h < k
    col = range(f, f+2*m)
    centers = range(f+2*m, f+3*m)
    pad = range(f+3*m, f+4*m)
    w = f+4*m
    assert w < n
    deg = [0]*n
    fixed = set()

    def edge(i, j):
        assert i != j and max(i, j) < n
        p = tuple(sorted((i, j)))
        assert p not in fixed
        fixed.add(p)
        deg[i] += 1
        deg[j] += 1

    for i, j in combinations(range(f), 2):
        edge(i, j)
    for i in range(f):
        for j in col:
            edge(i, j)
    for i, j in combinations(range(m), 2):
        if all(a != b for a, b in zip(flags[i], flags[j])):
            edge(col[i], col[j])
    for v in col:
        for a in pad[:f+m-deg[v]]:
            edge(a, v)
        assert deg[v] == f+m
    for i, u in enumerate(centers):
        for x in range(1, f):
            edge(x, u)
        edge(0 if i == 0 else w, u)
        assert deg[u] == f
    canonical = [tuple(sorted(deg))]
    cur = deg[:]
    for u in centers:
        for x in col:
            cur[u] += 1
            cur[x] += 1
            canonical.append(tuple(sorted(cur)))
    seen = 0
    for i, u in enumerate(centers):
        # Switch full access to the fillers. The switch keeps every label degree.
        trial = deg[:]
        if i:
            assert (0, centers[0]) in fixed and (u, w) in fixed
            assert (0, u) not in fixed and (centers[0], w) not in fixed
            for a, b, sign in [(0, centers[0], -1), (u, w, -1),
                               (0, u, 1), (centers[0], w, 1)]:
                trial[a] += sign
                trial[b] += sign
            assert trial == deg
        for z in centers[:i]:
            for x in col:
                trial[z] += 1
                trial[x] += 1
        for off in range(m+1):
            for bits in product((0, 1), repeat=m):
                out = trial[:]
                for x, bit in zip(col, bits + (1,)*off):
                    out[u] += bit
                    out[x] += bit
                index = 2*m*i + off + sum(bits)
                assert tuple(sorted(out)) == canonical[index]
                assert sum(out) == 2*(len(fixed)+index)
                seen += 1
    return seen


def increments(m):
    # Every monotone sequence is a constant plus nonnegative step functions.
    total = 0
    for a, b in product(range(m+1), repeat=2):
        u = [2*m*i+p+a for i in range(m) for p in range(m+1)]
        v = [2*m*i+p+b for i in range(m) for p in range(m+1)]
        assert len(set(u)) == len(set(v)) == m*(m+1)
        diff = [0]*(2*m*m+1)
        for x, y in zip(u, v):
            diff[y] += 1
            diff[x] -= 1
        s = 0
        for d in reversed(diff):
            s += d
            assert min(0, b-a) <= s <= max(0, b-a)
            total += 1
    return total


if __name__ == "__main__":
    print("histogram checks", sum(panel(h) for h in (2, 3)))
    print("unit step checks", sum(increments(m) for m in range(1, 21)))
