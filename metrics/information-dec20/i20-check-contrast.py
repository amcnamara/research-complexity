"""Unequal alphabets, adaptive gate decisions and zero proposal sections.
Integer log weights in units of log(4). No call to the DEPEND checker.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

sizes = (3, 2, 3, 2, 2, 2)
I = frozenset(range(len(sizes)))
blocks = list(map(frozenset, combinations(I,3)))
words = list(product(*(range(q) for q in sizes)))
masks = [frozenset(j for j in I if b >> j & 1) for b in range(2**len(I))]


def energy(x):
    a,b,c,d,e,f = x
    sa,sc = (0,1,-1)[a], (0,1,-1)[c]
    direct = sa*sc*(-1)**d + (1,-1,0)[a]*(-1)**(b+d)
    gate = int(a == 2)*(-1)**f if e else int(a == 0)
    return direct + gate*(-1)**b*(1,-1,0)[c]


def restrict(x,S):
    return tuple(x[j] for j in sorted(S))


def face(B, pairs, x):
    return prod(int(x[j] == a)-int(x[j] == b)
                for j,(a,b) in zip(sorted(B),pairs))


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


E = {x:energy(x) for x in words}
span = max(E.values())-min(E.values())
# Every triple row has at most 18 cells, with ratio <= 4**span.
U = {x:2**(E[x]-min(E.values())) for x in words}
V = {x:int(x[0] != 0)*2**(x[1]*x[3]+x[2]*x[5]) for x in words}
# P proportional to U^2 and the singular pairwise R proportional to V^2.
faces = {B:list(product(*(combinations(range(sizes[j]),2) for j in sorted(B))))
         for B in blocks}


def contrast_tables():
    tables = {}
    for B in blocks:
        rows = defaultdict(list)
        for x in words:
            rows[restrict(x,I-B)].append(x)
        for z,row in rows.items():
            ok = set()
            for f in faces[B]:
                delta = sum(E[x]*face(B,f,x) for x in row)
                if abs(delta) >= 2:
                    ok.add((f,1 if delta > 0 else -1))
            tables[B,z] = ok
    return tables


def hub(row, exposed, j):
    # Twice the log score, centered at midrange for each fibre.
    fibres = defaultdict(list)
    for x in row:
        fibres[restrict(x,I-{j})].append(E[x])
    y = []
    for x in row:
        a = fibres[restrict(x,I-{j})]
        y.append(2*E[x]-max(a)-min(a))
    assert max(map(abs,y)) <= span
    tests = []
    for B,(f,sign) in exposed.items():
        if j in B:
            v = [sign*face(B,f,x) for x in row]
            assert all(dot(u,v) == 0 for u in tests)
            assert dot(y,v)*prod(sizes[k] for k in B) >= 4*len(row)
            tests.append(v)
    assert sum(F(dot(y,u)**2,dot(u,u)) for u in tests) <= dot(y,y)
    return len(tests)


def audit():
    table = contrast_tables()
    shortest = defaultdict(lambda:99)
    lengths = defaultdict(set)
    coverage = Counter()
    sections = Counter()
    null = forced = signed = degree = 0
    for S in masks:
        cells = defaultdict(list)
        for x in words:
            cells[restrict(x,I-S)].append(x)
        for row in cells.values():
            exposed = {}
            for B in blocks:
                if not B <= S:
                    continue
                histories = {restrict(x,I-B) for x in row}
                tests = [table[B,z] for z in histories]
                good = set.intersection(*tests)
                if not good:
                    forced += int(all(tests))
                    continue
                f,s = min(good)
                signed += int(s < 0)
                exposed[B] = (f,s)
                # A direct calculation on this cell must agree with
                # the intersection of all full-conditional witnesses.
                for z in histories:
                    assert sum(E[x]*s*face(B,f,x) for x in row
                               if restrict(x,I-B) == z) >= 2
                for x in row:
                    shortest[B,x] = min(shortest[B,x],len(I-S))
            for j in S:
                degree = max(degree,hub(row,exposed,j))
            p = sum(U[x]**2 for x in row)
            q = sum(V[x]**2 for x in row)
            m = sum(U[x]*V[x] for x in row)
            assert m*m <= p*q
            if not q:
                null += 1
                assert m == 0
            for x in row:
                coverage[x] += len(exposed)
            # Unnormalized geometric weights. Take c=64 log(2)
            # only to test the Jensen identity with exact integers.
            sections[S] += m << (64*len(exposed))
    lhs = 0
    strict = 0
    hist = Counter()
    for x in words:
        scaled = 0
        for B in blocks:
            h = shortest[B,x]
            hist[h] += 1
            lengths[B].add(h)
            if h < 99:
                scaled += 2**(len(I)-3-h)
        assert scaled <= coverage[x]
        strict += int(scaled < coverage[x])
        lhs += (U[x]*V[x]) << scaled
    assert 64*lhs <= sum(sections.values())
    adaptive = sum(len(t-{99}) > 1 for t in lengths.values())
    assert min(adaptive, strict, null, signed, forced) > 0 and degree >= 3
    print("length histogram (99 absent)", sorted(hist.items()))
    print("adaptive supports", adaptive, "strict mean counts", strict,
          "null sections", null, "negative orientations", signed)
    print("every history passes without a common face", forced,
          "largest exposed incidence", degree)


def gate():
    # Exact mass threshold check. Bias 1/2 versus fair in the active
    # orientation. Conditional within-parity reports agree.
    from math import comb
    last = 0
    theta = F(2,5)
    for n in (1,4,16,64,256):
        tv = theta*sum(comb(n,k)*abs(F(3**k,4**n)-F(1,2**n))
                       for k in range(n+1))/2
        assert last < tv < theta
        last = tv
    print("one-component TV at 256 blocks", float(last), "gate mass", float(theta))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    audit()
    gate()
