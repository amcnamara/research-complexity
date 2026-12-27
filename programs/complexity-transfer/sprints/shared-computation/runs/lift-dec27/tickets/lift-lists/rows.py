"""Check the supervisor's correlated-row singleton case by direct table tests."""
from itertools import product


def test(n,m):
    rows = list(product(range(m),repeat=n))
    clauses = [c for c in product((-1,0,1),repeat=n) if max(c)>=0]
    total = (1 << (1 << (n*m)))-1
    # At index b record whether the corresponding cell equals a falsifying bit.
    cells = [[sum(1 << b for b in range(1 << (n*m)) if (b >> j & 1)==s)
              for s in (0,1)] for j in range(n*m)]

    def mask(S,c):
        out = total
        for a in S:
            for i,s in enumerate(c):
                if s >= 0:
                    out &= cells[i*m+a[i]][s]
        return out

    def unit(i,s):
        return tuple(s if h == i else -1 for h in range(n))

    tested = legal = 0
    for split in product((-1,0,1),repeat=len(rows)):
        if 0 not in split or 1 not in split:
            continue
        P,Q = [[a for a,h in zip(rows,split) if h == v] for v in (1,0)]
        pos,neg = [{c:mask(S,c) for c in clauses} for S in (P,Q)]
        actual = {(c,d) for c,u in pos.items() for d,v in neg.items() if (u | v)==total}
        fixes = [i for i in range(n) if len({a[i] for a in P+Q})==1]
        assert actual == {(unit(i,s),unit(i,1-s)) for i in fixes for s in (0,1)}
        assert all(not (pos[c] & neg[d]) for c,d in actual)
        tested += len(clauses)**2
        legal += len(actual)
    print("row split (n,m) tested legal", (n,m), tested, legal)


if __name__ == "__main__":
    for nm in ((2,2),(2,3),(3,2)):
        test(*nm)
