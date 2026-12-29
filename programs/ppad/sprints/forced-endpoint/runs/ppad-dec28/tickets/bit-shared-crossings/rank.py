"""Finite controls for triangular response spaces and saturated transcripts."""
from itertools import product
from functools import lru_cache


def tree(p):
    # Truth table as a bit vector, indexed by parameter assignments.
    full = (1 << (1 << p)) - 1

    def visit(lo, hi):
        if hi == lo+1:
            x = sum(1 << i for i in range(1 << p) if i >> lo & 1)
            fixes = []
        else:
            mid = (lo+hi)//2
            a, left = visit(lo,mid)
            b, right = visit(mid,hi)
            x = a & b
            fixes = [(j, y & b) for j,y in left] + [(j, a & y) for j,y in right]
        absent = ((1 << (hi-lo))-1) << lo
        return x, fixes + [(((1 << p)-1) ^ absent, full)]

    x, flips = visit(0,p)
    flips.sort(key=lambda t: t[0].bit_count())
    flips.append(((1 << p)-1, 0))
    assert len(flips) == 2*p
    for i, (j, y) in enumerate(flips):
        assert (x^y) >> j & 1
        assert not any((x^v) >> j & 1 for _,v in flips[i+1:])


def schedules(k):
    # A full binary partition of the product into diagonal rectangles.
    # At each step both subtrees must contain equally many diagonals.
    choices = tuple(range(1 << k))
    result = []
    for order in product("SR", repeat=k):
        @lru_cache(None)
        def possible(S,R,j):
            both = S & R
            if len(both) != 1 << (k-j):
                return False
            if j == k:
                # R decides privately on each column.
                return all(len({a==b!=0 for a in S})==1 for b in R)
            sender = S if order[j]=="S" else R
            first, *other = sorted(sender)
            for mask in range(1 << len(other)):
                part = frozenset([first] + [v for i,v in enumerate(other) if mask >> i & 1])
                if len(both & part) != len(both)//2:
                    continue
                if order[j]=="S":
                    ok = possible(part,R,j+1) and possible(S-part,R,j+1)
                else:
                    ok = possible(S,part,j+1) and possible(S,R-part,j+1)
                if ok:
                    return True
            return False

        if possible(frozenset(choices),frozenset(choices),0):
            result.append("".join(order))
    assert result == ["S"*k]
    return result


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for p in range(1,13):
        tree(p)
    print("2p triangular differences for p = 1,...,12")
    for k in range(1,4):
        print(k, schedules(k))
    for a in range(2,15):
        r = 2**a-1
        k = a*((3*r+a-1)//a)
        n = (1 << k)-1
        u, rem = divmod(n,r)
        assert rem==0 and r*u==n and k>=3*r
    print("13 length choices satisfy saturation and divisibility")
