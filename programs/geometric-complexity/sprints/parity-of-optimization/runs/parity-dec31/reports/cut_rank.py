"""Exact tests for cut-rank.md. These are face and linear algebra checks."""
from itertools import product, permutations, combinations
from collections import Counter


def parity_rank(rows):
    p = {}
    for r in rows:
        while r:
            lead = r.bit_length()
            if lead not in p:
                p[lead] = r
                break
            r ^= p[lead]
    return len(p)


def flags():
    # Aggregate each group by its population, including auxiliary bit patterns.
    q, m = 3, 5
    options = list(product(range(2), range(2), range(m+1), range(8)))
    allowed = 0
    for w in product(options, repeat=q):
        s,p,u,c = zip(*w)
        a,b = sum(s),sum(p)
        bad = sum(s[i]*p[j] for i in range(q) for j in range(i+1))
        penalty = (a-b)**2 + a*(a-1)+b*(b-1)+bad
        penalty += sum((v-i-j)**2 + (1-t)*j for i,t,v,j in w)
        legal = (not a and not b and not sum(c) and not sum(u))
        if a == b == 1 and s.index(1) < p.index(1):
            legal = all(v == i+j and (t or j == 0) for i,t,v,j in w)
        assert (penalty == 0) == legal and penalty >= 0
        allowed += legal
    assert allowed == 1 + 3*(m+1)
    print("mode profiles",len(options)**q,"minimum profiles",allowed)


def rows():
    # Two anchored blocks of size two and one blank in a variable round.
    tests = Counter()
    for pi in permutations((0,1,2)):
        ids = (1,2)+pi
        costs = [24 if not p else (2*p-1)*4-(p==1) for p in ids]
        ties = []
        for x in product(range(2),repeat=5):
            score2 = 2*(sum(x)**2-1)-sum(w*b for w,b in zip(costs,x))
            assert score2 <= 0
            if not score2:
                ties.append(x)
            tests['scores'] += 1
        assert len(ties)==2
        for j in (1,2):
            prefix = tuple(int(0 < h <= j) for h in ids)
            assert prefix in ties
            assert prefix == tuple(int(8*j > w) for w in costs)
            tests['prefixes'] += 1
    # A full center at each of 6 rotations, for all three pairs of groups.
    for shift in range(6):
        pivots = []
        for i in range(15):
            ids = (1,2)+list(permutations((0,1,2)))[(shift+i)%6]
            for j in (1,2):
                pivots.append(sum(1 << (5*i+k) for k,h in enumerate(ids) if 0<h<=j))
        assert parity_rank(pivots) == 30
        tests['combined centers'] += 1
    print(dict(tests))


def fibers():
    # One symbolic readout on two independent rows, each with two rounds.
    # Exhaust every nonzero class and every independent pair over F2.
    rows = list(product(permutations((0,1,2)),repeat=4))
    def extend(a,perms):
        out = a
        for i,pi in enumerate(perms):
            for p in pi:
                bit = 0 if not p else (a >> (2*(i//2)+p-1)) & 1
                out = 2*out+bit
        return out
    tests = 0
    for d in range(1,5):
        for cols in combinations(range(1,16), d):
            if parity_rank(cols) != d:
                continue
            dist = Counter(tuple(extend(a,perms) for a in cols) for perms in rows)
            # (B-p)!/B! <= 3^-1 at p=1, =6^-1 at p=2, two rounds.
            assert max(dist.values())*6**d <= len(rows)
            tests += 1
    print("subspace presentations",tests,"assignments",len(rows))


def cut():
    # Binary cells of a signed one-variable slice, u is the cut port.
    # d follows a+b plus an arbitrary constant. Jumps of d cost no extra bit.
    for width in (1,2,3):
        cells = [(a,b,u) for a,b,u in product(range(2),range(2),range(2**width))]
        vals = []
        for a,b,u in cells:
            f = u if a else 1
            g = (f ^ 2) if b else u
            vals.append((f,g,f^g^7))
        for x,y in zip(vals,vals[1:]):
            assert x[2]^y[2] == x[0]^y[0]^x[1]^y[1]
        for a,b in product(range(2),repeat=2):
            cube = [v for c,v in zip(cells,vals) if c[:2]==(a,b)]
            for u in range(2**width):
                for col in range(3):
                    assert cube[u][col] == cube[0][col] ^ ((cube[0][col]^cube[1][col])*u)
    tests = 0
    for p,q,r,m in product(range(8),range(8),range(8),range(1,4)):
        t = (p ^ (r if m&1 else 0), q ^ (r if m&2 else 0))
        if parity_rank(t) < 2:
            continue
        left = (p if m&2 else 0) ^ (q if m&1 else 0)
        assert left and left == (t[0] if m&2 else 0) ^ (t[1] if m&1 else 0)
        tests += 1
    # At a single coordinate wall the length doubles under input doubling.
    changes = [(1,0),(0,1)]
    assert parity_rank([a+2*b for a,b in changes]) == 2
    assert parity_rank([(2*a)%2+2*((2*b)%2) for a,b in changes]) == 0
    print("independent port substitutions",tests,"doubling control passed")


if __name__ == "__main__":
    flags()
    rows()
    fibers()
    cut()
