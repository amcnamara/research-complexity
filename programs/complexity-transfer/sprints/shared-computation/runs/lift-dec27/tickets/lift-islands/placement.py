"""Small instances of the cut, deepest scan, converse and shared sink count."""
from itertools import product


def pyramid(n):
    row = [t for t in range(n) for _ in range(t+1)]
    ch = [[i+t+1, i+t+2] if t < n-1 else [] for i, t in enumerate(row)]
    return row, ch


def lengths(ch, mask):
    d = [0]*len(ch)
    for i in reversed(range(len(ch))):
        if mask >> i & 1:
            d[i] = 1+max((d[u] for u in ch[i]), default=0)
    return d


def cut(row, ch, mask, L, k):
    long = [i for i, x in enumerate(lengths(ch, mask)) if x > L]
    groups = [[] for _ in range(k)]
    for i in long:
        groups[row[i] % k].append(i)
    chosen = min(groups, key=len)
    assert k*len(chosen) <= len(long)
    removed = sum(1 << v for v in chosen)
    assert max(lengths(ch, mask ^ removed)) < k+L
    return removed


def bad(ch, active):
    labels = {i for i in active if not active.intersection(ch[i])}
    if 0 not in active:
        labels.add(-1)
    return labels


def restriction(row, ch, mask):
    count = 0
    for v in range(len(ch)):
        path = {v}
        u = v
        while u:
            u = next(i for i in range(u) if u in ch[i])
            path.add(u)
        cone = {v}
        for i in range(v, len(ch)):
            if i in cone:
                cone.update(j for j in ch[i] if mask >> j & 1)
        free = sorted(cone-{v})
        for bits in range(1 << len(free)):
            z = {v} | {j for i, j in enumerate(free) if bits >> i & 1}
            actual = bad(ch, path | z)
            assert actual == {i for i in z if not z.intersection(ch[i])}
            count += 1
    return count


def scans(n):
    row, ch = pyramid(n)
    N = len(ch)
    full = (1 << N)-1
    count = restr = 0
    for mask in range(1 << N):
        restr += restriction(row, ch, mask)
        normal = full ^ mask
        marked = normal | cut(row, ch, mask, 0, 2)
        trans = {}
        sinks = set()
        for a, b in product(range(1 << N), repeat=2):
            z = (a ^ b) & mask | (~(a & b)) & normal
            active = {i for i in range(N) if z >> i & 1}
            valid = bad(ch, active)
            def pair(i):
                return (a >> i & 1, b >> i & 1)

            # Traverse the shared graph using the leftmost active child.
            v = 0 if z & 1 else -1
            while v >= 0 and v not in valid:
                v = next(j for j in ch[v] if j in active)
            assert v in valid
            if v < 0:
                key = (v, pair(0))
            else:
                key = (v, 0 if not pair(v)[0] else 1, tuple(pair(u) for u in ch[v]))
            sinks.add(key)

            # First active marked site, then short descent outside the cut.
            log = []
            start = -1
            for i in reversed(range(N)):
                if not (marked >> i & 1):
                    continue
                x, y = pair(i)
                log.append((i, x, y if x or mask >> i & 1 else None))
                if z >> i & 1:
                    start = i
                    break
            if start < 0 and not (marked & 1):
                log.append((0, *pair(0)))
                if z & 1:
                    start = 0
            v = start
            while v >= 0:
                moved = False
                for u in ch[v]:
                    if marked >> u & 1:
                        assert u not in active
                        continue
                    log.append((u, *pair(u)))
                    if u in active:
                        v, moved = u, True
                        break
                if not moved:
                    break
            assert v in valid
            rows, cols, size = trans.setdefault((tuple(log), v), (set(), set(), [0]))
            rows.add(a)
            cols.add(b)
            size[0] += 1
            count += 1
        assert all(len(x)*len(y) == size[0] for x, y, size in trans.values())
        want = 1+(mask & 1)+sum(2 << sum(mask >> j & 1 for j in c) for c in ch)
        assert len(sinks) == want
    print("side, pairs, restricted words", n, count, restr)


if __name__ == "__main__":
    for side in range(1, 4):
        scans(side)
    row, ch = pyramid(4)
    for m in range(1 << len(ch)):
        for L, k in product(range(5), range(1, 6)):
            cut(row, ch, m, L, k)
    print("residue tests", 25*(1 << len(ch)))
