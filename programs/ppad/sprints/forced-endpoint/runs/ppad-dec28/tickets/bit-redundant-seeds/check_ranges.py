"""Pattern bound and toy range families for the simultaneous sample."""
from math import comb


def subsets(mask):
    v = mask
    while v:
        yield v
        v = (v-1) & mask
    yield 0


def dimension(fam,m):
    return max((s.bit_count() for s in subsets((1 << m)-1)
                if len({u & s for u in fam}) == 1 << s.bit_count()),default=0)


def check():
    counts = [0]*5
    for f in range(1<<16):
        fam = [i for i in range(16) if f >> i & 1]
        v = dimension(fam,4)
        assert len(fam) <= sum(comb(4,i) for i in range(v+1))
        counts[v] += 1
    # Common bits followed by a conditional probe.
    controls = 0
    for m in range(1,9):
        full = (1 << m)-1
        allsets = set()
        for p in range(full+1):
            fam = {0,full,p}
            assert dimension(fam,m) <= 1
            controls += 1
            allsets.update(fam)
        assert dimension(allsets,m) == m
    # Independent suffix masks. Use the columns of all membership
    # patterns as the bits of the shattered labels.
    for v in range(1,9):
        h = 1 << v
        labels = [sum(((j >> i) & 1) << j for j in range(h)) for i in range(v)]
        assert len(set(labels)) == v
        traces = {sum((1-((z>>j)&1)) << i for i,z in enumerate(labels))
                  for j in range(h)}
        assert len(traces) == h
    return counts,controls


if __name__ == "__main__":
    print("families by dimension, conditional controls",check())
