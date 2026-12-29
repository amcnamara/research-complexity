"""Small physical-interface controls for equation elimination."""
from itertools import product, combinations
from collections import Counter

out = Counter()


def bit(x):
    return x.bit_count() & 1


def checks():
    # Triangle, one outgoing request per vertex. Variables
    # 0..2 are internal, 3..5 request values.
    templates = []
    for i in range(3):
        incident = (1<<i) | (1<<((i-1)%3)) | (8<<i)
        templates.append([(0,0)] + [(m,p) for m in range(1,64) if not m&~incident
                                   for p in [0,1]])
    for rows in product(*templates):
        exact = {x>>3 for x in range(64) if all(bit(x&s)==p for s,p in rows)}
        alive = {i for i,(s,p) in enumerate(rows) if s}
        for _ in rows:
            alive = {i for i in alive if all(
                     any(j != i and rows[j][0]>>k&1 for j in alive)
                     for k in range(3) if rows[i][0]>>k&1)}
        pairs = []
        for r in alive:
            yes, no = [i==r for i in range(3)], [i!=r for i in range(3)]
            for _ in rows:
                Y, N = yes.copy(), no.copy()
                for i,j in product(range(3),repeat=2):
                    if i == j:
                        continue
                    e = next(k for k in range(3) if {k,(k+1)%3} == {i,j})
                    sends = bool(rows[i][0] >> e & 1)
                    Y[j] |= yes[i] and i in alive and sends
                    N[j] &= no[i] or (yes[i] and i in alive and not sends)
                yes,no = Y,N
                assert all(a!=b for a,b in zip(yes,no))
                assert all(not y or i in alive for i,y in enumerate(yes))
                out['paired rounds'] += 1
            mask = rhs = 0
            for seen,(m,b) in zip(yes,rows):
                if seen:
                    mask ^= m
                    rhs ^= b
            assert not mask&7
            pairs.append((mask>>3,rhs))
        pred = {d for d in range(8) if all(bit(d&m)==p for m,p in pairs)}
        assert pred == exact
        if all(m.bit_count()<=2 for m,p in pairs):
            out['low boundary'] += 1
        else:
            out['high boundary'] += 1
            assert len(pred) == 4
            for mask in [3,5,6]:
                assert {x&mask for x in pred} == {x&mask for x in range(8)}
        out['systems'] += 1


def essential():
    for size in [4,6,8]:
        edges = [(u,(u+1)%size) for u in range(size)]
        edges += [(u,u+size//2) for u in range(size//2)]
        star = [sum(1<<i for i,e in enumerate(edges) if v in e) for v in range(size)]
        rhs = [sum(bit(a&m)<<v for v,m in enumerate(star)) for a in range(1<<len(edges))]
        known = set(rhs)
        for i,j in combinations(range(size),2):
            one = 1<<i
            both = one | 1<<j
            assert one not in known and both in known and 0 in known
            for v in range(size):
                assert one^(1<<v) in known
                out['essential'] += 1
            for boundary in [0,both]:
                for v in range(size):
                    patterns = {a & star[v] for a,r in enumerate(rhs) if r == boundary}
                    assert len(patterns)==4
                    out['full local fibers'] += 1


if __name__=='__main__':
    checks()
    essential()
    print(dict(out))
