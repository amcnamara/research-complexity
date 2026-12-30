"""Signed reachability and the projected rank count, in small exact examples."""
from collections import Counter
from itertools import product


def rows(bits, matrix, raw):
    """Forward solution with post-comparison impulses at each physical label."""
    n = len(matrix)
    slopes, impulse = [], []
    for i in range(n):
        def add(line, previous):
            return tuple(x+sum(matrix[i][k]*bits[k]*previous[k][j]
                               for k in range(i)) for j,x in enumerate(line))
        slopes.append(add(raw[i],slopes))
        impulse.append(add(matrix[i],impulse))
    return tuple(slopes),tuple(impulse)


def circuit():
    matrix = [
        (0,0,0,0,0,0,0),
        (2,0,0,0,0,0,0),
        (1,1,0,0,0,0,0),
        (2,-1,0,0,0,0,0),
        (-1,1,-1,2,0,0,0),
        (0,-1,1,1,2,0,0),
        (0,2,-2,1,1,-1,0),
    ]
    n = len(matrix)
    raw = [tuple(int(i==j) for j in range(n)) for i in range(n)]
    words = {b:rows(b,matrix,raw) for b in product((0,1),repeat=n)}
    records = checks = cancels = multipath = 0
    for rec in product((0,1,2),repeat=n):
        ties = [j for j,x in enumerate(rec) if x==2]
        if not ties:
            continue
        records += 1
        b = tuple(int(x==1) for x in rec)
        _, imp = words[b]
        def first(h,j):
            return next(((i,h[i][j]) for i in ties if h[i][j]),None)
        firsts = {j:first(imp,j) for j,x in enumerate(rec) if x!=2}
        charged = {j for j,pair in firsts.items() if pair is not None}
        cancels += any(matrix[i][j] and imp[i][j]==0
                       for i in ties for j in firsts)
        for c,(s,h) in words.items():
            if any(c[j]!=rec[j] for j in charged):
                continue
            ref = tuple(c[j] if j in ties else b[j] for j in range(n))
            sr,hr = words[ref]
            assert all(first(hr,j)==v for j,v in firsts.items())
            assert all(s[i]==sr[i] for i in ties)
            multipath += any(hr[i][j]!=imp[i][j] for i in ties for j in charged)
            checks += 1
    print("records, subcube words, cancellation records, later coefficient changes:",
          records,checks,cancels,multipath)


def fibers():
    # t=1, q=3, d=2. Normalize C_1=0 and choose the other two columns
    # to form a basis. For each left label the free choice B_l can be
    # any of the three columns or one other vector.
    cs = [(0,0),(1,0),(0,1)]
    options = cs+[(1,1)]
    p = 4
    sizes = Counter()
    for bs in product(options,repeat=p):
        groups = Counter()
        for pos in product(range(4),repeat=p):
            # Values the X columns must negate for the tied equations.
            key = tuple(c if pos[l] <= j else b
                        for l,b in enumerate(bs) for j,c in enumerate(cs))
            groups[key] += 1
        assert max(groups.values()) <= 2**p
        sizes[max(groups.values())] += 1
    assert max(sizes)==2**p
    print("largest fibers by number of fixtures:",sorted(sizes.items()))


if __name__ == '__main__':
    circuit()
    fibers()
