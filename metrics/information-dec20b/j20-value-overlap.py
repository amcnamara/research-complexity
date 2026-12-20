"""Exact controls for shared-word changes of measure, with small alphabets."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def matching():
    # Two endpoints per word, each speaks at most twice. Word 0 determines
    # which word is first visited on the other side. The fifth answer is a revisit.
    words = range(8)
    leaves = defaultdict(list)
    for x in product(words,repeat=3):
        j = 1+x[0]%2
        t = (x[0]%2, int(x[j] == 0), int(x[3-j] == 1),
             int(x[0]<3), int(x[j] in (0,1,2)), int(x[0] == 2))
        leaves[t].append((x[0],x[j],x[3-j]))
    p = [F(1,16),F(3,16)]*4
    visits = stops = 0
    histories = defaultdict(list)
    for t, rows in leaves.items():
        for h in range(len(t)+1):
            histories[t[:h]].extend(rows)
    for prefix, rows in histories.items():
        factors = [sorted(set(col)) for col in zip(*rows)]
        # The first-touch numbering is permitted even at nodes
        # before the second and third words have been visited.
        assert len(rows)==prod(map(len,factors))
        for A in factors:
            for x in A:
                assert F(1,len(A)) >= p[x]/sum(p[j] for j in A)/8
                visits += 1
        for tag in range(8):
            # Overlapping success cylinders. No fixed preselected witness.
            accepted = [x for x in rows if (x[0]+x[1])%8==tag or
                        (x[1]+x[2])%8==(tag+1)%8 or x[2]==tag]
            wt = lambda L: sum(prod(p[i] for i in x) for x in L)
            assert wt(accepted) <= 64*wt(rows)*F(len(accepted),len(rows))
            stops += 1
    for r in range(1,4):
        for I in combinations(range(3),r):
            # Each touched pair has at most three total answers here.
            # Use threshold 1/8 for exact enumeration of the rarest fibers.
            cnt = sum(len(rows) for rows in leaves.values() if all(
                len({x[i] for x in rows})==1 for i in I))
            assert cnt <= 8**(3-r)*2**sum([3,2,1][i] for i in I)
    return len(leaves), visits, stops


def pins():
    # A pair of stars each containing two independent edge variables.
    # The old witness reads one variable from each. Test all restrictions.
    X = list(product((0,1),repeat=2))
    p = [F(1,4),F(3,4)]
    kept = 0
    for a,b in product(range(1,16),repeat=2):
        groups = [[x for j,x in enumerate(X) if mask>>j&1] for mask in (a,b)]
        # t=2. A is chosen explicitly from the largest pinned L2 ratio.
        A2 = max(sum(p[x[1]] for x in group if x[0]==bit)**2 /
                 (F(sum(x[0]==bit for x in group),2) or 1)
                 for group in groups for bit in (0,1))
        for target in range(16):
            support = [(x,y) for x,y in product(*groups)
                       if target>>(2*x[0]+y[0])&1]
            mass = sum(prod(p[i] for i in x+y) for x,y in support)
            assert mass**2 <= F(3,2)**4*A2**2*F(len(support),16)
            kept += 1
    return kept


def tree():
    # All Boolean local events along a three-vertex path. Middle vertex
    # integrates two incoming records, leaves integrate a private bit apiece.
    K = [F(1,4),F(3,4)]
    A2 = sum(2*p*p for p in K)
    cnt = 0
    for a,b,c in product(range(16),repeat=3):
        pm = qm = F(0)
        for x,y in product((0,1),repeat=2):
            if not b>>(2*x+y)&1:
                continue
            def child(mask,i):
                bits = [j for j in (0,1) if mask>>(2*i+j)&1]
                p = sum(K[j] for j in bits)
                q = F(len(bits),2)
                assert p*p <= A2*q
                return p,q
            u,v = child(a,x)
            w,z = child(c,y)
            pm += K[x]*K[y]*u*w
            qm += v*z/4
        assert pm*pm <= A2**4*qm
        cnt += 1
    return cnt


if __name__=="__main__":
    print("matching leaves, atom checks, cylinder unions",matching())
    print("pinned star targets",pins())
    print("forest events",tree())
