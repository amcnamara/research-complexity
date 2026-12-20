"""Ratio histograms on oriented rows. Natural log height units are log(8)."""
from collections import Counter, defaultdict
from itertools import permutations,product

# Rows are indexed by even words and their complements.
blocks = [
    [[2,2,3,4],[3,3,4,0]],
    [[0,4,4,4],[3,1,3,4]],
    [[1,1,1,4],[2,2,2,0]],
    [[0,0,3,4],[1,1,4,0]],
    [[2,2,2,3],[0,2,2,4]],
    [[1,1,1,2],[0,0,0,4]],
    [[2,2,2,3],[0,0,4,4]],
    [[3,3,3,3],[0,3,4,4]],
    [[0,0,0,4],[0,0,3,0]],
]
weights = [1219927973100,341720902254,2478504942222,3099386378568,1101905625339,
         2416476126142,536834069358,1108345660059,3270246829695]


def pi(t):
    return (-1)**t.bit_count()


def diff(t,v):
    return tuple(((t>>i)&1)-((v>>i)&1) for i in range(3))


def verify():
    H = defaultdict(Counter)
    row_count = 0
    loss = None
    for (even,odd),w in zip(blocks,weights):
        assert sum(even)-sum(odd)==1 and w>0
        for perm in permutations(range(4)):
            a = [0]*8
            for t,k in zip((0,3,5,6),perm):
                a[t],a[7-t] = even[k],odd[k]
            assert sum(pi(t)*a[t] for t in range(8))==1
            for t,v in product(range(8), repeat=2):
                H[t,v][a[t]-a[v]] += w*8**a[v]
            row_count += 1
            for v in range(8):
                signed = sum(pi(t)*a[t] for t in range(8) if t not in (v,7-v))
                loss = signed if loss is None else min(signed,loss)
    by_diff = {}
    total = Counter()
    for (t,v),row in H.items():
        d = diff(t,v)
        if d in by_diff:
            assert by_diff[d] == row
        by_diff[d] = row
        total[d] += (0 if t in (v,7-v) else pi(t))
    assert all(n==0 for n in total.values()) and len(total)==27
    assert loss<0
    return row_count,len(H),len(by_diff),loss


if __name__ == '__main__':
    print("rows, pairs, directed differences, minimum deleted contrast", verify())


def concentration():
    # Exact product phase expectations for fourth roots of unity.
    # Character expansion also tested on two simultaneous affine equations.
    tested = 0
    for theta in product(range(4),repeat=3):
        z = [1j**(sum(y*((t>>i)&1) for i,y in enumerate(theta))%4) for t in range(8)]
        h = sum(z[t].conjugate()*pi(t)*z[v] for t,v in product(range(8),repeat=2)
                if t not in (v,7-v))
        assert h == 0
        tested += 1
    for a,b in product(range(-1,2),repeat=2):
        for x in product(range(2),repeat=3):
            t = (x[0]-x[1]-a,x[1]-x[2]-b)
            y = sum(1j**((p*t[0]+q*t[1])%4) for p,q in product(range(4),repeat=2))
            assert y == 16*int(t==(0,0))
            tested += 1
    return tested


if __name__ == '__main__':
    print("phase and equation checks", concentration())
