"""Omission and timed projection under all local linear masks in a toy case."""
from itertools import product, combinations
from collections import Counter
out = Counter()


def data():
    # The low bit is the permission address, high bit an extra pin.
    def atom(x,u):
        col = [j for j in range(4) if x>>j & 1]
        adj = [j for j in range(4) if u>>j & 1]
        far = any((a^b).bit_count() >= 2 for a,b in combinations(col,2))
        omit = not far and len(adj)==2 and adj[0]^adj[1] == 3
        c = far+len(adj)
        return [int(far)]+[int(any(a//2==b for a in col)) for b in (0,1)]+[
            2*c+int(not omit and x>>b & 1) for b in range(4)]
    for pair in product(range(16),repeat=2):
        x,u = pair
        A = atom(x,u)
        for bit in range(8):
            mask = (x | (u<<4)) | (1<<bit)
            B = atom(mask&15,mask>>4)
            assert all(a<=b for a,b in zip(A,B))
            out["local comparisons"] += 1
    for u in (9,6):
        for a in range(4):
            assert atom(1<<a,u)==atom((1<<a)|(1<<(a^1)),u)
            out["silent flips"] += 1


def masks():
    # Three tested bits, three arbitrary equations with a
    # noninjective exterior hidden fourth bit. Rank can vary.
    for h in product(range(16),repeat=3):
        for y in range(8):
            feasible = {w for w in range(16) if
                        sum((((w & r).bit_count() & 1)<<i) for i,r in enumerate(h))==y}
            projected = {w & 7 for w in feasible}
            if len(projected)>4:
                out["fallback"] += 1
                continue
            if len(projected)==1 and len(feasible)>1:
                out["unique after projection"] += 1
            for enables in product(range(1,4),repeat=3):
                hits = {w for w in range(8)
                        if all(enables[i] >> (w>>i & 1) & 1 for i in range(3))}
                ok = any((w&7) in hits for w in feasible)
                assert bool(hits & projected)==ok
                out["tests"] += 1
    assert out["fallback"] and out["unique after projection"]


if __name__ == "__main__":
    data()
    masks()
    print(dict(out))
