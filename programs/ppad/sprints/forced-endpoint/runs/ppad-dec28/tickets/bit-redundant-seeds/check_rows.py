"""Check clipped marginals, branch charges, one-row paths and transcript replay."""
from itertools import product, permutations
from collections import defaultdict
from random import Random

def parity(z):
    return z.bit_count() % 2

def test_clips():
    # Each row is a width-four address with one prescribed parity.
    # Pick a setup bit and then a label-dependent tree that can adapt
    # both within rows and between rows. At three monitored bits, clip.
    rng = Random(139)
    cases = 0
    for _ in range(8):
        shifts = [rng.randrange(12) for _ in range(6)]
        for active in range(1, 8):
            data = defaultdict(lambda: defaultdict(int))
            for x in range(4096):
                rhs = sum(parity((x >> (4*i)) & 15) << i for i in range(3))
                outside = sum(x & (15 << (4*i)) for i in range(3) if not active >> i & 1)
                for l in range(4):
                    q = set()
                    label = 0
                    total = 0
                    for t in range(6):
                        probe = (shifts[t] + label) % 12
                        q.add(probe)
                        total = sum(active >> (i//4) & 1 for i in q)
                        if total >= 3:
                            break
                        label = ((x >> probe & 1) + 2*label + l) % 12
                    data[outside][rhs] += total
            for costs in data.values():
                assert len(costs) == 2**active.bit_count()
                assert len(set(costs.values())) == 1
                cases += 1
    return cases

def test_branch():
    # An address of length eight. Its parity remains hidden after one
    # setup bit and three adaptive bits naming the final batch.
    rng = Random(889)
    total = 0
    for _ in range(50):
        batches = [rng.randrange(1 << 8) & ~1 for _ in range(8)]
        def path(x):
            low = x >> 1 & 1
            shift = 2 + low
            mid = x >> shift & 1
            top_site = 4 + 2*mid + low
            idx = 4*(x >> top_site & 1) + 2*mid + low
            return batches[idx] | 2 | (1 << shift) | (1 << top_site)
        for setup, rhs in product(range(2), repeat=2):
            paths = [path(x) for x in range(256) if x & 1 == setup and parity(x) == rhs]
            union = 0
            for p in paths:
                union |= p
            for clip in (2,4,6,8):
                cost = sum(min(clip,p.bit_count()) for p in paths)
                assert len(paths)*min(clip,union.bit_count()) <= 8*cost
                total += 1
    return total

def test_path():
    # Track changes by row, treating each edge as a forward and a
    # backward port. The inconsistent steps each alter one row.
    count = 0
    for n in (4,5,6):
        for f in permutations(range(n+1)):
            if any(v == i for i,v in enumerate(f)):
                continue
            t = f.index(0)
            for r in range(1,n+1):
                if r == t or f[r] == t:
                    continue
                u = f[r]
                v1,v2,v3 = (2*n+i for i in (1,2,3))
                rows = list(range(4*n))
                def table(edges):
                    a = [[i,i] for i in rows]
                    for i,j in edges:
                        assert a[i][0] == i and a[j][1] == j
                        a[i][0],a[j][1] = j,i
                    return a
                red = {(i,f[i]) for i in range(n+1) if i not in (t,r)}
                left = red | {(r,u)}
                blue = left | {(t,v1)}
                anchors = [table(edges) for edges in
                           (red | {(t,u)}, red, left, blue, blue | {(v2,v3)})]
                changes = []
                for a,b in zip(anchors, anchors[1:]):
                    changed = [i for i in rows if a[i] != b[i]]
                    assert len(changed) == 2
                    mixed = a[:]
                    mixed[changed[0]] = b[changed[0]]
                    for m in (a, b):
                        assert sum(m[i] != mixed[i] for i in rows) == 1
                    changes.append(set(changed))
                assert changes == [{t,u},{r,u},{t,v1},{v2,v3}]
                count += 1
    return count

def test_replay():
    # A trace is represented by the subset of six rows where it reaches
    # the post-setup threshold. Enumerate all outcomes of suitable legs.
    # Row indices: t,r,u,v1,v2,v3. For the next trace either both
    # sides hit on the changed row or the traces agree.
    tested = 0
    for order in product((False,True), repeat=4):
        legs = []
        for swap, pair in zip(order, ((0,2),(1,2),(0,3),(4,5))):
            legs.extend(pair[::-1] if swap else pair)
        viable = [(a, a) for a in range(64) if not a & 5]
        for p, row in enumerate(legs):
            new = set()
            for start, a in viable:
                ns = [a] if not (a >> row & 1) else [v for v in range(64) if v >> row & 1]
                for v in ns:
                    if p == 3 and v & 62:
                        continue
                    new.add((start,v))
            viable = new
        assert viable == {(0,0)}
        tested += 1
    return tested

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("conditional means", test_clips(), "branch charges", test_branch(),
          "paths", test_path(), "orderings", test_replay())
