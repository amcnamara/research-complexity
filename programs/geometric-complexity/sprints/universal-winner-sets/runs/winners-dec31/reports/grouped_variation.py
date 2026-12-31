"""Small exact groupings on the pivot witnesses, plus independent lower checks."""
from itertools import product
from fractions import Fraction as F
from math import comb

probes = contacts = capacities = 0
for d in range(2, 7):
    full = (1 << d) - 1
    rivals = {x: [c for c in range(1, full+1) if (x & c).bit_count() == 1]
              for x in range(1, full+1)}
    for s, h, L in product(range(1, 4), repeat=3):
        q = (d+s*h*L-1)//(s*h*L)
        blocks = [full & (((1 << q)-1) << i) for i in range(0, d, q)]
        assert len(blocks) <= min(d, s*h*L)
        for a in range(1, full+1):
            # Active positions of the block certificate. Group once before x.
            slots = [(b, b & a) for b in blocks]
            groups = [slots[i:i+s] for i in range(0, len(slots), s)]
            assert len(groups) <= h*L and max(map(len, groups)) <= s
            for x in range(1, full+1):
                if x & a:
                    continue
                classes = [set() for _ in range(L)]
                for c in rivals[x]:
                    pivot = c & x
                    v = tuple(sum(bool(pivot & (b ^ pattern)) for b, pattern in g)
                              for g in groups)
                    assert sum(v) == 1 and v == tuple(max(0, z) for z in v)
                    classes[v.index(1)//h].add(v)
                    contacts += 1
                assert max(map(len, classes)) <= h
                probes += 1
for d in range(2, 151):
    for s, h, L in product((1, 2, 7, d), repeat=3):
        r = s*h*L
        q = (d+r-1)//r
        m = (d+q-1)//q
        assert 1 <= m <= min(d, r) and m*(1 << q) <= 2*d*(1 << (d//r))
        capacities += 1

# Signed cancellations and clipping, including zero blocks.  Nonzero coordinates
# must be traceable to physical rows even under a fresh grouping in each class.
signed = 0
for n in range(1, 7):
    for v in product(range(-2, 3), repeat=n):
        if sum(v) != 1:
            continue
        for mask in range(1 << (n-1)):
            groups = [[]]
            for i, z in enumerate(v):
                groups[-1].append(z)
                if mask >> i & 1:
                    groups.append([])
            for read in (lambda x: x, lambda x: max(x, 0)):
                values = [read(sum(g)) for g in groups]
                assert sum(values) >= 1
                assert all(any(g) for g, y in zip(groups, values) if y)
                signed += 1

# Independently enumerate every family of price rows on up to four labels.
# Count disjoint pairs with fewer than T rivals in the same family.
thinnings = 0
for d in range(1, 5):
    size = 1 << d
    for x in range(size):
        zero = sum(1 << a for a in range(1, size) if a & x == 0)
        hits = sum(1 << a for a in range(1, size) if (a & x).bit_count() == 1)
        if x == 0:
            layers = []
        layers.append((zero, hits))
    for family in range(0, 1 << size, 2):
        counts = [0]*size
        for zero, hits in layers:
            counts[(hits & family).bit_count()] += (zero & family).bit_count()
        assert counts[0] <= size
        running = 0
        for T, count in enumerate(counts, 1):
            running += count
            assert running <= 4*T*size
            thinnings += 1

# Just above half, the prior missing-coordinate example has no singleton hit.
for m in range(2, 65):
    e = F(1, 2*(m-1))
    assert m*e == F(1, 2)+e
    for j in range(m):
        vector = [F(int(i != j), m-1) for i in range(m)]
        assert sum(vector) == 1 and vector[j] == 0
        assert all(abs(z-e) <= e for z in vector)
for b in range(1, 40):
    for r in range(1, 40):
        assert sum(comb(b, i) for i in range(r+1)) <= (b+1)**r
print("probes, contacts, capacity tests, signed or clipped cases, thinning tests",
      probes, contacts, capacities, signed, thinnings)

# A partition known in advance needs just a block index and an active subset.
# Check that the encoding distinguishes all possible raw subsets in a block.
encodings = 0
for b in range(1, 10):
    for s in range(1, b+1):
        blocks = [list(range(i, min(b, i+s))) for i in range(0, b, s)]
        for a in range(1 << b):
            for j, block in enumerate(blocks):
                marked = {i for i in block if a >> i & 1}
                code = sum(1 << r for r, i in enumerate(block) if i in marked)
                assert code < (1 << s)
                assert {i for r, i in enumerate(blocks[j]) if code >> r & 1} == marked
                encodings += 1
print("block and subset encodings", encodings)

# On each bundle use one pattern slot for the core, then one replicated slot
# per tail bit. A single partition of physical slots works for every price.
global_bundles = global_probes = 0
for d in range(2, 7):
    for s, h, L in product(range(1, 4), repeat=3):
        width = (d+h*L-1)//(h*L)
        q = max(0, width-s+1)
        bundles = [list(range(i, min(d, i+width))) for i in range(0, d, width)]
        assert len(bundles) <= h*L
        for bundle in bundles:
            core = sum(1 << j for j in bundle[:q])
            tail = bundle[q:]
            assert 1+len(tail) <= s
            for a in range(1 << d):
                for j in range(d):
                    pivot = 1 << j
                    total = 0
                    active = 0
                    for pattern in range(1 << d):
                        if pattern & ~core or a & core != pattern:
                            continue
                        active += 1
                        total += (pivot & core & ~pattern).bit_count()
                        total += sum(int(i == j and not (a >> i & 1)) for i in tail)
                    assert active == 1 and total == int(j in bundle and not (a & pivot))
                    global_bundles += 1
        for a in range(1, 1 << d):
            for x in range(1, 1 << d):
                if a & x:
                    continue
                seen = [set() for _ in range(L)]
                for j in range(d):
                    if x >> j & 1:
                        g = j//width
                        core = sum(1 << i for i in bundles[g][:q])
                        seen[g//h].add((g, a & core))
                assert max(map(len, seen)) <= h
                global_probes += 1
print("fixed block identities, fixed partition probes", global_bundles, global_probes)
