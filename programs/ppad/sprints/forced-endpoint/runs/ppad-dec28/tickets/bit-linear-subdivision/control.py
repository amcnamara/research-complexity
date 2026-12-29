"""Finite verification of the printed controls and segment lemma in control.md.

These are the specified synthetic diagrams, with zero-based fixed-length names.
No table is modified after choosing the address bits and the pairing.
"""
from itertools import product, combinations

ZERO = (0,0,0,0)
LEFT = (0,0,1,1)
RIGHT = (0,1,0,1)
AND = (0,0,0,1)
OR = (0,1,1,1)
XOR = (0,1,1,0)


def gate(i, j, truth):
    assert i != j
    return i, j, truth


def copy(i, j):
    return gate(i,j,LEFT)


def fixture(addresses, pairs, side, column):
    # Two cases with W aligned and disjoint from I and the special fields.
    r = len(addresses)
    assert r in (2,4)
    m = 8 if r == 2 else 14
    body = (3,6) if r == 2 else (8,9,10,11)
    checks = (7,) if r == 2 else (3,12,13)
    q,t,b = 0,1,2
    flag = checks[-1]
    S = [gate(q,t,ZERO)]*m
    P = S.copy()
    S[q], P[q] = gate(t,q,(0,0,1,0)), gate(t,b,AND)
    S[b], P[b] = gate(t,q,(1,1,0,1)), gate(t,q,ZERO)
    S[t], P[t] = copy(t,q), gate(t,flag,AND)
    work,keep = (S,P) if side == 0 else (P,S)
    for j in range(4,4+r):
        work[j] = gate(t,j,AND)
    for i,k in enumerate(body):
        pin = 4+addresses[i]
        work[k] = copy(pin,m-1) if column == 0 else gate(0,pin,RIGHT)
    for k,(i,j) in zip(checks,pairs):
        work[k] = gate(body[i],body[j],XOR)
    if r == 4:
        work[flag] = gate(checks[0],checks[1],OR)
    for i in range(3,m):
        keep[i] = copy(i,0)
    return (S,P),body,checks


def pack(data):
    w = (len(data[0])-1).bit_length()
    def name(x):
        return tuple((x>>b)&1 for b in range(w))
    return tuple(bit for records in data for i,j,row in records
                 for bit in name(i)+name(j)+row)


def expected(addr,pairs,body,checks):
    result = {(0,4)}   # coordinate 2, with coordinate 0 the colour
    for x in product((0,1),repeat=len(addr)):
        y = [x[a] for a in addr]
        z = [y[i]^y[j] for i,j in pairs]
        if not any(z):
            continue
        if len(addr) == 4:
            z.append(1)
        origin = 2 + sum(v << (4+i) for i,v in enumerate(x))
        origin += sum(v << i for i,v in zip(body,y))
        origin += sum(v << i for i,v in zip(checks,z))
        result.update(((origin,origin+1),(origin+1,origin+4)))
    return result


def check_table(addr,pairs,side,column):
    (S,P),body,checks = fixture(addr,pairs,side,column)
    m = len(S)
    def value(rows,x):
        return sum(truth[2*((x>>i)&1)+((x>>j)&1)]<<k
                   for k,(i,j,truth) in enumerate(rows))
    assert value(P,0) == value(P,4) == 0 and value(S,0) == 4
    want = expected(addr,pairs,body,checks)
    assert (len(want)==1) == all(addr[i]==addr[j] for i,j in pairs)
    # Every tail, including malformed helper words, must have exactly
    # the specified mutual incidence (if any).
    got = set()
    for x in range(1<<m):
        y = value(S,x)
        if value(P,y) == x:
            got.add((x,y))
    assert got == want


def controls():
    cases = bits = 0
    for r in (2,4):
        pairings = [[(0,1)]] if r == 2 else [[(0,a),tuple(sorted({1,2,3}-{a}))]
                                                for a in (1,2,3)]
        for side,column,pairs in product(range(2), range(2), pairings):
            data,body,_ = fixture((0,)*r,pairs,side,column)
            base = pack(data)
            m = len(data[0])
            w = (m-1).bit_length()
            for i,j in product(range(r),range(r.bit_length()-1)):
                a = [0]*r
                a[i] = 1<<j
                image = pack(fixture(a,pairs,side,column)[0])
                delta = [p for p,(b,c) in enumerate(zip(base,image)) if b != c]
                assert delta == [(m*side+body[i])*(2*w+4)+column*w+j]
                bits += 1
            for addr in product(range(r), repeat=r):
                if r == 4 and addr not in (
                        (0,0,0,0), (3,3,3,3), (0,1,2,3), (0,0,2,2), (1,3,1,3)):
                    continue
                check_table(addr,pairs,side,column)
                cases += 1
    print("printed descriptions",cases,"literal name flips",bits)


def splice():
    # Fix the direction 0→1→2→3, where the last vertex maps to itself.
    # Test the two output coordinates of all competing reverse maps,
    # both recombinations and every starting point and pair of lengths.
    f = (1,2,3,3)
    def valid(g,x,n):
        for _ in range(n):
            if g[f[x]] != x:
                return False
            x = f[x]
        return True
    maps = list(product(range(4),repeat=4))
    count = 0
    for x in range(4):
        sizes = {g:[n for n in range(1,5) if valid(g,x,n)] for g in maps}
        for a,b in combinations([g for g in maps if sizes[g]],2):
            for bit in (1,2):
                t = tuple((i & bit) | (j & (3-bit)) for i,j in zip(a,b))
                for na,nb in product(sizes[a],sizes[b]):
                    count += 1
                    assert valid(t,x,min(na,nb))
    print("spliced segments",count)


if __name__ == "__main__":
    controls()
    splice()
