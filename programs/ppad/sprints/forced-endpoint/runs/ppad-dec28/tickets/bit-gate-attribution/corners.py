"""Small controls for the stop count. Bits are in 00,01,10,11 order."""
from itertools import product

BITS = (0, 1)
pairs = list(product(BITS, repeat=2))
functions = list(product(BITS, repeat=4))


def local():
    hits = 0
    for table in functions:
        valid = [[], []]
        for left, right, b0, b1, out in product(BITS, repeat=5):
            result = tuple(out ^ table[2*(i ^ left)+((j & (b0,b1)[i]) ^ right)]
                           for i,j in pairs)
            for arm in BITS:
                if result == tuple(int(i == j == 1-arm) for i,j in pairs):
                    valid[arm].append((left,right,b0,b1))
        for (p,q,_,h1),(u,v,h0,_) in product(*valid):
            hits += 1
            assert h0 and h1 and u != p and v != q
    return hits


def collapsed():
    # Allow the first unary map to be constant. In the second context
    # a dependency on i at j=0 forces it to be nonconstant.
    valid_pairs = 0
    for table in functions:
        valid = [[], []]
        for u,v,q,b0,b1,out in product(BITS, repeat=6):
            result = tuple(out ^ table[2*(u,v)[i]+((j & (b0,b1)[i]) ^ q)]
                           for i,j in pairs)
            for arm in BITS:
                if result == tuple(int(i == j == 1-arm) for i,j in pairs):
                    valid[arm].append((u,v,q,b0,b1))
        for (p,p1,q,h0,h1),(u,v,s,k0,k1) in product(*valid):
            assert u != v and k0 and h1
            if p == p1:
                assert h0 == 0 and k0 != h0
                valid_pairs += 1
            else:
                assert p != u and q != s
    for i,j,k in product(BITS, repeat=3):
        # Two appearances of k in the early branch, no change on the late one.
        signal = i ^ k
        assert ((signal & k) ^ (j & signal)) == ((i ^ k) & (j ^ k))
        # Move the signal outside the output graph, using one extra gate.
        assert (((1-i) & k) ^ (j & signal)) == ((i ^ k) & (j ^ k))
    return valid_pairs


def bypass():
    # The side operand here sees both private branches of one meeting.
    # It is nonconstant, yet the correct answer changes on both diagonals.
    for i,j,k in product(BITS, repeat=3):
        side = int(i == j)
        c = i & j
        assert c ^ (k & side) == (i ^ k) & (j ^ k)
    # No single wire with distinct diagonal values can give that operand.
    passed = 0
    for wire in functions:
        if wire[0] == wire[3] and len(set(wire)) != 1:
            continue
        for sign in product(BITS, repeat=2):
            late = tuple(sign[x] for x in wire)
            if late[0] and late[3]:
                assert all(late)
                passed += 1
    return passed


def capacity():
    checked = 0
    # At the boundary of both lower estimates, allow every possible
    # distribution of the price among wires, extra gates and unused slots.
    for n in range(3,21):
        for r in range(1,4):
            for x,y in product(range(n+1),repeat=2):
                s = x+y
                if s < 2:
                    continue
                for d in range(2*n+1):
                    b = max(0, (s+x+1)//2 - 4*r - 1 - d) if x else 0
                    u = 0 if x else max(0, s-1-2*d-2*b)
                    h = s-1+d+u
                    g = 3*(2*n-s)+s+h+b
                    assert 2*g+8*r+4 >= 11*n
                    checked += 1
    return checked


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    print("nonconstant", local(), "collapsed", collapsed(), "single signals", bypass(), "prices", capacity())
