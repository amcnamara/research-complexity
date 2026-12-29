"""A primary six-cycle, three unused chords, one switch, two releases."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from forced import reduce_rows
from supports import bits, parity, dimension, live_subwords

counts = Counter()
vertices = set(range(6))
edges = [(u,(u+1)%6) for u in range(6)] + [(u,u+3) for u in range(3)]
inc = {v:[2*i+pair.index(v) for i,pair in enumerate(edges) if v in pair] for v in vertices}
rhs = 18
equal = tuple(3 << (2*i) for i in range(9))


def word(pins, switch):
    return tuple(sum(1 << z for z in range(8)
                     if parity(z & 3) == (v == switch)
                     and (v not in pins or z & 4)) for v in range(6))


@lru_cache(None)
def options(v, row):
    # Enumerate every physical subword and only then pool equal affine hulls.
    ans = set()
    for small in live_subwords(row):
        pts = bits(small)
        equations = []
        for a in range(1,8):
            vals = {parity(a & z) for z in pts}
            if len(vals) == 1:
                equations.append(sum(1 << inc[v][i] for i in bits(a)) | vals.pop() << rhs)
        ans.add((dimension(pts),tuple(equations)))
    return ans


def signs(x, mask):
    keep = [b for v in sorted(mask) for b in inc[v]]
    out = sorted(vertices-mask)
    drop = [b for v in out for b in inc[v]]
    order = drop + keep + [rhs]
    tables = {}
    for choice in product(*(options(v,x[v]) for v in out)):
        height = sum(d for d,_ in choice)
        equations = equal + sum((a for _,a in choice), ())
        reduced = reduce_rows(equations, order)
        signs_at_rank = tables.setdefault(height,set())
        for k in keep + [rhs]:
            row = reduced.get(k,0)
            signs_at_rank.update((k,j,row >> j & 1) for j in keep + [rhs])
        counts["hull_tuples"] += 1
    assert sorted(tables) == list(range(len(tables)))
    assert (rhs,rhs,0) in tables[len(tables)-1]
    return tables


def compare(before,after,mask):
    assert len(before) < len(after)
    for h,table in before.items():
        assert table <= after[h]
        for pivot in [b for v in mask for b in inc[v]]:
            if set(edges[pivot//2]) <= set(mask):
                assert (pivot,rhs,1) not in after[h]
                continue
            # Every cut pivot permits arbitrary surplus leakage if the
            # lower exterior was already above its index.
            if h+1 < len(before):
                assert all((pivot,rhs,p) in after[h] for p in (0,1))
        counts["support_comparisons"] += 1


def local(x):
    answers = set()
    for m in range(1,63):
        region = set(bits(m))
        internal = {j for j,e in enumerate(edges) if set(e) <= region}
        free,units = False,set()
        for z in range(512):
            if free and set(region) == units:
                break
            address = {v:sum((z >> (b//2) & 1) << j for j,b in enumerate(inc[v]))
                       for v in region}
            if all(x[v] >> a & 1 for v,a in address.items()):
                free = True
            if set(bits(z)) <= internal:
                for u in region:
                    if (x[u] >> address[u] & 1 and
                        all(any(x[v] >> (t ^ address[v]) & 1 for t in bits(x[v]))
                            for v in region-{u})):
                        units.add(u)
        assert free and not (units & {0,3})
        answers.update((m,v) for v in units)
        counts["regions"] += 1
    return answers


def trial(x):
    # Fix the first primary slope to one and shift all addresses by one.
    total = 0
    for row in x:
        labels = {(s,p) for s in range(1,8,2) for p in range(2)
                  if all(parity(s & (a ^ 7)) == p for a in bits(row))}
        assert labels and len({p for s,p in labels}) == 1
        assert {s for s,p in labels} in ({3},{3,7})
        total ^= next(iter(labels))[1]
    return total


def main():
    words = [word({0,3,1,2},None),word({0,3,2},0),word({0,3},None)]
    assert [sum(r.bit_count() for r in x) for x in words] == [16,18,20]
    assert [trial(x) for x in words] == [0,1,0]
    tests = [local(x) for x in words]
    assert tests[0] <= tests[1] <= tests[2]
    for t in (1,2):
        for u in combinations(range(6),t):
            mask = set(u)
            data = [signs(x,mask) for x in words]
            for i in range(2):
                if i+1 not in mask:
                    compare(data[i],data[i+1],mask)
                    counts["released_outside"] += 1
    print(dict(counts))


if __name__ == "__main__":
    main()
